#!/usr/bin/env python3
"""Mãos na mesma tecla: colisoes.py. 'junto' = as duas atacam a mesma tecla; 'presa' = uma ataca a tecla que a outra segura."""
from fractions import Fraction as F
from partitura import midi
def notas(p):
    """por pauta, [início, fim, altura] de cada nota, com as ligaduras somadas"""
    N = []
    for vs in p.parsed:
        l = []
        for v in vs:
            lig = {}
            for bi, ev in enumerate(v):
                pos = bi * p.full
                for e in ev:
                    novo = {}
                    if e['kind'] == 'n' and not e['grace']:
                        for q in e['p']:
                            m = midi(q)
                            if m in lig: n = lig[m]; n[1] = pos + e['len']
                            else: n = [pos, pos + e['len'], m]; l.append(n)
                            if e['tie']: novo[m] = n
                    if not e['grace']: lig = novo
                    pos += e['len']
        N.append(l)
    return N
def colisoes(p):
    if len(p.parsed) < 2: return []
    N = notas(p); r = []
    for a in N[0]:
        for b in N[1]:
            if a[2] == b[2] and a[0] < b[1] and b[0] < a[1]:
                x = max(a[0], b[0]); c = int(x / p.full); r.append(('junto' if a[0] == b[0] else 'presa', c + 1, float((x - c * p.full) * p.den) + 1, a[2], 'D' if a[0] > b[0] else 'E'))
    return sorted(set(r), key=lambda x: x[1:3])
NN = 'C C# D Eb E F F# G Ab A Bb B'.split()
if __name__ == '__main__':
    import montar
    saidas, jobs, refs, _ = montar.carregar(); tj = tp = 0
    for nomef, out in saidas:
        for o in out:
            if isinstance(o, str): continue
            for nm, p in ([('', o[1])] if o[0] == 'P' else o[1]):
                c = colisoes(p)
                if not c: continue
                j = sum(x[0] == 'junto' for x in c); tj += j; tp += len(c) - j
                print(o[2], nm, p.id, f'{j} juntas, {len(c) - j} presas:', ' '.join(f"{x[0][0]}{x[4] if x[0]=='presa' else ''}:c{x[1]}t{x[2]:g}={NN[x[3]%12]}{x[3]//12-1}" for x in c))
    print('TOTAL', tj, 'juntas', tp, 'presas'); raise SystemExit(bool(tj + tp))
