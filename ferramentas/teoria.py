"""Grafia de intervalos, voicings, escalas, transposição e verificação cifra x notas."""
import re
from partitura import PC, ACC, midi, PIT
L = 'cdefgab'
GR = {1:0,2:2,3:4,4:5,5:7,6:9,7:11}
CICLO = ['C','F','Bb','Eb','Ab','Db','Gb','B','E','A','D','G']
SOL = {'C':'Dó','F':'Fá','Bb':'Si♭','Eb':'Mi♭','Ab':'Lá♭','Db':'Ré♭','Gb':'Sol♭','B':'Si','E':'Mi','A':'Lá','D':'Ré','G':'Sol','F#':'Fá♯','C#':'Dó♯','G#':'Sol♯'}
AS = {0:'',1:'#',2:'##',-1:'b',-2:'bb'}

def rt(r): return r[0].lower(), ACC[r[1:]]
def grau(root, d):
    """'b3' de 'C' -> ('e',-1)"""
    m = re.match(r'(b*|#*)(\d+)$', d); a = m.group(1); n = int(m.group(2))
    l, ac = rt(root); k = (n - 1) % 7
    li = L.index(l) + k; nl = L[li % 7]
    alvo = PC[l] + ac + GR[k+1] + (a.count('#') - a.count('b'))
    x = (alvo - PC[nl] + 6) % 12 - 6
    return nl, x
FACIL = {('c',-1):('b',0),('f',-1):('e',0),('b',1):('c',0),('e',1):('f',0)}
def simples(p, tudo=False):
    """evita dobrados; com tudo=True evita também dó♭, fá♭, si♯, mi♯"""
    l, a = p
    if abs(a) >= 2 or (tudo and (l, a) in FACIL):
        pc = (PC[l] + a) % 12
        if tudo and (l, a) in FACIL: return FACIL[(l, a)]
        for na in ((0,) + ((-1, 1) if a < 0 else (1, -1))):     # bemol dobrado vira bemol, nunca sustenido
            for nl in L:
                if (PC[nl] + na) % 12 == pc and (nl, na) not in FACIL: return nl, na
    return p
def oit(p, minimo):
    """menor altura >= minimo (midi)"""
    l, a = p
    for o in range(0, 9):
        if midi((l, a, o)) >= minimo: return (l, a, o)
def nome(p): return f"{p[0]}{AS[p[1]]}{p[2]}"
def raiz(p): return p[0].upper() + AS[p[1]]
def grauR(root, d): return raiz(simples(grau(root, d), True)) if abs(grau(root, d)[1]) > 1 else raiz(grau(root, d))
def pilha(root, degs, minimo, simp=True):
    out = []; m = minimo
    for d in degs.split():
        p = grau(root, d)
        if simp: p = simples(p)
        q = oit(p, m); out.append(q); m = midi(q) + 1
    return out
def ac(root, degs, minimo, dur='', simp=True): return '+'.join(nome(p) for p in pilha(root, degs, minimo, simp)) + (f'/{dur}' if dur else '')
def seq(root, degs, minimo, dur='', simp=True):
    x = [nome(p) for p in pilha(root, degs, minimo, simp)]
    if dur: x[0] += f'/{dur}'
    return ' '.join(x)

ESC = {'jônio':'1 2 3 4 5 6 7','dórico':'1 2 b3 4 5 6 b7','frígio':'1 b2 b3 4 5 b6 b7','lídio':'1 2 3 #4 5 6 7','mixolídio':'1 2 3 4 5 6 b7','eólio':'1 2 b3 4 5 b6 b7','lócrio':'1 b2 b3 4 b5 b6 b7',
 'menor melódica':'1 2 b3 4 5 6 7','menor harmônica':'1 2 b3 4 5 b6 7','alterada':'1 b2 b3 b4 b5 b6 b7','lídio ♭7':'1 2 3 #4 5 6 b7','lócrio ♮2':'1 2 b3 4 b5 b6 b7','mixolídio ♭9♭13':'1 b2 3 4 5 b6 b7',
 'diminuta (T-S)':'1 2 b3 4 b5 b6 6 7','diminuta (S-T)':'1 b2 b3 3 #4 5 6 b7','tons inteiros':'1 2 3 #4 #5 b7','pentatônica maior':'1 2 3 5 6','pentatônica menor':'1 b3 4 5 b7','blues':'1 b3 4 b5 5 b7','blues maior':'1 2 b3 3 5 6',
 'bebop dominante':'1 2 3 4 5 6 b7 7','bebop maior':'1 2 3 4 5 #5 6 7','bebop dórico':'1 2 b3 3 4 5 6 b7'}
ARM = {-7:'Cb',-6:'Gb',-5:'Db',-4:'Ab',-3:'Eb',-2:'Bb',-1:'F',0:'C',1:'G',2:'D',3:'A',4:'E',5:'B',6:'F#'}

# ---- transposição de texto na notação compacta
def transpor(txt, para, desce=None, de='C'):
    """transpõe de 'de' para 'para'; desce=True leva para baixo"""
    l0, a0 = rt(de); l1, a1 = rt(para)
    dl = (L.index(l1) - L.index(l0)) % 7; ds = (PC[l1] + a1 - PC[l0] - a0) % 12
    if desce is None: desce = ds > 6
    if desce and ds: dl -= 7; ds -= 12
    def f(m):
        l, a, o = m.group(1), ACC[m.group(2) or ''], int(m.group(3))
        n = L.index(l) + 7 * o + dl; nl, no = L[n % 7], n // 7
        na = midi((l, a, o)) + ds - midi((nl, 0, no))
        if abs(na) > 1:
            alvo = midi((l, a, o)) + ds; s = simples((nl, na)); q = [(s[0], s[1], k) for k in range(9) if midi((s[0], s[1], k)) == alvo][0]
            return nome(q)
        return nome((nl, na, no))
    return PIT.sub(f, txt)
def transpor_cifra(h, para, de='C'):
    l0, a0 = rt(de); l1, a1 = rt(para)
    dl = (L.index(l1) - L.index(l0)) % 7; ds = (PC[l1] + a1 - PC[l0] - a0) % 12
    def f(m):
        l = m.group(1).lower(); a = ACC[m.group(2)]
        nl = L[(L.index(l) + dl) % 7]; na = (PC[l] + a + ds - PC[nl] + 6) % 12 - 6
        return raiz(simples((nl, na), True))
    return re.sub(r'(?<![A-Za-z])([A-G])(bb|##|b|#|)(?=[^a-z]|m|maj|dim|sus|alt|$)', f, h)

# ---- cifra -> notas admissíveis
def cifra_pcs(c):
    c = c.split('/')[0]
    m = re.match(r'([A-G])(##|bb|b|#)?(.*)$', c)
    if not m: return None
    r = PC[m.group(1).lower()] + ACC[m.group(2) or '']; q = m.group(3).replace('(', '').replace(')', '').replace(',', '')
    if q.startswith('maj7#11'): S = [0,2,4,6,7,9,11]
    elif q.startswith('maj7#5'): S = [0,2,4,6,8,9,11]
    elif q.startswith('maj') or q in ('', '6', '69', 'add9'): S = [0,2,4,7,9,11]
    elif q.startswith('mMaj') or q in ('m6','m69'): S = [0,2,3,5,7,9,11]
    elif q.startswith('m7b5'): S = [0,2,3,5,6,8,10]
    elif q.startswith('dim'): S = [0,2,3,5,6,8,9,11]
    elif q.startswith('m'): S = [0,2,3,5,7,9,10]
    elif 'alt' in q: S = [0,1,3,4,6,8,10]
    elif 'sus' in q: S = [0,2,5,7,9,10] + ([1] if 'b9' in q else []) + [4]
    elif q[0] in '79' or q.startswith('13'):
        S = {0,4,10,7,9,2}
        if '#5' in q or 'b13' in q: S -= {7,9}; S |= {8}
        if 'b5' in q or '#11' in q: S |= {6}
        if 'b9' in q: S -= {2}; S |= {1,3}
        if '#9' in q: S -= {2}; S |= {1,3}
    else: return None
    return {(r + x) % 12 for x in S}, r % 12

INFO = []
def verificar(p):
    """lista notas suspeitas: mão esquerda (acordes) fora da escala do acorde, e extensões > 10ª"""
    av = []
    for si, voices in enumerate(p.parsed):
        st = p.staves[si][0]
        for v in voices:
            for bi, ev in enumerate(v):
                pos = 0
                for e in ev:
                    if e['kind'] == 'n':
                        ms = sorted(midi(q) for q in e['p'])
                        if ms[-1] - ms[0] > 16 and len(p.staves) > 1: av.append(f"{p.id} c{bi+1} {st}: abertura {ms[-1]-ms[0]} st")
                        if ms[0] < 21 or ms[-1] > 108: av.append(f"{p.id} c{bi+1}: fora do teclado")
                        if p.harm:
                            bt = float(pos) * p.den + 1; cur = None
                            for k in range(bi, -1, -1):
                                c = [x for x in p.harm[k] if k < bi or x[0] <= bt + .01]
                                if c: cur = c[-1][1]; break
                            r = cifra_pcs(cur) if cur else None
                            if r and (len(ms) >= 3 or (st == 'b' and e['len'] >= .5)):
                                bad = [nome(q) for q in e['p'] if midi(q) % 12 not in r[0]]
                                if bad: av.append(f"{p.id} c{bi+1} t{bt:g} {st}: {bad} fora de {cur}")
                            elif r and st == 't' and len(ms) == 1 and e['len'] and float(pos * p.den) % 1 == 0 and midi(e['p'][0]) % 12 not in r[0]:
                                INFO.append(f"{p.id} c{bi+1} t{bt:g}: {nome(e['p'][0])} sobre {cur}")
                    pos += e['len']
    return av
