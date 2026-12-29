#!/usr/bin/env python3
"""Gera capitulos/43-apD.typ: 104 leituras à primeira vista, uma por semana, na ordem do livro.
As doze originais (l1 a l12, em ferramentas/leituras12.txt) fecham os doze primeiros blocos, na ordem de ORDEM; as outras saem de regras: harmonia fixa,
nota do acorde nos tempos fortes, graus conjuntos entre elas, saltos compensados. O sorteio tem semente fixa."""
import os, re, random, sys
from fractions import Fraction as F
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
from partitura import midi, PC, ACC
from teoria import *
from series import _cif, andar, _tempos, _perto
from partitura import Partitura
from colisoes import colisoes, notas
ROM = {'I':('1',''),'I6':('1','6'),'Imaj7':('1','maj7'),'ii':('2','m'),'ii7':('2','m7'),'iii7':('3','m7'),'IV':('4',''),'IVmaj7':('4','maj7'),'V':('5',''),'V7':('5','7'),'vi':('6','m'),'vi7':('6','m7'),
 'VI7':('6','7(b9)'),'II7':('2','7'),'I7':('1','7'),'iv6':('4','m6'),'bII7':('b2','7'),'i':('1','m'),'i6':('1','m6'),'i7':('1','m7'),'iv':('4','m'),'iv7':('4','m7'),'iiø':('2','m7b5'),'V7b9':('5','7(b9)'),'bVI':('b6','maj7'),'bIII':('b3','maj7'),'bVII7':('b7','7')}
def cifras(rom, tom): return [[grauR(tom, ROM[x][0]) + ROM[x][1] for x in b.split()] for b in rom.split('|')]
def escala(tom, menor, c):
    """classes de nota disponíveis: escala do tom corrigida pelas notas do acorde"""
    base = ESC['eólio' if menor else 'jônio'].split(); r, g = _cif(c); ac_ = [simples(grau(r, d), True) for d in ['1'] + g]; m = {l: a for l, a in (grau(tom, d) for d in base)}
    for l, a in ac_: m[l] = a
    if menor and re.search(r'7(\(b9\))?$', c) and r == grauR(tom, '5'): m[grau(tom, '7')[0]] = grau(tom, '7')[1]
    return m, {(PC[l] + a) % 12 for l, a in ac_}
def melodia(rng, cs, ritmos, num, tom, menor, lo, hi, evita=()):
    """evita: notas da esquerda [(início, fim, altura)], em semínimas, que a direita não pode atacar. cs: cifras por compasso; ritmos: por compasso, lista de tokens ('4','8','r4','4~'...)"""
    def dur(t): n = re.search(r'(\d+)(\.*)', t); return F(4, int(n.group(1))) * (2 - F(1, 2 ** len(n.group(2))))
    pos = []
    for b, (c, rt_) in enumerate(zip(cs, ritmos)):
        q = F(0)
        for t in rt_:
            ch = c[min(len(c) - 1, int(q / F(num, len(c))))]; pos.append([b, q, t, ch]); q += dur(t)
        assert q == num, (rt_, q)
    pool = {}
    for c in {x[3] for x in pos}:
        m, ac_ = escala(tom, menor, c); pool[c] = (sorted((midi((l, a, o)), (l, a, o)) for l, a in m.items() for o in (3, 4, 5) if lo <= midi((l, a, o)) <= hi), ac_)
    melhor = None; ton = {(PC[l] + a) % 12 for l, a in (grau(tom, d) for d in ('1', 'b3' if menor else '3', '5'))}
    sons = [i for i, x in enumerate(pos) if 'r' not in x[2] and not (i and '~' in pos[i-1][2])]
    graf = {c: {simples(grau(r, d), True) for d in ['1'] + g} for c in pool for r, g in [_cif(c)]}; presas = {}
    for i in sons:                                      # duração com as ligaduras
        b, q, t, _c = pos[i]; a = z = b * num + q; k = i
        while True:
            z += dur(pos[k][2])
            if '~' not in pos[k][2]: break
            k += 1
        presas[i] = {m for x, y, m in evita if x < z and a < y}
    for _ in range(260):
        at = rng.choice([m for m in range((lo + hi) // 2 - 5, (lo + hi) // 2 + 6)]); dr = rng.choice([1, -1]); ns = {}; cu = 0; ant = None; salto = 0
        for k, i in enumerate(sons):
            b, q, t, ch = pos[i]; P_, ac_ = pool[ch]; forte = q.denominator == 1 and (q % 2 == 0 or num == 3 and q == 0); fim = k == len(sons) - 1
            op = []
            for m, n in P_:
                dn = m - (ant if ant is not None else at); g = abs(dn)
                w = g * .55 if g <= 2 else 1.4 + (g - 2) * .55
                if g == 0: w = 3.2 if ant is not None else 0
                if forte and m % 12 not in ac_: w += 9
                if not forte and m % 12 not in ac_ and g > 2: w += 6
                if dn * dr < 0: w += .8
                if salto and (g > 2 or dn * salto > 0): w += 2.2
                if g > 9: w += 8
                if m in presas[i]: w += 30
                if evita and n[:2] not in graf[ch] and any(m == x and y[:2] in graf[ch] for x, y in P_): w += 5      # mesma tecla: a grafia do acorde
                if fim and (PC[n[0]] + n[1]) % 12 not in ton: w += 12
                op.append((w + rng.random() * 1.9, m, n))
            w, m, n = min(op); cu += w
            if ant is not None:
                salto = (m - ant) if abs(m - ant) > 4 else 0; dr = (m > ant) - (m < ant) or dr
                if m > hi - 3: dr = -1
                if m < lo + 3: dr = 1
            ant = m; ns[i] = n
        am = [midi(n) for n in ns.values()]; cu = cu / len(am) - min(12, max(am) - min(am)) * .09 + sum(a == c and b == d for a, b, c, d in zip(am, am[1:], am[2:], am[3:])) * .5
        if melhor is None or cu < melhor[0]: melhor = (cu, ns)
    ns = melhor[1]; out = []; ult = None; bars = [[] for _ in cs]
    for i, (b, q, t, ch) in enumerate(pos):
        d = re.search(r'\d+\.*', t).group(0)
        if 'r' in t: bars[b].append('r/' + d); continue
        if i in ns: ult = ns[i]
        bars[b].append(nome(ult) + '/' + d + ('~' if '~' in t else ''))
    return ' | '.join(' '.join(x) for x in bars)
def esquerda(tipo, cs, num):
    """acompanhamentos da mão esquerda por estilo"""
    out = []; ult = 55
    if tipo == 'walk':
        ns = [nome(p) + '/4' for p in andar([(c, num // len(b)) for b in cs for c in b])]; return ' | '.join(' '.join(ns[i:i+num]) for i in range(0, len(ns), num))
    for b in cs:
        cel = []
        for c in b:
            t = num / len(b); r, g = _cif(c); R = _perto(simples(rt(r), True), 46, 40, 53); a = nome(R); tr, se = g[0], g[2]
            D = {4: '1', 3: '2.', 2: '2', 1.5: '4.', 1: '4'}[t]; q5 = nome(_perto(simples(grau(r, g[1] if g[1] != '7' else '5'), True), midi(R) + 2, 40, 57)); 
            def ab(ds, mn): return ac(r, ds, mn).split('/')[0]
            if tipo == 'nota': cel.append(f'{a}/{D}')
            elif tipo == 'meias': cel.append(f'{a}/2 {q5}/2' if t == 4 else f'{a}/{D}')
            elif tipo == 'shell':
                S7, S3 = pilha(r, se, midi(R) + 5)[0], pilha(r, tr, midi(R) + 1)[0]; e = min((S7, S3), key=lambda p: abs(midi(p) - ult) + (6 if midi(p) - midi(R) < 5 and midi(R) < 45 else 0)); ult = midi(e); cel.append(f'{a}+{nome(e)}/{D}')
            elif tipo in ('rootless', 'charleston'):
                n9 = {'m7b5': '1', '7(b9)': 'b9', 'm6': '9', '7alt': '#9'}.get(re.sub(r'^[A-G][b#]?', '', c), '9'); se6 = '6' if se == '6' else se
                x = min((ab(f'{tr} {se6} {n9}', 50), ab(f'{se6} {tr if n9 != "9" or True else ""} {"13" if c.endswith("7") and "m" not in c else "5" if "b5" not in g else "b5"}', 50)), key=lambda z: abs(midi_(z) - ult)); ult = midi_(x)
                cel.append(f'{x}/{D}' if tipo == 'rootless' else f'{x}/4. {x}/8 r/2' if t == 4 else f'{x}/4 r/4')
            elif tipo == 'bossa': cel.append(f'{a}/4. {q5}/8 {q5}/4. {a}/8' if t == 4 else f'{a}/4. {q5}/8')
            elif tipo == 'valsa': x = ab(f'{tr} {se}', 50); cel.append(f'{a}/4 {x} {x}')
            elif tipo == 'choro': x = ab(f'{tr} {se}', 50); cel.append(f'{a}/8 {x} {q5} {x}' if t == 2 else f'{a}/8 {x}')
            elif tipo == 'decima': x = ab(f'{tr} {se}', 50); cel.append(f'{a}/4 {x}/2.' if t == 4 else f'{a}/4 {x}/4')
        out.append(' '.join(cel))
    return ' | '.join(out)
def midi_(x): return max(midi((a, ACC[b or ''], int(o))) for a, b, o in PIT.findall(x))
M = lambda s: [x.split() for x in s.split('|')]
MA = ['I | IV | V | I', 'I | vi | IV V | I', 'I | V | IV | I', 'I | ii | V | I', 'vi | IV | V | I']
SH = ['ii7 | V7 | Imaj7 | I6', 'Imaj7 VI7 | ii7 V7 | Imaj7 VI7 | ii7 V7 | I6 | I6', 'iii7 | VI7 | ii7 V7 | I6', 'I7 | IVmaj7 | ii7 V7 | I6', 'II7 | ii7 V7 | Imaj7 vi7 | I6']
ME = ['iiø | V7b9 | i6 | i6', 'i7 | iv7 | iiø V7b9 | i6', 'i6 | iiø V7b9 | i7 iv7 | i6', 'iv7 | bVII7 | bIII bVI | V7b9 | i6 | i6']
CHS = ['ii7 bII7 | Imaj7 | iv6 bVII7 | I6', 'Imaj7 VI7 | ii7 bII7 | iii7 VI7 | ii7 V7 | I6 | I6', 'IVmaj7 iv6 | iii7 VI7 | ii7 bII7 | I6']
# (título, meses, texto, tons, menor?, tempo, compasso, esquerda, harmonias, [ritmos], ritmo final, extensão, com cifras?)
B = [
 ('Uma posição, notas longas', 'Meses 1 e 2', 'Mínimas e semínimas dentro de uma oitava. Nomeie a primeira nota de cada mão antes de começar.', 'C C G C F G F'.split(), 0, '', 4, 'nota', MA, M('2 2 | 4 4 2 | 2 4 4 | 4 4 4 4'), M('1'), (60, 72), 0),
 ('Uma oitava, esquerda em mínimas', 'Meses 3 e 4', 'Um sustenido ou um bemol na armadura, às vezes dois. Diga a armadura em voz alta.', 'G F D C Bb G D'.split(), 0, '', 4, 'meias', MA, M('4 4 4 4 | 2 4 4 | 4. 8 2 | 4 4 2'), M('1 | 2. r4'), (60, 76), 0),
 ('Colcheias em três tempos', 'Meses 5 e 6', 'As colcheias andam por grau. Leia grupos, não notas soltas.', 'C F Dm G Am Bb Em'.split(), 0, '', 3, 'nota', MA, M('8 8 4 4 | 4 8 8 4 | 2 4 | 4. 8 4 | 4 4 8 8'), M('2.'), (60, 77), 0),
 ('Contratempos com swing', 'Meses 7 e 8', 'Bata o pé e conte os "e". O ritmo vem antes da nota certa.', 'C F Bb G Eb F C'.split(), 0, 'Swing, 88', 4, 'shell', SH, M('4 r8 8 r8 8 4 | r8 8 4 r2 | 4. 8~ 8 8 4 | 8 8 r8 8 4 r4 | r8 8 8 8 4 4'), M('2 r2 | 4. 8 r2'), (60, 79), 1),
 ('ii–V–I com shells', 'Meses 9 e 10', 'Olhe primeiro as cifras: ache o ii–V–I antes de tocar.', 'Bb Eb F C Ab G D'.split(), 0, 'Swing, 96', 4, 'shell', SH, M('8 8 8 8 8 8 4 | r8 8 8 8 4 4 | 4 8 8 8 8 4 | 8 8 4 r8 8 4 | 4. 8~ 4 4'), M('2. r4 | 4 r4 r2'), (60, 80), 1),
 ('Tons menores', 'Meses 11 e 12', 'O acidente que aparece no V é a sensível: espere por ela.', 'Cm Gm Dm Am Fm Em Bm'.split(), 1, 'Swing, 96', 4, 'shell', ME, M('8 8 8 8 4 4 | r8 8 8 8 8 8 4 | 4. 8~ 4 4 | 4 8 8 4 r4 | 8 8 4 8 8 4'), M('2. r4 | 1'), (60, 80), 1),
 ('Rootless na esquerda', 'Meses 13 e 14', 'Três notas de cada vez. Leia a de baixo e o desenho; as vozes quase não se movem.', 'C F Bb Eb G Ab D'.split(), 0, 'Swing, 104', 4, 'rootless', SH, M('8 8 8 8 8 8 8 8 | r8 8 8 8 8 8 4 | 4 r8 8 4 8 8 | 8 8 8 8 4 r4 | r4 8 8 8 8 4'), M('4. 8~ 2 | 2 r2'), (64, 82), 1),
 ('Bossa e antecipações', 'Meses 15 e 16', 'Colcheias iguais. As ligaduras atravessam o tempo: mantenha a esquerda firme.', 'F Dm C Bb Am G Eb'.split(), 0, 'Bossa, 112, colcheias iguais', 4, 'bossa', SH, M('4. 8~ 4 4 | 4 8 8~ 4 4 | 8 4 8~ 4 4 | 4. 8~ 2 | r8 4 8~ 4 4'), M('2. r4 | 1'), (62, 81), 1),
 ('Valsas', 'Meses 17 e 18', 'Um impulso por compasso. O acorde da esquerda é sempre mais leve que o baixo.', 'F G Bb Em Eb Dm A'.split(), 0, 'Jazz waltz, 126', 3, 'valsa', SH, M('4. 8 4 | 8 8 8 8 4 | 2 4 | r8 8 8 8 4 | 4 8 8 4 | 4. 8~ 4'), M('2. | 2 r4'), (62, 81), 1),
 ('Armaduras cheias', 'Meses 19 e 20', 'Três a cinco acidentes. Pense no grau, não na tecla.', 'Ab Db A E Eb Bbm F#m'.split(), 0, 'Swing, 100', 4, 'charleston', SH, M('8 8 8 8 4 4 | r8 8 8 8 8 8 4 | 4 8 8 8 8 4 | 4. 8~ 4 4 | 8 8 4 r8 8 4'), M('2. r4 | 4 r4 r2'), (62, 82), 1),
 ('Semicolcheias: choro', 'Meses 21 e 22', 'Dois tempos por compasso. A síncope (semicolcheia, colcheia, semicolcheia) é uma palavra só.', 'C G Am F Dm D Gm'.split(), 0, 'Choro, 60', 2, 'choro', SH, M('16 16 16 16 16 16 16 16 | 16 8 16 8 8 | r16 16 16 16 16 16 16 16 | 16 8 16 16 16 16 16 | 8 16 16 16 8 16'), M('4 r4 | 8 8 4'), (62, 83), 1),
 ('Substituições', 'Mês 22 e 23', 'O acorde estranho costuma resolver meio tom abaixo. Confie na cifra.', 'C F Bb Eb Ab G D'.split(), 0, 'Balada, 66', 4, 'decima', CHS, M('4. 8 4 4 | 2 8 8 4 | 8 8 8 8 2 | 4 8 8 4 4 | r8 8 8 8 4 4'), M('1 | 2. r4'), (62, 81), 1),
 ('Baixo que caminha', 'Meses 23 e 24', 'A leitura mais difícil do livro: duas linhas independentes. Metade do andamento já é uma vitória.', 'F Bb C Eb Gm G Ab Cm'.split(), 0, 'Swing, 88', 4, 'walk', SH, M('4 r8 8 4 r4 | r8 8 8 8 4 4 | 4. 8~ 4 r4 | 8 8 8 8 4 r4 | r4 8 8 8 8 4'), M('4 r4 r2 | 2 r2'), (65, 82), 1)]
ORDEM = [1, 2, 3, 6, 7, 5, 10, 8, 9, 4, 11, 12]      # cada original no bloco cujo assunto ela treina
def main():
    velhas = re.findall(r'@@p l\d+ .*?\n@@', open(f'{AQUI}/leituras12.txt', encoding='utf8').read(), re.S); assert len(velhas) == 12
    velhas = [velhas[i - 1] for i in ORDEM]
    o = ['#apendice("D", "Leituras à primeira vista", [Cento e quatro trechos, um por semana durante dois anos. Uma única vez, sem parar.])', '',
     'A regra da leitura: escolha um andamento em que consiga *não parar nunca*. Errou? Siga. O objetivo é manter os olhos meio compasso à frente das mãos.', '',
     '+ *Antes (20 segundos).* Tom, compasso, a nota mais aguda e a mais grave, o ritmo mais difícil.', '+ *Durante.* Uma vez, com metrônomo, do começo ao fim. É a leitura da semana.', '+ *Nos outros dias (3 min).* Releia as das semanas anteriores, uma vez cada. Volte à mesma só depois de um mês.', '+ *Depois.* Só então ouça o áudio e compare.', '',
     '*Quando começar.* Na terceira semana de estudo, com o capítulo 2, que ensina a pauta. As semanas daqui contam a partir dela. Nas quatro primeiras leituras, toque uma mão de cada vez e só junte as duas se sobrar atenção.', '',
     'Os blocos acompanham os capítulos. O último trecho de cada um dos doze primeiros blocos foi escrito à mão. Os outros noventa e dois foram *compostos por regra*, com um programa: notas do acorde nos tempos fortes e graus conjuntos entre elas. São material de leitura, não de repertório.', '']
    sem = 0; n = 12
    for bi, (tit, mes, txt, tons, _, tempo, num, esq, HS, RS, RF, (lo, hi), cif) in enumerate(B):
        o += [f'== {tit}', '', f'_{mes}._ {txt}', '']
        for ti, tom in enumerate(tons):
            sem += 1; n += 1; rng = random.Random(1000 + n); menor = tom.endswith('m'); T = tom.rstrip('m')
            hs = ME if menor and cif else ['i | iv | V | i', 'i | bVI | V | i'] if menor else HS
            if menor and not cif: ROM['bVI'] = ('b6', '')
            cs = cifras(hs[ti % len(hs)], T); cs = [[c] for b in cs for c in b] if num == 3 else cs; ROM['bVI'] = ('b6', 'maj7'); nb = len(cs); a = rng.randrange(len(RS)); rs = [RS[(a + (0 if k % 2 == 0 else 1 + k // 2)) % len(RS)] for k in range(nb - 1)] + [rng.choice(RF)]
            
            est = rng.getstate(); t = melodia(rng, cs, rs, num, T, menor, lo, hi); b = esquerda(esq, cs, num)
            if esq == 'walk': b = b[:b.rindex('|') + 1] + ' ' + b[b.rindex('|') + 1:].split()[0].split('/')[0] + '/1'
            P_ = lambda t: Partitura('x', t=t, b=b, meter=f'{num}/4')
            if colisoes(P_(t)):                          # mãos na mesma tecla: refaz a melodia, com o mesmo sorteio, desviando da esquerda
                rng.setstate(est); t = melodia(rng, cs, rs, num, T, menor, lo, hi, [(x * 4, y * 4, m) for x, y, m in notas(P_(t))[1]]); assert not colisoes(P_(t)), n
            cs = [[re.sub('^Cb7', 'B7', re.sub('^Fb7', 'E7', c)) for c in x] for x in cs]      # cifra simples
            # a última célula de choro/valsa/bossa pousa
            mt = {3: ' meter=3/4', 2: ' meter=2/4'}.get(num, ''); o.append(f'@@p l{n} bpl={nb if nb < 6 else 3 if nb == 6 else 4} key={tom}{mt}' + (f' tempo="{tempo}"' if tempo else '') + (' h="' + ' | '.join(' '.join(c) for c in cs) + '"' if cif else ''))
            o += [f'c: Semana {sem}.', 't: ' + t, 'b: ' + b, '@@']
        if bi < 12:
            sem += 1; o.append(re.sub(r'c: Leitura \d+\. ', f'c: Semana {sem}. ', velhas[bi]))
        o.append('')
    assert sem == 104, sem; open(f'{RAIZ}/capitulos/43-apD.typ', 'w', encoding='utf8').write('\n'.join(o))
if __name__ == '__main__': main()
