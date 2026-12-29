#!/usr/bin/env python3
"""Partituras em texto: ABC e MusicXML, a partir da mesma leitura que gera o desenho e o som.
  python3 ferramentas/texto.py            grava texto/abc/<cap>.abc (um capítulo por arquivo) e texto/musicxml/<cap>/<exemplo>.musicxml"""
import os, re, sys, math, shutil
from fractions import Fraction as F
from html import escape
from partitura import KEYS, keysig, ACC
import audio, montar
RAIZ = audio.RAIZ
def tem(p, k): return any(e['kind'] == k for vs in p.parsed for v in vs for b in v for e in b)
def prepara(p):
    """posições, ligaduras e rótulos de cada nota"""
    p.mei(); ks = keysig(p.key)
    for si, vs in enumerate(p.parsed):
        assert len(vs) == 1, p.id
        fila = [(bi, e) for bi, b in enumerate(vs[0]) for e in b if not e['grace']]
        for (_, e), (_, s) in zip(fila, fila[1:] + [(0, None)]):
            e['liga'] = {q for q in e.get('p', []) if e['tie'] and s and q in s.get('p', [])}; e.setdefault('solta', set())
            if s: s['solta'] = e['liga']
        if fila: fila[0][1].setdefault('solta', set())
        rot = (p.staves[si][2] or '').replace('|', ' ').split(); k = 0
        for b in vs[0]:
            for e in b:
                e['rot'] = None
                if rot and e['kind'] in 'nx' and not e['grace'] and not e.get('cont') and k < len(rot):
                    e['rot'] = None if rot[k] == '.' else rot[k].replace('_', ' '); k += 1
                e['dedos'] = (e['fing'] or '').replace('-', '')
def comp(b): return sum((e['len'] for e in b), F(0)) * 4
def notas_texto(p, cap):
    """o que o áudio faz e a partitura não diz"""
    bpm = audio.andamento(p); r = []
    if audio.soa_swing(p, cap): r.append('No áudio as colcheias soam com swing; aqui estão escritas iguais.')
    if tem(p, 'x'): r.append('As notas em si4 com !style=rhythm! (cabeça em barra) são só ritmo, sem altura definida.')
    if p.banda: r.append(f'Linha de contrabaixo: soa uma oitava abaixo do escrito. No áudio há bateria ({p.banda}), contagem e {p.voltas} voltas.')
    if p.ped: r.append('Pedal direito: um por acorde, trocado a cada cifra.')
    if p.notime: r.append('Sem compasso: as barras só separam grupos.')
    return bpm, r

# ---------- ABC
def altura(q, sinal):
    l, a, o = q; s = {None: '', 0: '=', 1: '^', 2: '^^', -1: '_', -2: '__'}[sinal]
    return s + (l.upper() + ',' * (4 - o) if o <= 4 else l + "'" * (o - 5))
def valor(x):
    x = F(x); n, d = x.numerator, x.denominator
    return '' if x == 1 else str(n) if d == 1 else f"{n if n > 1 else ''}/{d}"
def silaba(t): return re.sub(r'([-*_|\\])', r'\\\1', t).replace(' ', '~').replace('%', '\\%') if t else '*'
def linha(s): return re.sub(r'\s+', ' ', s or '').replace('%', '\\%').strip()
def abc(p, cap, x, ref, nome, leg):
    prepara(p); bpm, avisos = notas_texto(p, cap); off = 1 if p.pick else 0; ks = keysig(p.key)
    o = [f'X:{x}', f"T:{linha(ref + (', ' + nome if nome else ''))}"] + ([f'N:{linha(leg)}'] if leg else []) + [f'N:id {p.id}'] + [f'N:{a}' for a in avisos]
    o += ['M:' + ('none' if p.notime or p.livre else p.meter), 'L:1/8', 'Q:' + (f'"{linha(p.tempo)}" ' if p.tempo else '') + f'1/4={bpm}']
    if len(p.staves) > 1: o.append('%%score {1 | 2}')
    o.append('K:' + p.key); nv = []; decl = {}
    for st in p.staves:
        v = '1' if st[0] == 't' else '2'; nv.append(v)
        decl[v] = (f" clef={'treble' if v == '1' else 'bass'} name=\"{'Contrabaixo' if p.banda else 'Mão direita' if v == '1' else 'Mão esquerda'}\"")
    # sinais da pauta de cima, por posição absoluta
    ini = [F(0)]
    for b in p.parsed[0][0]: ini.append(ini[-1] + comp(b))
    ev0 = [(ini[bi] + e['pos'] * 4, e) for bi, b in enumerate(p.parsed[0][0]) for e in b]
    for _, e in ev0: e['sin'] = ''
    pos = lambda c, t: ini[c - 1 + off] + F(t - 1).limit_denominator(24) * 4 / p.den
    def junto(q, s):
        alvo = next((e for t, e in ev0 if t >= q), ev0[-1][1]); alvo['sin'] += s
    for a, ta, b, tb, v in p.nuan:
        if v in '<>': junto(pos(a, ta), f'!{v}(!'); junto(pos(b, tb), f'!{v})!')
        else: junto(pos(a, ta), f'!{v}!')
    corpo = [[] for _ in range(p.nb)]
    for si, vs in enumerate(p.parsed):
        for bi, b in enumerate(vs[0]):
            grupos = {}; t = ''; mexeu = set(); num = bi + 1 - off
            for k, (a, z) in enumerate(p.beam(b)):
                for i in range(a, z): grupos[i] = True            # sem espaço depois: colcheias ligadas
            cif = {}; sobra = []
            if si == 0 and p.harm:
                cab = {e['pos'] * 4: i for i, e in reversed(list(enumerate(b)))}
                hs = [(F(q - 1).limit_denominator(24) * 4 / p.den, c) for q, c in p.harm[bi]]
                if all(q in cab for q, _ in hs):
                    for q, c in hs: cif[cab[q]] = c
                else: sobra = hs
            for i, e in enumerate(b):
                d = valor(F(1, e['d']) * (2 - F(1, 2 ** e['dots'])) * 8)
                if e['tup'] and (i == 0 or b[i-1]['tup'] != e['tup']):
                    n = sum(y['tup'] == e['tup'] for y in b); t += '(3' if n == 3 else f'(3:2:{n}'
                if i in cif: t += f'"{cif[i]}"'
                if e['grace']:
                    if i == 0 or not b[i-1]['grace']: t += '{/'
                else: t += '(' * e['slur'].count('(')
                if si == 0: t += e['sin']
                if e['arp']: t += '!arpeggio!'
                t += ''.join({'acc': '!>!', 'stacc': '.', 'ten': '!tenuto!', 'marc': '!^!'}[z] for z in e['art'])
                t += ''.join(f'!{c}!' for c in e['dedos'])
                if e['kind'] == 'r': t += 'z' + d
                elif e['kind'] == 's': t += 'x' + d
                elif e['kind'] == 'x': t += '!style=rhythm!B' + d + ('-' if e['tie'] else '')
                else:
                    ns = []
                    for q in e['p']:
                        # todo acidente vai escrito, mesmo repetido no compasso: nada depende de regra de duração
                        s = q[1] if q[1] != ks.get(q[0], 0) or q[0] in mexeu else None
                        if q[1] != ks.get(q[0], 0): mexeu.add(q[0])
                        ns.append((altura(q, s), q in e['liga'] if not e['grace'] else False))
                    t += (ns[0][0] if len(ns) == 1 else '[' + ''.join(a + ('-' if l else '') for a, l in ns) + ']') + d + ('-' if len(ns) == 1 and ns[0][1] else '')
                if e['grace']:
                    if i + 1 == len(b) or not b[i+1]['grace']: t += '}'
                else: t += ')' * e['slur'].count(')')
                if not grupos.get(i) and not e['grace']: t += ' '
            t = t.strip()
            if sobra:                                               # cifra no meio de uma nota longa: voz só de pausas invisíveis
                cam = [(F(0), '')] * (sobra[0][0] > 0) + sobra; fim = comp(b); t += ' & '
                t += ' '.join((f'"{c}"' if c else '') + 'x' + valor((z - q) * 2) for (q, c), z in zip(cam, [q for q, _ in cam[1:]] + [fim]))
            cab = ''
            if si == 0:
                if p.marks and num in p.marks: cab += f'[P:{p.marks[num]}]'
                if p.dirs and num in p.dirs: cab += f'"^{p.dirs[num]}"'
            corpo[bi].append((cab + t, ' '.join(silaba(e['rot']) for e in b if e['kind'] in 'nx' and not e['grace'])))
    rs = {a for a, _ in p.rpt or []}; rf = {b for _, b in p.rpt or []}; casa = {a: n for n, (a, _) in (p.ends or {}).items()}
    bi = 0
    for L in p.linhas():
        for si, v in enumerate(nv):
            m = ''; w = []
            for i in range(bi, bi + L):
                num = i + 1 - off
                if num in rs: m += '|: '
                if num in casa: m += f'[{casa[num]} '
                fim = ':|' if num in rf else ('|]' if p.fim else '|') if i == p.nb - 1 else '|'
                m += corpo[i][si][0] + f' {fim} '; w.append(corpo[i][si][1])
            o += [f'V:{v}' + decl.pop(v, '')] * (len(nv) > 1 or v in decl) + [m.strip()]
            if any(e['rot'] for b in p.parsed[si][0][bi:bi+L] for e in b): o.append('w: ' + ' | '.join(w))
        bi += L
    return '\n'.join(o) + '\n'

# ---------- MusicXML
TIPO = {'': 'major', 'm': 'minor', '7': 'dominant', 'm7': 'minor-seventh', 'maj7': 'major-seventh', '6': 'major-sixth', 'm6': 'minor-sixth', 'm7b5': 'half-diminished', 'dim7': 'diminished-seventh',
 'dim': 'diminished', '+': 'augmented', 'mMaj7': 'major-minor', '9': 'dominant-ninth', '13': 'dominant-13th', '7#5': 'augmented-seventh', '7sus4': 'suspended-fourth', 'sus4': 'suspended-fourth', '7alt': 'dominant', 'maj7#11': 'major-seventh'}
def raiz(n, r): return f'<{r}-step>{n[0]}</{r}-step>' + (f'<{r}-alter>{1 if n[1] == "#" else -1}</{r}-alter>' if len(n) > 1 else '')
def harmonia(c, des):
    m = re.fullmatch(r'([A-G][b#]?)([^/(]*)(?:\(([^)]*)\))?(?:/([A-G][b#]?))?', c); r, tp, par, bx = m.groups()
    gr = [g.strip() for g in (par or '').split(',') if g.strip()] + (['11#'] if tp == 'maj7#11' else []); gs = []
    if tp == '7sus4': gs.append((7, -1, 'add'))
    if tp == '7alt': gs += [(5, -1, 'alter'), (5, 1, 'add'), (9, -1, 'add'), (9, 1, 'add')]
    for g in gr:
        n = int(re.sub(r'\D', '', g)); a = 1 if '#' in g else -1 if 'b' in g else 0
        gs.append((n, a, 'alter' if n == 5 or tp == '13' and n in (9, 11) else 'add'))
    txt = tp + (f'({par})' if par else '')
    return (f'<harmony><root>{raiz(r, "root")}</root><kind text="{escape(txt)}">{TIPO[tp]}</kind>' + (f'<bass>{raiz(bx, "bass")}</bass>' if bx else '')
        + ''.join(f'<degree print-object="no"><degree-value>{n}</degree-value><degree-alter>{a}</degree-alter><degree-type>{t}</degree-type></degree>' for n, a, t in gs) + des + '<staff>1</staff></harmony>')
NOMET = {1: 'whole', 2: 'half', 4: 'quarter', 8: 'eighth', 16: '16th', 32: '32nd'}
SINAL = {0: 'natural', 1: 'sharp', 2: 'double-sharp', -1: 'flat', -2: 'flat-flat'}
def musicxml(p, cap, ref, nome, leg):
    prepara(p); bpm, avisos = notas_texto(p, cap); sw = audio.soa_swing(p, cap); off = 1 if p.pick else 0; ns = len(p.staves)
    dens = {(e['len'] * 4).denominator for vs in p.parsed for b in vs[0] for e in b}; D = math.lcm(4, *dens); D = D * (6 // math.gcd(D, 6)) if D < 6 else D
    U = lambda q: round(q * D); part = 'Contrabaixo' if p.banda else 'Piano'; rit = tem(p, 'x')
    o = ['<?xml version="1.0" encoding="UTF-8"?>', '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">', '<score-partwise version="4.0">',
        f'<work><work-title>{escape(ref + (", " + nome if nome else ""))}</work-title></work>', f'<movement-title>{escape(leg or ref)}</movement-title>',
        f'<identification><source>Piano Jazz do Zero, {escape(ref)}</source><miscellaneous><miscellaneous-field name="id">{p.id}</miscellaneous-field>'
        + ''.join(f'<miscellaneous-field name="aviso-{i+1}">{escape(a.replace("com !style=rhythm! (cabeça em barra)", "com cabeça em barra"))}</miscellaneous-field>' for i, a in enumerate(avisos)) + '</miscellaneous></identification>',
        f'<part-list><score-part id="P1"><part-name>{part}</part-name></score-part></part-list>', '<part id="P1">']
    rs = {a for a, _ in p.rpt or []}; rf = {b for _, b in p.rpt or []}; ends = p.ends or {}; linhas = set(); ac = 0
    for L in p.linhas()[:-1]: ac += L; linhas.add(ac)
    for bi in range(p.nb):
        num = bi + 1 - off; o.append(f'<measure number="{num}"' + (' implicit="yes"' if p.pick and bi == 0 else '') + '>')
        if bi in linhas: o.append('<print new-system="yes"/>')
        if bi == 0:
            o.append(f'<attributes><divisions>{D}</divisions><key><fifths>{KEYS[p.key]}</fifths><mode>{"minor" if p.key.endswith("m") else "major"}</mode></key>'
                + ('<time print-object="no"><senza-misura/></time>' if p.notime or p.livre else f'<time><beats>{p.num}</beats><beat-type>{p.den}</beat-type></time>') + f'<staves>{ns}</staves>'
                + ''.join(f'<clef number="{i+1}"><sign>{"G" if s[0] == "t" else "F"}</sign><line>{2 if s[0] == "t" else 4}</line></clef>' for i, s in enumerate(p.staves))
                + ('<transpose><diatonic>0</diatonic><chromatic>0</chromatic><octave-change>-1</octave-change></transpose>' if p.banda else '') + '</attributes>')
        casa = next((n for n, (a, _) in ends.items() if a == num), None); fcasa = next((n for n, (_, b) in ends.items() if b == num), None)
        if num in rs or casa: o.append('<barline location="left">' + (f'<ending number="{casa}" type="start"/>' if casa else '') + ('<repeat direction="forward"/>' if num in rs else '') + '</barline>')
        for si, vs in enumerate(p.parsed):
            b = vs[0][bi]; tot = comp(b); av = []                # (posição, ordem, função do deslocamento)
            def di(q, x, k=1, som='', pl='above', st=si + 1): av.append((F(q).limit_denominator(48), k, lambda d, x=x, som=som, pl=pl, st=st: f'<direction placement="{pl}"><direction-type>{x}</direction-type>{d}<staff>{st}</staff>{som}</direction>'))
            pq = lambda t: F(t - 1).limit_denominator(48) * 4 / p.den
            if si == 0:
                if bi == 0:
                    som = f'<sound tempo="{bpm}">' + ('<swing><first>2</first><second>1</second><swing-type>eighth</swing-type></swing>' if sw else '') + '</sound>'
                    if p.tempo: di(0, f'<words font-weight="bold">{escape(p.tempo)}</words>', 0, som)
                    else: o.append(som)
                if p.marks and num in p.marks: di(0, f'<rehearsal>{escape(p.marks[num])}</rehearsal>', 0)
                if p.dirs and num in p.dirs: di(0, f'<words font-style="italic">{escape(p.dirs[num])}</words>', 0)
                for a, ta, z, tz, v in p.nuan:
                    if z and z == num: di(pq(tz), '<wedge type="stop"/>', 1, '', 'below')
                    if a == num: di(pq(ta), f'<wedge type="{"crescendo" if v == "<" else "diminuendo"}"/>' if v in '<>' else f'<dynamics><{v}/></dynamics>', 2, '', 'below')
                for q, c in (p.harm[bi] if p.harm else []): av.append((pq(q), 3, lambda d, c=c: harmonia(c, d)))
            if p.ped and si == ns - 1:
                qs = [q for q, _ in (p.harm[bi] if p.harm else [(1, '')])]
                for k, q in enumerate(qs):
                    di(pq(q), '<pedal type="start" line="yes"/>', 4, '', 'below'); di(pq(qs[k+1] - .25 if k + 1 < len(qs) else p.num + .75), '<pedal type="stop" line="yes"/>', 1, '', 'below')
            av.sort(key=lambda z: (z[0], z[1]))
            nivel = {}                                             # barras de colcheia
            for a, z in p.beam(b):
                gr = [i for i in range(a, z + 1) if not b[i]['grace']]; fl = {i: int(math.log2(b[i]['d'])) - 2 for i in gr}
                for k, i in enumerate(gr):
                    for n in range(1, fl[i] + 1):
                        e_, d_ = k > 0 and fl[gr[k-1]] >= n, k + 1 < len(gr) and fl[gr[k+1]] >= n
                        nivel.setdefault(i, []).append((n, 'continue' if e_ and d_ else 'end' if e_ else 'begin' if d_ else 'backward hook' if k else 'forward hook'))
            for i, e in enumerate(b):
                p0 = e['pos'] * 4; p1 = p0 + e['len'] * 4; ultimo = i == len(b) - 1
                while av and (av[0][0] < p1 or ultimo or e['grace'] and av[0][0] <= p0):
                    q, _, f = av.pop(0); d = U(q - p0); o.append(f(f'<offset>{d}</offset>' if d else ''))
                dur = '' if e['grace'] else f'<duration>{U(e["len"] * 4)}</duration>'
                itens = [None] if e['kind'] != 'n' else e['x']
                for k, it in enumerate(itens):
                    n = '<note>' if e['kind'] != 's' else '<note print-object="no">'
                    if e['grace']: n += '<grace slash="yes"/>'
                    if k: n += '<chord/>'
                    lig = []; acid = ''; q = it[0] if it else None
                    if e['kind'] in 'rs': n += '<rest/>'
                    elif e['kind'] == 'x': n += '<unpitched><display-step>B</display-step><display-octave>4</display-octave></unpitched>'
                    else:
                        n += f'<pitch><step>{q[0].upper()}</step>' + (f'<alter>{q[1]}</alter>' if q[1] else '') + f'<octave>{q[2]}</octave></pitch>'
                        if not e['grace']: lig = ['stop'] * (q in e['solta']) + ['start'] * (q in e['liga'])
                        if it[1] is not None: acid = f'<accidental>{SINAL[it[1]]}</accidental>'
                    n += dur + ''.join(f'<tie type="{x}"/>' for x in lig) + f'<voice>{1 + 4 * si}</voice><type>{NOMET[e["d"]]}</type>' + '<dot/>' * e['dots'] + acid
                    if e['tup']: n += '<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>'
                    if e['kind'] == 'x': n += '<notehead>slash</notehead>'
                    n += f'<staff>{si + 1}</staff>'
                    if not k: n += ''.join(f'<beam number="{a}">{x}</beam>' for a, x in nivel.get(i, []))
                    no = ''.join(f'<tied type="{x}"/>' for x in lig)
                    if not k:
                        no += ''.join(f'<slur type="{"start" if c == "(" else "stop"}" number="1"/>' for c in e['slur'])
                        if e['tup'] and b[i-1 if i else 0]['tup'] != e['tup'] or e['tup'] and i == 0: no += '<tuplet type="start"/>'
                        if e['tup'] and (ultimo or b[i+1]['tup'] != e['tup']): no += '<tuplet type="stop"/>'
                    ded = e['dedos'] if len(itens) == 1 else e['dedos'][k:k+1]
                    if ded: no += '<technical>' + ''.join(f'<fingering>{c}</fingering>' for c in ded) + '</technical>'
                    if not k and e['art']: no += '<articulations>' + ''.join({'acc': '<accent/>', 'stacc': '<staccato/>', 'ten': '<tenuto/>', 'marc': '<strong-accent type="up"/>'}[a] for a in e['art']) + '</articulations>'
                    if e['arp']: no += '<arpeggiate/>'
                    if no: n += f'<notations>{no}</notations>'
                    if not k and e['rot']: n += f'<lyric number="1"><syllabic>single</syllabic><text>{escape(e["rot"])}</text></lyric>'
                    o.append(n + '</note>')
            if si < ns - 1: o.append(f'<backup><duration>{U(tot)}</duration></backup>')
        est = 'light-heavy' if num in rf or bi == p.nb - 1 and p.fim else ''
        if est or fcasa: o.append('<barline location="right">' + (f'<bar-style>{est}</bar-style>' if est else '') + (f'<ending number="{fcasa}" type="{"stop" if num in rf else "discontinue"}"/>' if fcasa else '') + ('<repeat direction="backward"/>' if num in rf else '') + '</barline>')
        o.append('</measure>')
    return '\n'.join(o + ['</part>', '</score-partwise>']) + '\n'
CAB = '''%abc-2.1
%%encoding utf-8
% Piano Jazz do Zero, {titulo}
%
% Como ler: V:1 é a mão direita (clave de sol), V:2 a esquerda (clave de fá). As cifras vão entre aspas, em inglês: "Dm7", "G7(b9)".
% Todo acidente que difere da armadura está escrito na própria nota, mesmo que se repita no compasso.
% !1! a !5! são dedos (em acordes, do grave ao agudo). A linha w: traz graus ou rótulos impressos sob as notas; * = nota sem rótulo.
% Depois de &, uma voz de pausas invisíveis (x) só carrega cifras que mudam no meio de uma nota longa.
'''
def tudo():
    """[(partitura, capítulo, ref, nome, legenda, abc, xml)], na ordem do livro"""
    refs = montar.carregar()[2]; limpa = lambda t: re.sub(r'[*_]', '', re.sub(r'\{\{(\w+)\}\}', lambda m: refs[m.group(1)], t or ''))
    L = [(*x[:4], limpa(x[4]), x[5]) for x in audio.lista()]
    return [(p, cap, ref, nome, leg, abc(p, cap, i + 1, ref, nome, leg), musicxml(p, cap, ref, nome, leg)) for i, (p, cap, ref, nome, leg, _) in enumerate(L)]
def main():
    D = f'{RAIZ}/texto'; shutil.rmtree(D, ignore_errors=True); os.makedirs(D + '/abc'); caps = {}
    for p, cap, ref, nome, leg, a, x in tudo():
        d = f'{int(cap):02d}' if cap.isdigit() else 'apendice-' + cap if cap else '00'; caps.setdefault(d, []).append(a)
        n = ref.split('.')[-1]; arq = f"{d.replace('apendice-', '')}.{int(n):02d}" + (f'-{audio.limpo(nome)}' if nome else '') + f'-{audio.limpo(p.id)}'
        os.makedirs(f'{D}/musicxml/{d}', exist_ok=True); open(f'{D}/musicxml/{d}/{arq}.musicxml', 'w', encoding='utf8').write(x)
    for d, l in caps.items(): open(f'{D}/abc/{d}.abc', 'w', encoding='utf8').write(CAB.replace('{titulo}', d.replace('apendice-', 'apêndice ') if 'ap' in d else f'capítulo {int(d)}') + '\n' + '\n'.join(l))
    print(sum(map(len, caps.values())), 'partituras em', len(caps), 'capítulos')
if __name__ == '__main__': main()
