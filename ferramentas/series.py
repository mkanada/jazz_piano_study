"""Séries de exercícios geradas nos 12 tons."""
from partitura import Partitura, parse_bar
from fractions import Fraction
from teoria import *
import re
_n = [0]
def P(nome, k, **kw):
    kw.setdefault('fim', True); kw.setdefault('w', 1.0); kw.setdefault('bpl', 8)
    return Partitura(f"s_{nome}_{k.replace('#','s')}", **kw)

RH = {'C':'123123412312345','F':'123412312341234','Bb':'212312341231234','Eb':'312341231234123','Ab':'341231234123123','Db':'231234123123412','Gb':'234123123412312'}
LH = {'C':'543213214321321','B':'432143213214321','Bb':'321432132143213','Gb':'432132143213214'}
for k in 'GDAEB': RH[k] = RH['C']
for k in 'GDAEF': LH[k] = LH['C']
for k in ('Eb','Ab','Db'): LH[k] = LH['Bb']

def escalas_maiores(grupo):
    ks = {'1':['C','G','D','A'],'2':['E','B','F','Bb'],'3':['Eb','Ab','Db','Gb']}[grupo]; it = []
    for k in ks:
        o = '1 2 3 4 5 6 7 1 2 3 4 5 6 7 1'
        def m(mn, F):
            s = [nome(p) for p in pilha(k, o, mn, False)]; f = list(F)
            up = [f"{n}-{d}" for n, d in zip(s, f)]; up[0] = up[0].replace('-', '/8-'); dn = s[-2:0:-1]
            x = up + dn + [s[0] + '/2']; return ' '.join(x[:8]) + ' | ' + ' '.join(x[8:16]) + ' | ' + ' '.join(x[16:24]) + ' | ' + ' '.join(x[24:])
        lo = 48 if k in ('C','D','Db','Eb','E') else 41
        it.append((SOL[k], P('esc', k, key=k, t=m(lo + 12, RH[k]), b=m(lo - (12 if lo > 45 else 0), LH[k]))))
    return 'Escalas maiores em duas oitavas, mãos juntas. Dedilhado impresso na subida; na descida, use o mesmo ao contrário.', it

def triades(tipo):
    d = '1 3 5' if tipo == 'maior' else '1 b3 5'; it = []; sfx = '' if tipo == 'maior' else 'm'
    for i in range(0, 12, 3):
        ks = CICLO[i:i+3]; t = []; b = []; h = []
        for k in ks:
            r = k if tipo == 'maior' else {'Db':'C#','Gb':'F#','Ab':'G#'}.get(k, k)
            p = pilha(r, d + ' ' + d + ' 1', 60 if PC[r[0].lower()] < 8 else 55); q = [(a, c, o - 1) for a, c, o in p]
            f = lambda x, fr: ' '.join('+'.join(nome(y) for y in x[j:j+3]) + (f'/4-{fr[0]}' if j == 0 else f'-{fr[j]}') for j in range(4))
            t.append(f(p, ['135','125','135','135'])); b.append(f(q, ['531','531','521','531'])); h.append(r + sfx)
        it.append((' '.join('' for _ in ks), P('tri' + tipo, str(i), t=' | '.join(t), b=' | '.join(b), h=' | '.join(h))))
    return f'Tríades {"maiores" if tipo == "maior" else "menores"} nos 12 tons: fundamental, 1ª inversão, 2ª inversão, fundamental uma oitava acima.', it

def setimas(ini):
    it = []; i0 = int(ini)
    for k in CICLO[i0:i0+6]:
        T = [('maj7','1 3 5 7'),('7','1 3 5 b7'),('m7','1 b3 5 b7'),('m7b5','1 b3 b5 b7'),('dim7','1 b3 b5 bb7')]
        lo = 60 if PC[k[0].lower()] < 8 else 55
        t = ' | '.join(ac(k, d, lo, '1') for _, d in T); b = ' | '.join(ac(k, d, lo - 12, '1') for _, d in T)
        it.append((SOL[k], P('set', k, t=t, b=b, h=' | '.join(k + s for s, _ in T))))
    return 'Os cinco acordes de sétima sobre cada fundamental. Note que de um para o seguinte cai sempre pelo menos uma nota meio tom.', it

def _grafia(orig, novo, h, k):
    """acorde cuja cifra foi simplificada (F♭7 -> E7): as notas seguem a cifra nova. Tríade sobre 7(♯9,♭13): grafia da própria tríade"""
    if not novo or not h: return novo
    saida = []; ult = None; do = do_ = (4, 0)
    for bo, bn, hc in zip(orig.split('|'), novo.split('|'), h.split('|')):
        ev, do_ = parse_bar(bo, do_, 'grafia'); cs = hc.split(); tot = sum(e['len'] for e in ev)
        ini = [Fraction(int(c.split('@')[1]) - 1, 4) if '@' in c else tot * j / len(cs) for j, c in enumerate(cs)]
        pos = 0; toks = []; it = iter(ev)
        for to, tn in zip(bo.split(), bn.split()):
            if to in '{}': toks.append(tn); continue
            e = next(it); c = ult
            for a, x in zip(ini, cs):
                if a <= pos and x != '%': c = x.split('@')[0]
            pos += e['len']
            if e['kind'] == 'n' and c:
                r0 = re.match(r'[A-G](?:bb|##|b|#)?', c).group(0); g = L.index(r0[0].lower()); l0, a0 = rt('C'); l1, a1 = rt(k)
                nl = L[(g + L.index(l1)) % 7]; na = (midi((*rt(r0), 4)) + PC[l1] + a1 - PC[nl] + 6) % 12 - 6; cru = (nl, na); simp = simples(cru, True)
                muda = simp != cru; tri = None
                if '#9,b13' in c and len(e['p']) == 3:
                    b6 = grau(raiz(simp), 'b6')
                    if abs(b6[1]) > 1: tri = [grau(raiz(simples(b6)), d) for d in ('1', '3', '5')]
                velhas_ = iter(e['p'])
                def troca(m):
                    lo, _, _o = next(velhas_); alvo = midi((m.group(1), ACC[m.group(2) or ''], int(m.group(3))))
                    if tri: p = next(x for x in tri if (PC[x[0]] + x[1] - alvo) % 12 == 0)
                    elif muda:
                        n = L[(L.index(simp[0]) + L.index(lo) - g) % 7]; p = simples((n, (alvo - PC[n] + 6) % 12 - 6))
                    else: return m.group(0)
                    return nome(next((*p, o) for o in range(9) if midi((*p, o)) == alvo))
                m = re.match(r'[^/>\'_^~()]+', tn); tn = PIT.sub(troca, m.group(0)) + tn[m.end():]
            toks.append(tn)
        for x in cs:
            if x != '%': ult = x.split('@')[0]
        saida.append(' '.join(toks))
    return ' | '.join(saida)
def _tr(nome_, leg, t, h, b=None, l=None, key=True, desce=None, ordem=None, menor=False, lb=None, meter='4/4', limb=None, limt=None, bpl=8):
    it = []; LB = limb if limb and limb != 'junto' else (38, 64)
    for k in (ordem or CICLO):
        def aj(x, lo, hi):
            if x is None: return None
            c = [transpor(x, k, z) for z in (False, True)]
            def cen(y):
                m = [midi((a, ACC[q or ''], int(o))) for a, q, o in PIT.findall(y)]; return (max(0, lo - min(m)) + max(0, max(m) - hi), abs((min(m) + max(m)) / 2 - (lo + hi) / 2))
            return min(c, key=cen)
        tt = aj(t, *(limt or (58, 84))); bb = aj(b, *(LB))
        kk = k if key else 'C'
        if menor and key: kk = {'Db':'C#','Gb':'F#','Ab':'G#'}.get(k, k) + 'm'
        kr = {'Db':'C#','Gb':'F#','Ab':'G#'}.get(k, k) if menor else k
        if kr != k:
            tt = aj_k(t, kr, limt or (58, 84)); bb = aj_k(b, kr, LB)
        if limb == 'junto':                              # as mãos andam coladas (drop 2): a esquerda transpõe com a direita
            bb = next(x for x in (transpor(b, kr, z) for z in (False, True) if transpor(t, kr, z) == tt))
        tt = _grafia(t, tt, h, kr); bb = _grafia(b, bb, h, kr)
        it.append((SOL[kr], P(nome_, k, key=kk, t=tt, b=bb, h=transpor_cifra(h, kr) if h else None, l=l, lb=lb, meter=meter, bpl=bpl)))
    return leg, it
def aj_k(x, k, lim):
    if x is None: return None
    lo, hi = lim; c = [transpor(x, k, z) for z in (False, True)]
    def cen(y):
        m = [midi((a, ACC[q or ''], int(o))) for a, q, o in PIT.findall(y)]; return (max(0, lo - min(m)) + max(0, max(m) - hi), abs((min(m) + max(m)) / 2 - (lo + hi) / 2))
    return min(c, key=cen)

def linha(nome_, leg, h, t='', b='', l='', key='1', menor='0', limt='', limb='', meter='4/4', lb=''):
    """transpõe uma frase escrita em dó para os 12 tons"""
    g = lambda s: s if s == 'junto' else tuple(map(int, s.split(','))) if s else None
    return _tr(nome_, leg, t or None, h or None, b or None, l or None, key == '1', None, None, menor == '1', lb or None, meter, g(limb), g(limt))

def escala12(nome_, leg, esc, cif='', ini='0', fim='12', baixo='1'):
    """escala de 7/5/6/8 notas subindo e descendo sobre cada fundamental, sem armadura"""
    it = []; d = ESC[esc]; n = len(d.split())
    for k in CICLO[int(ini):int(fim)]:
        if esc in ('alterada','lócrio','lócrio ♮2','menor melódica','menor harmônica','frígio','diminuta (T-S)','diminuta (S-T)','blues','pentatônica menor','eólio'): k = {'Db':'C#','Gb':'F#','Ab':'G#'}.get(k, k)
        lo = 60 if PC[k[0].lower()] < 8 else 57
        s = [nome(p) for p in pilha(k, d + ' 1', lo, True)]; x = s + s[-2::-1]
        # completa o compasso com uma nota longa
        tot = len(x) - 1; bars = (tot + 7) // 8; x[0] += '/8'; falta = bars * 8 - tot
        longo = {1:'8',2:'4',3:'4.',4:'2',6:'2.',7:'2..',8:'1'}
        if falta == 0: bars += 1; falta = 8
        x[-1] += '/' + longo[falta]
        t = ' | '.join(' '.join(x[i:i+8]) for i in range(0, len(x), 8))
        it.append((SOL[k], P(nome_, k, t=t, h=(k + cif + ' | %' * (bars - 1)) if cif else None, w=1.0)))
    return leg, it

def linhas(nome_, leg, h, t='', b='', bpl='4', key='1', menor='0', limt='', limb='', ini='0', fim='12'):
    """como linha(), mas com várias linhas por tom"""
    g = lambda s: tuple(map(int, s.split(','))) if s else None
    return _tr(nome_, leg, t or None, h or None, b or None, None, key == '1', None, CICLO[int(ini):int(fim)], menor == '1', None, '4/4', g(limb), g(limt), int(bpl))

def dicionario(k):
    it = []; lo = 60 if PC[k[0].lower()] < 8 else 55
    def fila(T, i, clave):
        x = ' | '.join(ac(k, d, lo if clave == 't' else 48, '1') for _, d in T); h = ' | '.join(k + s for s, _ in T)
        return P('dic' + i, k, h=h, fim=False, **{clave: x})
    it.append(('Fund.', fila([('maj7','1 3 5 7'),('6','1 3 5 6'),('m7','1 b3 5 b7'),('m6','1 b3 5 6'),('mMaj7','1 b3 5 7')], '1', 't')))
    it.append(('', fila([('7','1 3 5 b7'),('7sus4','1 4 5 b7'),('7#5','1 3 #5 b7'),('m7b5','1 b3 b5 b7'),('dim7','1 b3 b5 bb7')], '2', 't')))
    it.append(('Rootless A', fila([('maj7','3 5 7 9'),('m7','b3 5 b7 9'),('13','3 13 b7 9'),('7alt','3 b13 b7 #9'),('m7b5','b3 b5 b7 1'),('m6','b3 5 6 9')], '3', 'b')))
    it.append(('Rootless B', fila([('maj7','7 9 3 5'),('m7','b7 9 b3 5'),('13','b7 9 3 13'),('7alt','b7 #9 3 b13'),('m7b5','b7 1 b3 b5'),('m6','6 9 b3 5')], '4', 'b')))
    T = [('maj7','3 7 9'),('m7','b3 b7 9'),('13','b7 3 13'),('7(b9)','3 b7 b9'),('7(#9)','3 b7 #9'),('7(#11)','b7 3 #11')]
    r = nome(oit(rt(k), 36 if PC[k[0].lower()] < 8 else 33))
    if midi(oit(rt(k), 33)) >= 33: r = nome(oit(rt(k), 36))
    it.append(('Duas mãos', P('dic5', k, h=' | '.join(k + s for s, _ in T), t=' | '.join(ac(k, d, 60 if '3 b7' in d or d.startswith('3') or d.startswith('b3') else 58, '1') for _, d in T), b=' | '.join(f'{r}/1' for _ in T), fim=False)))
    return f'{SOL[k]}: posição fundamental, rootless e duas mãos.', it

def escalario(k):
    N = [('Maior','jônio'),('Dórica','dórico'),('Mixolídia','mixolídio'),('Lídia','lídio'),('Lídia ♭7','lídio ♭7'),('Menor melódica','menor melódica'),('Menor harmônica','menor harmônica'),('Lócria','lócrio'),
         ('Alterada','alterada'),('Diminuta semitom–tom','diminuta (S-T)'),('Pentatônica menor','pentatônica menor'),('Blues','blues'),('Pentatônica maior','pentatônica maior'),('Bebop dominante','bebop dominante'),
         ('Tons inteiros','tons inteiros'),('Diminuta tom–semitom','diminuta (T-S)'),('Lócria ♮2','lócrio ♮2'),('Blues maior','blues maior')]
    it = []; lo = 60 if PC[k[0].lower()] < 8 else 55
    for i in range(0, len(N), 2):
        q = N[i:i+2]; t = ' | '.join(seq(k, ESC[e] + ' 1', lo, '4') for _, e in q)
        it.append(('', P('esl' + str(i), k, t=t, livre=True, notime=True, dirs={j + 1: n for j, (n, _) in enumerate(q)}, fim=False)))
    return f'Escalas a partir de {SOL[k]}.', it

# ---------- técnica, com dedilhado
TONICAS = ['C','G','D','A','E','B','F#','C#','G#','Eb','Bb','F']          # menores, pelo ciclo das quintas
def _dedos(k, tipo):
    """dedos da subida em duas oitavas (15 notas) para as duas mãos"""
    if k in 'CGDAE': return '123123412312345', '543213214321321'
    if k == 'F': return '123412312341234', '543213214321321'
    if k == 'B': return '123123412312345', '432143213214321'
    if k == 'Bb': return '212312341231234', '213214321321432'
    if k == 'Eb': return '312341231234123', '214321321432132'
    if k == 'F#': return ('341231234123123' if tipo == 'harm' else '231234123123412'), '432132143213214'
    if k == 'C#': return ('341231234123123' if tipo == 'harm' else '231234123123412'), '321432132143213'
    if k == 'G#': return '341231234123123', '321432132143213'
def _confere_dedos(ns, ds, mao, quem):
    """polegar nunca em tecla preta; cruzamento só com o polegar"""
    ps = [midi(p) for p in ns]; ds = list(map(int, ds)); s = 1 if mao == 'd' else -1
    for i, (m, d) in enumerate(zip(ps, ds)):
        assert not (d == 1 and m % 12 in (1, 3, 6, 8, 10)), (quem, mao, i, 'polegar em preta')
        if i:
            sobe = (m - ps[i-1]) * s; dd = d - ds[i-1]
            assert dd and (dd > 0) == (sobe > 0) or (d == 1 and ds[i-1] > 1) or (ds[i-1] == 1 and d > 1), (quem, mao, i, ds[i-1], d)
def menores(tipo):
    graus = {'harm': '1 2 b3 4 5 b6 7', 'mel': '1 2 b3 4 5 6 7'}[tipo]; it = []
    for k in TONICAS:
        lo = 48 if PC[k[0].lower()] + ACC[k[1:]] <= 4 else 41
        def m(mn, F, mao):
            ns = pilha(k, graus + ' ' + graus + ' 1', mn, True); _confere_dedos(ns, F, mao, (tipo, k)); s = [nome(p) for p in ns]
            up = [f"{n}-{d}" for n, d in zip(s, F)]; up[0] = up[0].replace('-', '/8-'); x = up + s[-2:0:-1] + [s[0] + '/2']
            return ' | '.join(' '.join(x[i:i+8]) for i in (0, 8, 16, 24))
        d, e = _dedos(k, tipo)
        it.append((SOL[k].replace('Sol♯', 'Sol♯') + 'm', P('esm' + tipo[0], k, key=k + 'm', t=m(lo + 12, d, 'd'), b=m(lo - (12 if lo > 45 else 0), e, 'e'))))
    return ('Escalas menores ' + {'harm': 'harmônicas', 'mel': 'melódicas (a do jazz: igual na subida e na descida)'}[tipo] + ', duas oitavas, mãos juntas. Dedilhado impresso na subida; desça com o mesmo.'), it
def _arp(k, degs, lo, mao):
    ns = pilha(k, degs + ' ' + degs + ' 1', lo, True); br = [i for i in range(4) if midi(ns[i]) % 12 not in (1, 3, 6, 8, 10)]
    i = br[0] if br else 0
    if mao == 'd': ds = [j + 2 if j < i else (j - i) % 4 + 1 for j in range(9)]      # começa em 2, não em 4
    else: ds = [(i - j) % 4 + 1 for j in range(9)]
    if i == 0: ds[8 if mao == 'd' else 0] = 5                       # a ponta: dedo 5
    if br: _confere_dedos(ns, ''.join(map(str, ds)), mao, (k, degs))
    return [nome(p) for p in ns], ds
def arpejos():
    it = []; T = [('maj7','1 3 5 7'),('7','1 3 5 b7'),('m7','1 b3 5 b7'),('m7b5','1 b3 b5 b7')]
    for k in CICLO:
        lo = 48 if PC[k[0].lower()] + ACC[k[1:]] <= 4 else 41
        def m(mn, mao):
            c = []
            for _, g in T:
                n, d = _arp(k, g, mn, mao); c.append(' '.join(f'{x}-{y}' if j else f'{x}/8-{y}' for j, (x, y) in enumerate(zip(n[:8], d)))); c.append(f'{n[8]}-{d[8]} ' + ' '.join(n[7:0:-1]))
            return ' | '.join(c) + f' | {n[0]}/1'
        it.append((SOL[k], P('arp', k, t=m(lo + 12, 'd'), b=m(lo - (12 if lo > 45 else 0), 'e'), h=' | '.join(f'{k}{q} | %' for q, _ in T) + ' | %', bpl=[4, 5])))
    return 'Arpejos de sétima em duas oitavas: maj7, 7, m7 e m7♭5 sobre a mesma fundamental, sem parar. Dedilhado na subida.', it
def diminutos():
    it = []
    for k in ('C', 'C#', 'D'):
        r = []
        for mn, mao in ((60, 'd'), (36, 'e')):
            n, d = _arp(k, '1 b3 b5 bb7', mn, mao); r.append(' '.join(f'{x}-{y}' if j else f'{x}/8-{y}' for j, (x, y) in enumerate(zip(n[:8], d))) + f' | {n[8]}-{d[8]} ' + ' '.join(n[7:0:-1]) + f' | {n[0]}/1')
        it.append((SOL[k], P('ard', k, t=r[0], b=r[1], h=f'{k}dim7 | % | %')))
    return 'Os três arpejos diminutos. Cada um serve a quatro fundamentais.', it

# ---------- walking bass gerado por regra, para as faixas de acompanhamento
QUAL = [('maj7','3 5 7'),('m7b5','b3 b5 b7'),('mMaj7','b3 5 7'),('dim7','b3 b5 bb7'),('m7','b3 5 b7'),('m6','b3 5 6'),('6','3 5 6'),('7sus4','4 5 b7'),('7alt','3 #5 b7'),('7','3 5 b7'),('m','b3 5 b3'),('','3 5 6')]
PASSA = {'b3': '2 4', '3': '2 6', '4': '2 6'}
def _cif(c):
    m = re.match(r'([A-G](?:b|#)?)(.*)$', c); q = m.group(2); g = next(d for n, d in QUAL if q.startswith(n)); return m.group(1), g.split()
def _perto(p, ref, lo, hi):
    """a nota p na oitava mais próxima de ref, dentro da extensão"""
    c = [(p[0], p[1], o) for o in range(1, 5) if lo <= midi((p[0], p[1], o)) <= hi]; return min(c, key=lambda q: (abs(midi(q) - ref), midi(q)))
def andar(acordes, lo=39, hi=62):
    """[(cifra, tempos)] -> notas em semínimas: 1 no tempo 1, notas do acorde no meio, aproximação no fim. Fecha em círculo."""
    from itertools import product
    out = []; rs = []; ref = 46
    for c, _ in acordes: r, _g = _cif(c); q = _perto(simples(rt(r), True), ref, lo, hi - 5); rs.append(q); ref = (midi(q) + 47) // 2
    usados = []
    for i, (c, n) in enumerate(acordes):
        r, g = _cif(c); R = rs[i]; N = rs[(i + 1) % len(rs)]; nr = raiz(N)
        mesma = _cif(acordes[(i + 1) % len(acordes)][0])[0] == r
        cand = {}
        for d in g + ['1'] + PASSA[g[0]].split():
            for o in range(1, 5):
                p = (*simples(grau(r, d)), o)
                if lo - 2 <= midi(p) <= hi: cand[midi(p)] = (p, 0 if d in g or d == '1' else 2.5)
        ap = {}
        for d, cu in (('b2', 0), ('7', 0), ('2', 1), ('b7', 1), ('5', 1.5)):
            p0 = simples(grau(nr, d), True)
            for o in range(1, 5):
                p = (*p0, o); x = midi(p) - midi(N)
                if lo - 2 <= midi(p) <= hi and (abs(x) <= 2 or d == '5' and abs(x) in (5, 7)): ap.setdefault(midi(p), (p, cu))
        melhor = None
        for meio in product(cand, repeat=n - 2):
            for a in ap:
                m = [midi(R), *meio, a, midi(N)]
                if any(x == y for x, y in zip(m, m[1:])): continue
                cu = sum(cand[x][1] for x in meio) + ap[a][1] + sum(max(0, abs(y - x) - 4) * .8 for x, y in zip(m, m[1:]))
                cu += sum((y - x) * (z - y) < 0 for x, y, z in zip(m, m[1:], m[2:])) * .9 + (len(set(m[:-1])) < n) * 2
                fo = tuple(x - m[0] for x in m[1:-1]); cu += 1.6 * usados[-6:].count(fo)
                if n > 2 and meio and cand[meio[-1]][1] > 0: cu += 1
                if melhor is None or cu < melhor[0]: melhor = (cu, meio, a, fo)
        if melhor is None: raise ValueError(f'walking sem saída em {c}')
        usados.append(melhor[3]); out += [R, *[cand[x][0] for x in melhor[1]], ap[melhor[2]][0]]
    return out
def _tempos(h, n):
    """'F7 | % | Cm7 F7' -> [(cifra, tempos)] por compasso"""
    ac_ = []; ult = None
    for b in h.split('|'):
        cs = b.split(); cs = [ult] if cs == ['%'] else cs
        if any('@' in c for c in cs):                    # 'Cm7 Gm7@4': o tempo em que cada acorde entra
            ini = [int(c.split('@')[1]) if '@' in c else 1 for c in cs] + [n + 1]; cs = [c.split('@')[0] for c in cs]; ac_ += [(c, y - x) for c, x, y in zip(cs, ini, ini[1:])]
        else: ac_ += [(c, n // len(cs)) for c in cs]
        ult = cs[-1]
    return ac_
def faixa(nome_, leg, estilo, tom, andamento_, voltas, h, bpl='4', marks=''):
    n = {'valsa': 3, 'samba': 2, 'cinco': 5}.get(estilo, 4); A = _tempos(h, n); hb = [b.split() for b in h.split('|')]
    if estilo in ('swing', 'valsa'): ns = [nome(p) for p in andar(A)]; ns[0] += '/4'; ns = [' '.join(ns[i:i+n]) for i in range(0, len(ns), n)]
    else:
        ns = []; ref = 45; it = iter(A); resto = 0; comp = []
        for c, t in A:
            r, g = _cif(c); R = _perto(simples(rt(r), True), ref, 39, 53); ref = (midi(R) + 46) // 2
            q5 = simples(grau(r, 'b5' if 'b5' in g else '5'), True); V = _perto(q5, midi(R) - 3 if midi(R) > 46 else midi(R) + 7, 38, 60); a, v = nome(R), nome(V)
            comp += {('bossa', 4): f'{a}/4. {v}/8 {v}/4. {a}/8', ('bossa', 2): f'{a}/4. {v}/8', ('samba', 2): f'{a}/8. {a}/16 {v}/4>', ('samba', 1): f'{a}/8 {v}>',
                     ('balada', 4): f'{a}/2 {v}/4. {v}/8', ('balada', 2): f'{a}/4. {v}/8' if len(comp) % 2 else f'{a}/2', ('balada', 1): f'{a}/4', ('cinco', 3): f'{a}/4. {v}/8 {a}/4', ('cinco', 2): f'{a}/4 {v}', ('cinco', 5): f'{a}/4. {v}/8 {v}/4 {a}/4 {v}'}[estilo, t],
            resto += t
            if resto == n: ns.append(' '.join(comp)); comp = []; resto = 0
    kw = dict(marks={int(x.split(':')[0]): x.split(':')[1] for x in marks.split(';')}) if marks else {}
    return leg, [('', P('fx', nome_, key=tom, b=' | '.join(ns), h=h, tempo=andamento_, bpl=int(bpl), meter={3: '3/4', 2: '2/4', 5: '5/4'}.get(n, '4/4'), banda=estilo, voltas=int(voltas), **kw))]
