"""Notação compacta -> MEI -> SVG (com o Verovio do projeto verovio_flutter_bridge).

Notas: c4/4  f#4/8.  bb3/2~  c4+e4+g4/1  r/4  s/4(invisível)  x/4(barra rítmica)
Sufixos: w arpejo  ~ ligadura  -3 dedo  > acento  ' staccato  _ tenuto  ^ marcato  ( ) ligadura de expressão
{ a b c } = tercina;  *eb4 = apogiatura;  duração "gruda" até a próxima;  | = barra.
"""
import re, os, subprocess, hashlib, html, glob
from fractions import Fraction as F

VRV_DIR = os.path.expanduser("~/rust_projects/verovio_flutter_bridge/verovio")
VRV = f"{VRV_DIR}/tools/verovio"
PC = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
ACC = {'': 0, 'n': 0, '#': 1, '##': 2, 'x': 2, 'b': -1, 'bb': -2}
SHARPS, FLATS = 'fcgdaeb', 'beadgcf'
KEYS = {'C':0,'G':1,'D':2,'A':3,'E':4,'B':5,'F#':6,'C#':7,'F':-1,'Bb':-2,'Eb':-3,'Ab':-4,'Db':-5,'Gb':-6,'Cb':-7,
 'Am':0,'Em':1,'Bm':2,'F#m':3,'C#m':4,'G#m':5,'D#m':6,'Dm':-1,'Gm':-2,'Cm':-3,'Fm':-4,'Bbm':-5,'Ebm':-6}

class Erro(Exception): pass

def keysig(k):
    n = KEYS[k]
    return {l: 1 for l in SHARPS[:n]} if n > 0 else {l: -1 for l in FLATS[:-n]}

TOK = re.compile(r"^(\*?)((?:[a-g](?:##|x|#|bb|b|n)?-?\d\+?)+|r|s|x)(?:/(\d+)(\.*))?(.*)$")
PIT = re.compile(r"([a-g])(##|x|#|bb|b|n)?(-?\d)")

def parse_bar(txt, dur, where):
    ev, tup, tid = [], False, 0
    for t in txt.split():
        if t == '{': tup = True; tid += 1; continue
        if t == '}': tup = False; continue
        m = TOK.match(t)
        if not m: raise Erro(f"{where}: token inválido {t!r}")
        g, body, d, dots, suf = m.groups()
        if d: dur = (int(d), len(dots))
        e = dict(kind=body if body in 'rsx' else 'n', grace=bool(g), d=dur[0], dots=dur[1], tup=tid if tup else 0,
                 tie='~' in suf, arp='w' in suf, art=[], slur='', fing=None)
        if e['kind'] == 'n': e['p'] = [(a, ACC[b or ''], int(o)) for a, b, o in PIT.findall(body)]
        fm = re.search(r'-([\d]+)', suf)
        if fm: e['fing'] = fm.group(1)
        for ch, nm in {'>':'acc', "'":'stacc', '_':'ten', '^':'marc'}.items():
            if ch in suf: e['art'].append(nm)
        for ch in '()':
            if ch in suf: e['slur'] += ch
        resto = re.sub(r"-\d+|[~>'_^()w]", '', suf)
        if resto: raise Erro(f"{where}: sufixo inválido {t!r}")
        l = F(1, dur[0]); l = l * (2 - F(1, 2**dur[1]))
        if tup: l = l * F(2, 3)
        e['len'] = F(0) if g else l
        ev.append(e)
    return ev, dur

def midi(p): return PC[p[0]] + p[1] + 12 * (p[2] + 1)

def esc(s): return html.escape(s, quote=True)

def cifra(s):
    s = re.sub(r"(?<=[A-G])b", "♭", s); s = re.sub(r"(?<=[A-G])#", "♯", s)
    s = re.sub(r"b(?=\d)", "♭", s); s = re.sub(r"#(?=\d)", "♯", s)
    return s.replace('dim7', '°7').replace('dim', '°')

def le_dyn(t):
    """'1:p;5-7:<;8@3:f' -> [(compasso, tempo, compasso2, tempo2, sinal)]"""
    r = []
    for x in (t or '').split(';'):
        if not x.strip(): continue
        a, v = x.strip().split(':'); a, _, b = a.partition('-')
        f = lambda y: (int(y.split('@')[0]), float(y.split('@')[1]) if '@' in y else 1.0)
        if v not in ('<', '>', 'pp', 'p', 'mp', 'mf', 'f', 'ff') or (v in '<>') != bool(b): raise Erro(f'dinâmica inválida {x!r}')
        r.append((*f(a), *(f(b) if b else (None, None)), v))
    return r

class Partitura:
    def __init__(s, id, t=None, b=None, h=None, l=None, lb=None, key='C', meter='4/4', bpl=4, w=1.0, tempo=None,
                 pick=0, rpt=None, ends=None, marks=None, title=None, note=None, fim=True, notime=False, livre=False, sec=None, dirs=None,
                 dyn=None, ped=False, banda=None, voltas=1, oculta=False):
        s.__dict__.update(locals()); del s.__dict__['s']
        s.num, s.den = map(int, meter.split('/'))
        s.full = F(s.num, s.den)
        s.staves = [x for x in (('t', t, l), ('b', b, lb)) if x[1]]
        s.parsed = []
        nb = None
        for nm, txt, lab in s.staves:
            voices = []
            for vi, v in enumerate(txt.split('&&')):
                bars, dur = [], (4, 0)
                for i, bt in enumerate(x for x in v.strip().strip('|').split('|')):
                    ev, dur = parse_bar(bt, dur, f"{id}:{nm}:c{i+1}")
                    tot = sum((e['len'] for e in ev), F(0))
                    if not livre:
                        exp = F(pick).limit_denominator(64) * F(1, 4) if (pick and i == 0) else s.full
                        if tot != exp: raise Erro(f"{id}:{nm}:v{vi+1}:c{i+1}: soma {tot}, esperado {exp} -> {bt.strip()}")
                    bars.append(ev)
                voices.append(bars)
                if nb is None: nb = len(bars)
                if len(bars) != nb: raise Erro(f"{id}: {nm} v{vi+1} tem {len(bars)} compassos, esperado {nb}")
            s.parsed.append(voices)
        s.nb = nb
        s.harm = []
        s.nuan = le_dyn(dyn)
        if h:
            hb = [x.split() for x in h.strip().strip('|').split('|')]
            if len(hb) != nb: raise Erro(f"{id}: cifras com {len(hb)} compassos, esperado {nb}")
            for i, cs in enumerate(hb):
                out = []
                k = len(cs)
                for j, c in enumerate(cs):
                    if '@' in c: c, bt = c.split('@'); bt = float(bt)
                    else:
                        beats = float(sum(e['len'] for e in s.parsed[0][0][i]) * s.den) or s.num
                        if s.num == 3 and k == 2: bt = 1 + 2 * j
                        else: bt = 1 + j * beats / k
                    if c not in ('.', '%'): out.append((bt, c))
                s.harm.append(out)

    # ---------- MEI
    def mei(s):
        ks = keysig(s.key); kn = KEYS[s.key]
        sig = '0' if kn == 0 else f"{abs(kn)}{'s' if kn > 0 else 'f'}"
        uid = [0]; ctrl = {}
        nm = {}
        body = [[] for _ in range(s.nb)]
        for si, voices in enumerate(s.parsed):
            lab = (s.staves[si][2] or '').replace('|', ' ').split(); li = 0
            prev_alt = {}
            tied = [dict() for _ in voices]
            slur_open = {}
            for bi in range(s.nb):
                state = {}
                order = []
                layers = []
                newalt = {}
                # acidentes em ordem temporal, entre vozes
                evs = []
                for vi, v in enumerate(voices):
                    pos = F(0)
                    for ei, e in enumerate(v[bi]):
                        evs.append((pos, vi, ei, e)); e['pos'] = pos; pos += e['len']
                for pos, vi, ei, e in sorted(evs, key=lambda x: (x[0], x[1], x[2])):
                    uid[0] += 1; e['id'] = f"n{uid[0]}"
                    if e['kind'] != 'n': continue
                    e['x'] = []
                    for p in e['p']:
                        k = (p[0], p[2]); cur = state.get(k, ks.get(p[0], 0))
                        t = tied[vi].pop((p[0], p[1], p[2]), None)
                        show = None
                        if t is not None and ei == 0: pass
                        elif cur != p[1] or (k not in state and prev_alt.get(k, p[1]) != p[1]):
                            show = p[1]
                        if not (t is not None and ei == 0): state[k] = p[1]
                        if p[1] != ks.get(p[0], 0): newalt[k] = p[1]
                        uid[0] += 1; pid = f"n{uid[0]}"
                        e['x'].append((p, show, pid))
                        if t is not None: e['cont'] = True
                        if t is not None: ctrl.setdefault(t[1], []).append(f'<tie startid="#{t[0]}" endid="#{pid}"/>')
                    if e['tie']:
                        for p, _, pid in e['x']: tied[vi][p] = (pid, bi)
                prev_alt = newalt
                for vi, v in enumerate(voices):
                    layers.append((vi, v[bi]))
                xml = []
                for vi, evl in layers:
                    txt = []
                    groups = s.beam(evl)
                    opent = 0
                    gi = {a: b for a, b in groups}
                    ends = {b for a, b in groups}
                    for ei, e in enumerate(evl):
                        if e['tup'] and e['tup'] != opent:
                            txt.append('<tuplet num="3" numbase="2" bracket.visible="%s">' % ('false' if all(x['d'] >= 8 for x in evl if x['tup'] == e['tup']) else 'true')); opent = e['tup']
                        if ei in gi: txt.append('<beam>')
                        txt.append(s.ev(e, si, vi, bi, ctrl, slur_open))
                        if vi == 0 and lab and e['kind'] in 'nx' and not e['grace'] and not e.get('cont'):
                            if li < len(lab):
                                w = lab[li]; li += 1
                                if w not in ('.',):
                                    w = cifra(w.replace('_', ' '))
                                    txt[-1] = txt[-1].replace('<!--V-->', f'<verse n="1"><syl>{esc(w)}</syl></verse>')
                        if ei in ends: txt.append('</beam>')
                        nxt = evl[ei+1]['tup'] if ei + 1 < len(evl) else 0
                        if opent and nxt != opent: txt.append('</tuplet>'); opent = 0
                    xml.append(f'<layer n="{vi+1}">{"".join(txt)}</layer>')
                body[bi].append(f'<staff n="{si+1}">{"".join(xml)}</staff>')
            if lab and li != len(lab): raise Erro(f"{s.id}: {len(lab)} rótulos para {li} notas")
        # montar
        n = len(s.staves)
        defs = ''
        for i, st in enumerate(s.staves):
            cl = ('G', 2) if st[0] == 't' else ('F', 4)
            defs += f'<staffDef n="{i+1}" lines="5" clef.shape="{cl[0]}" clef.line="{cl[1]}"/>'
        if n > 1: defs = f'<staffGrp symbol="brace" bar.thru="true">{defs}</staffGrp>'
        meter = '' if (s.notime or s.livre) else f' meter.count="{s.num}" meter.unit="{s.den}"'
        out = [f'<?xml version="1.0" encoding="UTF-8"?><mei xmlns="http://www.music-encoding.org/ns/mei" meiversion="5.1"><meiHead><fileDesc><titleStmt><title/></titleStmt><pubStmt/></fileDesc></meiHead><music><body><mdiv><score><scoreDef keysig="{sig}"{meter}><staffGrp>{defs}</staffGrp></scoreDef><section><pb/>']
        rs = {a for a, b in (s.rpt or [])}; re_ = {b for a, b in (s.rpt or [])}
        off = 1 if s.pick else 0
        openend = None
        lay = s.linhas()
        cnt = 0
        starts = set(); acc = 0
        for L in lay[:-1]: acc += L; starts.add(acc)
        for bi in range(s.nb):
            num = bi + 1 - off
            if bi in starts: out.append('<pb/>')
            for en, (a, b) in (s.ends or {}).items():
                if num == a: out.append(f'<ending n="{en}" label="{en}.">'); openend = b
            at = f' n="{num}"' if s.nb > 8 else ''
            if num in rs: at += ' left="rptstart"'
            if num in re_: at += ' right="rptend"'
            elif bi == s.nb - 1: at += ' right="%s"' % ('end' if s.fim else 'single')
            if num + 1 in rs and num not in re_ and bi != s.nb - 1: pass
            if s.pick and bi == 0: at += ' metcon="false"'
            c = ''.join(ctrl.get(bi, []))
            for bt, ch in (s.harm[bi] if s.harm else []):
                c += f'<harm staff="1" tstamp="{bt:g}" place="above">{esc(cifra(ch))}</harm>'
            if s.marks and num in s.marks: c += f'<reh staff="1" tstamp="1" place="above"><rend>{esc(s.marks[num])}</rend></reh>'
            if s.dirs and num in s.dirs: c += f'<dir staff="1" tstamp="1" place="above">{esc(s.dirs[num])}</dir>'
            for a, ta, b, tb, v in s.nuan:
                if a != num: continue
                if v in '<>': c += f'<hairpin staff="1" form="{"cres" if v == "<" else "dim"}" tstamp="{ta:g}" tstamp2="{b - a}m+{tb:g}" place="below"/>'
                else: c += f'<dynam staff="1" tstamp="{ta:g}" place="below">{v}</dynam>'
            if s.ped:                            # um colchete por acorde; o vão entre eles é a troca
                qs = [bt for bt, _ in (s.harm[bi] if s.harm else [(1, '')])]
                for k, q in enumerate(qs):
                    f_ = qs[k + 1] - .3 if k + 1 < len(qs) else s.num + .75
                    c += ''.join(f'<pedal staff="{len(s.staves)}" dir="{d}" form="line" tstamp="{t:g}" place="below"/>' for d, t in (('down', q), ('up', f_)))
            if s.tempo and bi == 0: c += f'<tempo staff="1" tstamp="1" place="above">{esc(s.tempo)}</tempo>'
            out.append(f'<measure{at}>{"".join(body[bi])}{c}</measure>')
            if openend == num: out.append('</ending>'); openend = None
        out.append('</section></score></mdiv></body></music></mei>')
        return ''.join(out)

    def linhas(s):
        if isinstance(s.bpl, (list, tuple)): L = list(s.bpl)
        else:
            L = []; r = s.nb - (1 if s.pick else 0)
            while r > 0: L.append(min(s.bpl, r)); r -= s.bpl
            if s.pick: L[0] += 1
        if sum(L) != s.nb: raise Erro(f"{s.id}: linhas {L} != {s.nb}")
        return L

    def beam(s, evl):
        """agrupa colcheias e menores"""
        if s.livre: return []
        unit = F(1, 4) if s.den == 4 else F(3, 8) if s.num % 3 == 0 else F(1, 4)
        res, cur, win = [], [], None
        def close():
            nonlocal cur
            while cur and evl[cur[-1]]['kind'] in 'rs': cur.pop()
            while cur and evl[cur[0]]['kind'] in 'rs': cur.pop(0)
            if len(cur) > 1: res.append((cur[0], cur[-1]))
            cur = []
        half = F(1, 2)
        for i, e in enumerate(evl):
            if e['grace']: continue
            only8 = s.den == 4 and s.num == 4 and all(x['d'] == 8 and not x['tup'] and not x['dots'] and x['kind'] in 'nx' for x in evl if x['len'] and int(x['pos'] / half) == int(e['pos'] / half))
            u = half if only8 else unit
            w = (u, int(e['pos'] / u), e['tup'])
            if e['d'] < 8 or e['kind'] in 'rs' or w != win: close()
            win = w
            if e['d'] >= 8 and e['kind'] not in 'rs': cur.append(i)
        close()
        return res

    def ev(s, e, si, vi, bi, ctrl, so):
        d = f' dur="{e["d"]}"' + (f' dots="{e["dots"]}"' if e['dots'] else '')
        i = e['id']; g = ' grace="unacc" stem.mod="1slash"' if e['grace'] else ''
        if e['kind'] == 'r': return f'<rest xml:id="{i}"{d}/>'
        if e['kind'] == 's': return f'<space xml:id="{i}"{d}/>'
        art = ''.join(f'<artic artic="{a}"/>' for a in e['art'])
        for ch in e['slur']:
            if ch == '(': so[vi] = i
            elif vi in so: ctrl.setdefault(bi, []).append(f'<slur startid="#{so.pop(vi)}" endid="#{i}"/>')
        if e['fing']:
            pl = 'above' if s.staves[si][0] == 't' else 'below'
            seq = e['fing'] if pl == 'below' else e['fing'][::-1]
            ls = [q[2] * 7 + 'cdefgab'.index(q[0]) for q in e.get('p', [])]      # acorde com segunda: um número só, de baixo para cima
            if len(seq) > 1 and any(y - x == 1 for x, y in zip(ls, ls[1:])): seq = '1'; e['fing'] = '-'.join(e['fing'])
            ctrl.setdefault(bi, []).append(f'<fing startid="#{i}" staff="{si+1}" place="{pl}">{e["fing"]}</fing>') if len(seq) == 1 else \
              ctrl.setdefault(bi, []).extend(f'<fing startid="#{x[2]}" staff="{si+1}" place="{pl}">{c}</fing>' for x, c in zip(e['x'], e['fing']))
        if e['kind'] == 'x':
            return f'<note xml:id="{i}"{d} pname="b" oct="4" head.shape="slash">{art}<!--V--></note>'
        A = {1: 's', 2: 'x', -1: 'f', -2: 'ff', 0: 'n'}
        def note(p, show, pid, dd, extra=''):
            ac = f'<accid accid="{A[show]}"/>' if show is not None else (f'<accid accid.ges="{A[p[1]]}"/>' if p[1] else '')
            stem = ' stem.dir="%s"' % ('up' if vi == 0 else 'down') if len(s.parsed[si]) > 1 and not extra else ''
            return f'<note xml:id="{pid}"{dd} pname="{p[0]}" oct="{p[2]}"{stem}>{ac}%s</note>'
        st = ' stem.visible="false"' if s.livre and s.notime else ''
        if len(e['x']) == 1:
            p, sh, pid = e['x'][0]
            r = note(p, sh, pid, d + g + st) % (art + '<!--V-->')
            for lst in ctrl.values():
                for k, x in enumerate(lst): lst[k] = x.replace(f'#{i}"', f'#{pid}"')
            for k in so: so[k] = pid if so[k] == i else so[k]
            return r
        stem = ' stem.dir="%s"' % ('up' if vi == 0 else 'down') if len(s.parsed[si]) > 1 else ''
        if e['arp']: ctrl.setdefault(bi, []).append(f'<arpeg startid="#{i}" staff="{si+1}"/>')
        return f'<chord xml:id="{i}"{d}{g}{stem}{st}>{art}' + ''.join(note(p, sh, pid, '', 'c') % '' for p, sh, pid in e['x']) + '<!--V--></chord>'

    # ---------- SVG
    def render(s, outdir):
        os.makedirs(outdir, exist_ok=True)
        mei = s.mei()
        pw = int(1850 * s.w)
        args = ['--breaks', 'encoded', '--adjust-page-height', '--page-width', str(pw), '--page-height', '3000', '--page-margin-left', '0', '--page-margin-right', '0',
                '--page-margin-top', '45', '--page-margin-bottom', '10', '--header', 'none', '--footer', 'none', '--font', 'Leland', '--mnum-interval', '0' if s.nb < 9 else '0',
                '--spacing-staff', '9', '--min-last-justification', '0', '--lyric-size', '4', '--lyric-top-min-margin', '2.6', '--svg-view-box', '--svg-format-raw', '--smufl-text-font', 'none', '--fingering-scale', '0.8']
        hsh = hashlib.sha1((mei + ' '.join(args) + 'v9').encode()).hexdigest()[:12]
        n = len(s.linhas())
        base = f"{outdir}/{s.id}-{hsh}"
        files = [f"{base}_{i+1:03d}.svg" for i in range(n)] if n > 1 else [f"{base}.svg"]
        if not all(os.path.exists(f) for f in files):
            for f in glob.glob(f"{outdir}/{s.id}-????????????*"): os.remove(f)
            open(base + '.mei', 'w').write(mei)
            r = subprocess.run([VRV, '-r', VRV_DIR + '/data', '-a', *args, '-o', base + '.svg', base + '.mei'], capture_output=True, text=True)
            msg = [x for x in r.stderr.splitlines() if 'Warning' in x or 'Error' in x]
            if n == 1 and os.path.exists(base + '_001.svg'): os.rename(base + '_001.svg', base + '.svg')
            if not all(os.path.exists(f) for f in files) or os.path.exists(f"{base}_{n+1:03d}.svg"):
                raise Erro(f"{s.id}: páginas inesperadas {glob.glob(base+'*')} {r.stderr[-400:]}")
            if msg: print(s.id, msg[:3])
            for f in files: ajusta_svg(f)
        return files

def ajusta_svg(f):
    x = open(f, encoding='utf8').read()
    x = x.replace('font-family="Times, serif"', 'font-family="Libertinus Serif"').replace('font-family:Times, serif', 'font-family:Libertinus Serif')
    mapa = {'\ue260': '♭', '\ue261': '♮', '\ue262': '♯', '\uea64': '♭', '\uea65': '♮', '\uea66': '♯'}
    x = re.sub(r'<tspan font-family="[A-Za-z]+" font-size="\d+px">([\ue260-\ue262\uea64-\uea66]+)</tspan>',
               lambda m: '<tspan font-weight="400" font-size="360px">' + ''.join(mapa[c] for c in m.group(1)) + '</tspan>', x)
    x = re.sub(r'(class="harm">.*?</text>)', lambda m: m.group(1).replace('360px', '390px').replace(' font-weight="400"', '').replace('<text ', '<text font-family="FreeSans" font-weight="700" '), x, flags=re.S)
    x = re.sub(r'(class="mNum autogenerated"><text )y="(-?\d+)" text-anchor="middle"', lambda m: f'{m.group(1)}x="0" y="{int(m.group(2)) - 60}" text-anchor="start"', x)
    x = re.sub(r'(class="reh">.*?</text>)', lambda m: m.group(1).replace('360px', '470px'), x, flags=re.S)
    open(f, 'w', encoding='utf8').write(x)
