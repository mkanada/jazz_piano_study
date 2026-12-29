#!/usr/bin/env python3
"""Partituras -> MIDI -> MP3 (fluidsynth + ffmpeg).  python3 ferramentas/audio.py [prefixo de id ...]
Saída: audio/midi/NN/*.mid, audio/mp3/NN/*.mp3 e build/audio.json (tempos de cada nota, para a página web)."""
import sys, os, re, json, struct, ctypes as C, subprocess, hashlib, unicodedata
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
from partitura import midi, KEYS
SF = os.path.expanduser('~/Documents/sons-teclado/soundfonts/acoustic_grand_piano_ydp_20080910.sf2')
SFP = '/usr/share/sounds/sf2/TimGM6mb.sf2'   # só para os estalos dos exemplos de ritmo
SFB = os.path.expanduser('~/Documents/sons-teclado/soundfonts/SGM-V2.01.sf2')   # contrabaixo e bateria das faixas
SR, PPQ, INICIO, CAUDA = 44100, 960, 0.12, 1.6
VERSAO = 'a2'
NIVEL = {'pp': -26, 'p': -17, 'mp': -8, 'mf': 0, 'f': 10, 'ff': 18}
NOMES = [('swing médio', 116), ('swing rápido', 168), ('swing lento', 76), ('swing em dois', 112), ('shuffle', 108), ('bebop', 176), ('boogie', 132), ('stride', 96), ('jazz waltz', 138),
         ('balada', 62), ('modal', 126), ('trio moderno', 116), ('rubato', 60), ('bossa', 126), ('choro', 72), ('ragtime', 76), ('swing', 116)]
IGUAIS = ('iguais', 'bossa', 'samba', 'choro', 'latin', 'ragtime', 'rubato', 'livre', 'gospel', 'moderado', 'não rápido')
RETOS = {'c11a', 'c6a', 'cdn', 'c15e'}      # sem indicação de andamento, depois do cap. 6, mas em colcheias iguais
PEDAL = set()                               # preenchido em plano(): baladas, rubatos e os que o texto pede
PEDE_PEDAL = {'c14i', 'c27a'}

def tempo0(p): return getattr(p, 'tempo_fonte', p.tempo) or ''   # o texto como está em capitulos/
def soa_swing(p, cap): return tem_swing(p, cap) and any(e['d'] >= 8 and not e['tup'] for vs in p.parsed for v in vs for b in v for e in b)
def avisa(p, cap):
    """imprime a indicação de swing em toda partitura que soa assim e não diz"""
    p.tempo_fonte = p.tempo
    if soa_swing(p, cap) and not re.search('swing|shuffle', (p.tempo or '').lower()): p.tempo = p.tempo + ', com swing' if p.tempo else 'Swing'; return True
def andamento(p):
    t = tempo0(p).lower(); n = [int(x) for x in re.findall(r'\d+', t)]
    if n: return round(sum(n[:2]) / len(n[:2]))
    for k, v in NOMES:
        if k in t: return v
    if p.livre: return 108
    curtas = any(e['d'] >= 8 for vs in p.parsed for v in vs for b in v for e in b)
    return 92 if curtas else 100
def base(p): return p.id.split('_')[1] if p.id.startswith('s_') else p.id
def tem_swing(p, cap):
    t = tempo0(p).lower()
    if t: return not any(k in t for k in IGUAIS)
    if p.livre or base(p) in RETOS or cap in ('26', 'B', 'D', 'J') or base(p) == 'esc': return False
    return not cap.isdigit() or int(cap) >= 7
def ordem(p):
    """compassos na ordem em que soam, com repetições e casas"""
    off = 1 if p.pick else 0; ini = list(range(off)); seq = []; n = p.nb - off
    casas = p.ends or {}; ult = 0
    for a, b in sorted(p.rpt or []):
        seq += range(ult + 1, a)
        c1 = next((c for k, c in casas.items() if k == 1), None)
        if c1 and a <= c1[0] <= b:
            seq += list(range(a, b + 1)) + list(range(a, c1[0])); ult = b
        else: seq += list(range(a, b + 1)) * 2; ult = b
    seq += range(ult + 1, n + 1)
    return ini + [x - 1 + off for x in seq]

def nuance(p):
    """(compasso, semínima) -> ajuste de força, a partir das dinâmicas impressas"""
    if not p.nuan: return lambda c, q: 0
    pos = lambda c, t: c * 100 + (t - 1) * 4 / p.den
    fix = sorted((pos(a, t), NIVEL[v]) for a, t, _, _, v in p.nuan if v in NIVEL)
    garfos = [(pos(a, t), pos(b, u), v) for a, t, b, u, v in p.nuan if v not in NIVEL]
    def f(c, q):
        x = c * 100 + q; at = [n for y, n in fix if y <= x + .01]; base_ = at[-1] if at else 0
        for a, b, v in garfos:
            if a <= x:
                alvo = next((n for y, n in fix if y >= b - .01), base_ + (10 if v == '<' else -10))
                if x < b: return base_ + (alvo - base_) * (x - a) / (b - a)
                if not any(a < y <= x + .01 for y, _ in fix): return alvo
        return base_
    return f

BATIDA = {  # (posição em semínimas, nota GM, força); a bateria só existe no áudio das faixas de acompanhamento
 'swing': [(0,51,66),(1,51,78),(1.5,51,56),(2,51,66),(3,51,78),(3.5,51,56),(1,44,62),(3,44,62),(0,36,34),(1,36,30),(2,36,34),(3,36,30)],
 'valsa': [(0,51,74),(1,51,64),(1.5,51,52),(2,51,64),(1,44,60),(0,36,44)],
 'cinco': [(0,51,74),(1,51,64),(1.5,51,52),(2,51,64),(3,51,74),(4,51,62),(1,44,58),(4,44,58),(0,36,48),(3,36,44)],
 'balada': [(0,51,50),(1,51,56),(1.5,51,40),(2,51,50),(3,51,56),(3.5,51,40),(1,44,46),(3,44,46),(0,36,30)],
 'bossa': [(i / 2, 42, 50 if i % 2 else 60) for i in range(8)] + [(0,36,62),(1.5,36,50),(2,36,62),(3.5,36,50)],
 'samba': [(i / 4, 70, 58 if i % 4 in (0, 3) else 42) for i in range(8)] + [(0,36,46),(1,36,76)]}
ARO = {'bossa': ([0, 1.5, 3], [1, 2.5]), 'samba': ([0, .5, 1, 1.5, 1.75], [.25, .75, 1, 1.5])}     # aro, em dois compassos
def bateria(p, t0, k, fim):
    st = p.banda; r = [(t0 + q, n, v) for q, n, v in BATIDA[st]]
    if st in ARO: r += [(t0 + q, 37, 60) for q in ARO[st][k % 2]]
    if st in ('swing', 'cinco') and k % 4 == 3: r.append((t0 + p.num - 1.5, 38, 44))      # uma conversa leve no fim de cada frase
    if st in ('swing', 'cinco', 'valsa') and k == 0: r.append((t0, 49, 50))
    return r

def plano(p, cap):
    """(bpm, swing, notas, destaques, pedal). Posições em semínimas, já com swing."""
    p.mei()                                  # define os ids das notas usados no SVG
    bpm = andamento(p); sw = soa_swing(p, cap)
    r = max(.56, min(.665, .665 - (bpm - 116) * .0011)) if sw else .5
    def w(q):
        if not sw: return float(q)
        i = q.numerator // q.denominator; x = float(q - i)
        return i + (x * 2 * r if x <= .5 else r + (x - .5) * 2 * (1 - r))
    notas, dest, trocas = [], [], []
    t0 = F(0); ligs = {}
    spq = 60 / bpm; nu = nuance(p); off = 1 if p.pick else 0; seq = ordem(p) * p.voltas
    for kb, bi in enumerate(seq):
        comp = max(sum((e['len'] for e in v[bi]), F(0)) for vs in p.parsed for v in vs) * 4
        for si, vs in enumerate(p.parsed):
            st = p.staves[si][0]; 
            for vi, v in enumerate(vs):
                pos = t0; lig = ligs.get((si, vi), {}); leg = False
                graça = []
                for e in v[bi]:
                    if e['grace']:
                        graça.append(e); continue
                    a, b = pos, pos + e['len'] * 4; pos = b
                    ta, tb = (float(a), float(b)) if e['tup'] else (w(a), w(b))
                    if e['kind'] in 'rs': lig = {}; continue
                    for k, g in enumerate(graça):
                        d = .075 / spq; ini = ta - d * (len(graça) - k)
                        for q, _, i in g['x']: notas.append([ini, ini + d * 1.2, midi(q), 66, si, None])
                    graça = []
                    ids = [e['id']] if e['kind'] == 'x' else [x[2] for x in e['x']]
                    dest.append((ta, tb, ids))
                    forte = 14 if 'acc' in e['art'] else 18 if 'marc' in e['art'] else 0
                    contra = a.denominator == 2 and e['d'] == 8
                    if '(' in e['slur']: leg = True
                    if ')' in e['slur']: leg = False
                    dur = .5 if 'stacc' in e['art'] else .62 if 'marc' in e['art'] else 1 if (leg or 'ten' in e['art'] or len(e.get('p', '')) > 1) else .97
                    if e['kind'] == 'x':
                        notas.append([ta, ta + .1, 37, 84 + forte, 9, None]); lig = {}; continue
                    alt = sorted(midi(q) for q, _, _ in e['x']); novo = {}
                    for m in alt:
                        if m in lig: n = lig[m]; n[1] = ta + (tb - ta) * dur
                        else:
                            vel = (84 if st == 't' else 68) if len(alt) == 1 else (76 if st == 't' and m == alt[-1] else 64 if st == 't' else 60)
                            if len(p.staves) == 1: vel = max(vel, 74)
                            vel = max(24, vel + round(nu(bi + 1 - off, float(a - t0))))
                            vel += forte + (5 if sw and contra else 0) + (3 if a == t0 else 0)
                            n = [ta, ta + (tb - ta) * dur, m, min(vel, 118), si, None]; notas.append(n)
                        if e['tie']: novo[m] = n
                    if e['arp']:          # arpejo: de baixo para cima, sobre o tempo
                        for k, m in enumerate(alt):
                            for n in notas[-len(alt):]:
                                if n[2] == m: n[0] += min(.05 * k / spq, (tb - ta) * .12 * k)
                    lig = novo
                ligs[si, vi] = lig
        if p.banda:
            for q, m, v in bateria(p, t0, kb, len(seq)): notas.append([w(F(q).limit_denominator(24)), w(F(q).limit_denominator(24)) + .12, m, v, 9, None])
        for bt, _ in (p.harm[bi] if p.harm else [(1, '')]): trocas.append(float(t0) + (bt - 1) * 4 / p.den)
        t0 += comp + (F(1) if p.livre and p.notime else 0)
    # mesma tecla repetida: solta um pouco antes do novo ataque
    por = {}
    for n in sorted(notas, key=lambda n: n[0]):
        k = (n[4] == 9, n[2]); a = por.get(k)
        if a and a[1] > n[0] - .02: 
            if n[0] - a[0] < .01: a[1] = max(a[1], n[1]); a[3] = max(a[3], n[3]); n[5] = 'dup'; continue
            a[1] = max(a[0] + .03, n[0] - .025)
        por[k] = n
    notas = [n for n in notas if n[5] != 'dup']
    if p.banda:
        for n in notas:
            if n[4] != 9: n[4] = 2; n[2] -= 12; n[3] = 92 if p.banda != 'balada' else 78     # contrabaixo: soa uma oitava abaixo do escrito
    t = tempo0(p).lower()
    ped = trocas if any(k in t for k in ('balada', 'rubato')) and 'swing' not in t and not p.banda or p.id in PEDE_PEDAL or p.ped else []
    return bpm, sw, notas, dest, ped, float(t0)

def vlq(n):
    o = [n & 127]; n >>= 7
    while n: o.append(n & 127 | 128); n >>= 7
    return bytes(reversed(o))
def trilha(evs):
    evs.sort(key=lambda e: (e[0], e[1])); o = b''; t = 0
    for tk, _, d in evs: o += vlq(tk - t) + d; t = tk
    o += b'\x00\xff\x2f\x00'; return b'MTrk' + struct.pack('>I', len(o)) + o
def meta(k, d): return bytes([255, k]) + vlq(len(d)) + d
def escreve_midi(arq, p, pl, titulo):
    bpm, sw, notas, dest, ped, fim = pl
    lead = max(0, -min((n[0] for n in notas), default=0))     # apogiatura antes do primeiro tempo
    lead = 1.0 if lead else 0.0                               # começa um tempo depois
    if p.banda: lead = float(p.num * 4 / p.den) * (2 if p.num == 2 else 1); notas = [[q - lead, q - lead + .1, 37, 86 if q == 0 else 70, 9, None] for q in range(int(lead))] + notas
    tk = lambda q: round((q + lead) * PPQ)
    kn = KEYS[p.key]; f = [(0, 0, meta(3, titulo.encode())), (0, 1, meta(0x51, round(6e7 / bpm).to_bytes(3, 'big'))),
        (0, 1, meta(0x58, bytes([p.num, {2: 1, 4: 2, 8: 3}[p.den], 24, 8]))), (0, 1, meta(0x59, struct.pack('bb', kn, int(p.key.endswith('m')))))]
    tr = [trilha(f)]
    canais = sorted({n[4] for n in notas})
    for c in canais:
        ch = 9 if c == 9 else c; nm = 'Ritmo' if c == 9 else 'Contrabaixo' if c == 2 else 'Mão direita' if p.staves[c][0] == 't' else 'Mão esquerda'
        ev = [(0, 0, meta(3, nm.encode()))] + ([(0, 1, bytes([192 | ch, 32 if c == 2 else 40 if c == 9 and p.banda == 'balada' else 0]))])
        for a, b, m, v, s, _ in notas:
            if s == c: ev += [(tk(a), 3, bytes([144 | ch, m, v])), (max(tk(b), tk(a) + 20), 2, bytes([128 | ch, m, 0]))]
        if ped and c != 9:
            for q in ped: ev += [(tk(q) + round(.02 * PPQ), 1, bytes([176 | ch, 64, 0])), (tk(q) + round(.14 * PPQ), 1, bytes([176 | ch, 64, 100]))]
            ev.append((tk(fim), 1, bytes([176 | ch, 64, 0])))
        tr.append(trilha(ev))
    open(arq, 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 1, len(tr), PPQ) + b''.join(tr))
    return lead

_fs = None
def sinte():
    global _fs
    if _fs: return _fs
    L = C.CDLL('libfluidsynth.so.3'); P, S, I, D = C.c_void_p, C.c_char_p, C.c_int, C.c_double
    for n, r, a in [('new_fluid_settings', P, []), ('fluid_settings_setnum', I, [P, S, D]), ('fluid_settings_setint', I, [P, S, I]), ('new_fluid_synth', P, [P]), ('fluid_synth_sfload', I, [P, S, I]),
        ('fluid_synth_program_select', I, [P, I, I, I, I]), ('fluid_synth_write_float', I, [P, I, P, I, I, P, I, I]), ('fluid_synth_noteon', I, [P, I, I, I]), ('fluid_synth_noteoff', I, [P, I, I]),
        ('fluid_synth_cc', I, [P, I, I, I]), ('fluid_synth_all_sounds_off', I, [P, I]), ('fluid_set_log_function', P, [I, P, P])]:
        f = getattr(L, n); f.restype = r; f.argtypes = a
    for i in range(1, 5): L.fluid_set_log_function(i, None, None)
    s = L.new_fluid_settings()
    for k, v in [(b'synth.sample-rate', SR), (b'synth.gain', .6), (b'synth.reverb.room-size', .45), (b'synth.reverb.damp', .4), (b'synth.reverb.level', .35), (b'synth.reverb.width', .6)]: L.fluid_settings_setnum(s, k, v)
    L.fluid_settings_setint(s, b'synth.chorus.active', 0); L.fluid_settings_setint(s, b'synth.polyphony', 200)
    y = L.new_fluid_synth(s); a = L.fluid_synth_sfload(y, SFP.encode(), 0); b = L.fluid_synth_sfload(y, SF.encode(), 0)
    assert a >= 0 and b >= 0, 'soundfont não carregou'
    for ch in (0, 1): assert L.fluid_synth_program_select(y, ch, b, 0, 0) == 0
    assert L.fluid_synth_program_select(y, 9, a, 128, 0) == 0
    L.sf_apoio, L.sf_banda = a, None
    _fs = (L, y); return _fs

def le_midi(arq):
    """leitor mínimo: devolve [(segundos, status, d1, d2)] e bpm. O MP3 sai do arquivo .mid, não do plano."""
    d = open(arq, 'rb').read(); ntr, ppq = struct.unpack('>HH', d[10:14]); i = 14; ev = []; us = 500000
    for _ in range(ntr):
        n = struct.unpack('>I', d[i+4:i+8])[0]; j = i + 8; f = j + n; i = f; t = 0; st = 0
        def vl(j):
            v = 0
            while True:
                b = d[j]; j += 1; v = v << 7 | b & 127
                if b < 128: return v, j
        while j < f:
            x, j = vl(j); t += x
            if d[j] >= 128: st = d[j]; j += 1
            if st == 255:
                k = d[j]; m, j = vl(j + 1)
                if k == 0x51: us = int.from_bytes(d[j:j+m], 'big')
                j += m
            elif st in (240, 247): m, j = vl(j); j += m
            else:
                k = 1 if st >> 4 in (12, 13) else 2; ev.append((t, st, d[j], d[j+1] if k == 2 else 0)); j += k
    ordem_ = lambda e: (e[0], 0 if e[1] >> 4 == 11 else 1 if e[1] >> 4 == 8 or e[3] == 0 else 2)
    return [(t * us / 1e6 / ppq, s, a, b) for t, s, a, b in sorted(ev, key=ordem_)], 6e7 / us

def mp3(arqm, arq, titulo, album, faixa):
    import numpy as np
    L, y = sinte(); ev, _ = le_midi(arqm)
    if any(s & 15 == 2 for _, s, _, _ in ev):
        if L.sf_banda is None: L.sf_banda = L.fluid_synth_sfload(y, SFB.encode(), 0); assert L.sf_banda >= 0
        assert L.fluid_synth_program_select(y, 2, L.sf_banda, 0, 32) == 0; bat = L.sf_banda
    else: bat = L.sf_apoio
    L.fluid_synth_program_select(y, 9, bat, 128, 0)
    for ch in (0, 1, 2, 9): L.fluid_synth_cc(y, ch, 64, 0); L.fluid_synth_all_sounds_off(y, ch)
    lixo = np.zeros((SR, 2), 'f4'); L.fluid_synth_write_float(y, SR, lixo.ctypes.data, 0, 2, lixo.ctypes.data, 1, 2)
    tot = int((ev[-1][0] + INICIO + CAUDA) * SR); buf = np.zeros((tot, 2), 'f4'); at = 0
    def ate(q):
        nonlocal at
        n = min(q, tot) - at
        if n > 0: ptr = buf.ctypes.data + at * 8; L.fluid_synth_write_float(y, n, ptr, 0, 2, ptr, 1, 2); at += n
    for t, s, a, b in ev:
        ate(int((t + INICIO) * SR)); ch = s & 15; k = s >> 4
        if k == 9 and b: L.fluid_synth_noteon(y, ch, a, b)
        elif k in (8, 9): L.fluid_synth_noteoff(y, ch, a)
        elif k == 12 and ch == 9: assert_ = L.fluid_synth_program_select(y, 9, bat, 128, a)
        elif k == 11: L.fluid_synth_cc(y, ch, a, b)
    ate(tot)
    f = int(.7 * SR); buf[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    buf = buf.mean(axis=1)
    pico = float(np.abs(buf).max()); assert pico > .005, arqm + ' mudo'
    seco = all(s & 15 == 9 for _, s, _, _ in ev); buf *= (.6 if seco else .8) / pico      # só estalos: o MP3 passa do pico original
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-codec:a', 'libmp3lame', '-b:a', '64k',
        '-metadata', f'title={titulo}', '-metadata', f'album={album}', '-metadata', 'artist=Piano Jazz do Zero', '-metadata', f'track={faixa}', arq], input=buf.tobytes(), capture_output=True)
    assert r.returncode == 0, r.stderr.decode()
    return tot / SR

def limpo(s):
    s = s.replace('♭', 'b').replace('♯', '#'); s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^A-Za-z0-9#]+', '-', s).strip('-').replace('#', 's')
def lista():
    """[(p, capítulo, ref, nome do item, legenda)] na ordem do livro"""
    import montar
    saidas, _, refs, _ = montar.carregar(); r = []
    for nomef, out in saidas:
        for o in out:
            if isinstance(o, str): continue
            cap = re.match(r'Ex\. (\w+)\.', o[2])
            cap = cap.group(1) if cap else ''
            if o[0] == 'P': r.append((o[1], cap, o[2], '', o[3] or '', nomef))
            else: r += [(p, cap, o[2], n.strip() or (f'parte {i+1}' if len(o[1]) > 1 else ''), o[3], nomef) for i, (n, p) in enumerate(o[1])]
    return r
def um(x):
    p, cap, ref, nome, leg, nomef, faixa = x
    d = f'{int(cap):02d}' if cap.isdigit() else 'apendice-' + cap if cap else '00'
    n = ref.split('.')[-1]; arq = f"{d.replace('apendice-', '')}.{int(n):02d}" + (f"-{limpo(nome)}" if nome else '') + f"-{limpo(p.id)}"
    os.makedirs(f'{RAIZ}/audio/midi/{d}', exist_ok=True); os.makedirs(f'{RAIZ}/audio/mp3/{d}', exist_ok=True)
    m, a = f'{RAIZ}/audio/midi/{d}/{arq}.mid', f'{RAIZ}/audio/mp3/{d}/{arq}.mp3'
    pl = plano(p, cap); bpm, sw, notas, dest, ped, fim = pl; tit = f'{ref}' + (f' · {nome}' if nome else '')
    lead = escreve_midi(m, p, pl, tit)
    ch = hashlib.sha1(open(m, 'rb').read() + (VERSAO + SF + tit).encode()).hexdigest()[:16]; marca = f'{RAIZ}/build/audiocache/{p.id}'
    s = 60 / bpm
    if not (os.path.exists(a) and os.path.exists(marca) and open(marca).read().split()[0] == ch):
        dur = mp3(m, a, tit, 'Piano Jazz do Zero, ' + (f'cap. {cap}' if cap.isdigit() else f'apêndice {cap}'), faixa); open(marca, 'w').write(f'{ch} {dur}')
    dur = float(open(marca).read().split()[1])
    return dict(id=p.id, cap=cap, ref=ref, nome=nome, bpm=bpm, swing=sw, dur=round(dur, 2), pedal=bool(ped), mp3=os.path.relpath(a, RAIZ), midi=os.path.relpath(m, RAIZ),
        n=len(notas), t=[[round(INICIO + (x + lead) * s, 2), round(INICIO + (z + lead) * s, 2), i] for x, z, i in dest])
def main():
    so = sys.argv[1:]; L = [x + (i + 1,) for i, x in enumerate(lista())]
    if so: L = [x for x in L if any(x[0].id.startswith(q) for q in so)]
    os.makedirs(f'{RAIZ}/build/audiocache', exist_ok=True)
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(um, L, chunksize=8))
    if not so: json.dump(R, open(f'{RAIZ}/build/audio.json', 'w'), ensure_ascii=False)
    print(len(R), 'áudios,', round(sum(r['dur'] for r in R) / 60), 'min,', round(sum(os.path.getsize(f"{RAIZ}/{r['mp3']}") for r in R) / 1e6, 1), 'MB')
    if len(R) < 40: [print(r['ref'], r['id'], r['bpm'], 'swing' if r['swing'] else 'igual', r['dur'], 'pedal' if r['pedal'] else '') for r in R]
if __name__ == '__main__': main()
