#!/usr/bin/env python3
"""Monta o livro: capitulos/*.typ (Typst + blocos @@p / @@g) -> build/*.typ -> livro.pdf"""
import sys, os, re, glob, shlex, subprocess
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
from partitura import Partitura, Erro
import teoria, series, audio

def opts(s):
    o = {}
    for tok in shlex.split(s):
        k, v = tok.split('=', 1)
        if k == 'bpl': v = [int(x) for x in v.split(',')] if ',' in v else int(v)
        elif k == 'w': v = float(v)
        elif k == 'pick': v = float(v)
        elif k == 'rpt': v = [tuple(map(int, x.split('-'))) for x in v.split(',')]
        elif k == 'ends': v = {int(a.split(':')[0]): tuple(map(int, a.split(':')[1].split('-'))) for a in v.split(',')}
        elif k in ('marks', 'dirs'): v = {int(a.split(':', 1)[0]): a.split(':', 1)[1] for a in v.split(';')}
        elif k == 'voltas': v = int(v)
        elif k in ('fim', 'notime', 'livre', 'ped', 'oculta'): v = v == '1'
        o[k] = v
    return o
def tstr(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def carregar():
    """lê capitulos/*.typ e devolve (saidas, jobs, refs, total); usado também por audio.py e web.py"""
    erros = []; jobs = []; avisos = []; total = 0; saidas = []
    os.makedirs(f'{RAIZ}/build/svg', exist_ok=True)
    ncap = 0; refs = {}
    for f in sorted(glob.glob(f'{RAIZ}/capitulos/*.typ')):
        nomef = os.path.basename(f)
        src = open(f, encoding='utf8').read(); out = []; lin = src.split('\n'); i = 0; ex = 0
        pref = ''
        while i < len(lin):
            ln = lin[i]
            if ln.startswith('#cap('): ncap += 1; pref = str(ncap); ex = 0
            m = re.match(r'#apendice\("(\w)"', ln)
            if m: pref = m.group(1); ex = 0
            if ln.startswith('@@p '):
                hd = ln[4:].strip().split(' ', 1); pid = hd[0]; kw = {}; leg = None
                i += 1
                try:
                    kw = opts(hd[1]) if len(hd) > 1 else {}
                    while lin[i].strip() != '@@':
                        k, v = lin[i].split(':', 1); k = k.strip(); v = v.strip()
                        if k == 'c': leg = v
                        elif k in kw: kw[k] = kw[k] + (' ' if kw[k].rstrip().endswith('|') or k in ('l','lb') else ' | ') + v
                        else: kw[k] = v
                        i += 1
                    p = Partitura(pid, **kw); avisos += teoria.verificar(p); total += 1
                    ex += 1; refs[pid] = f'Ex. {pref}.{ex}'; jobs.append((p, len(out))); n = len(p.linhas())
                    out.append(('P', p, f'Ex. {pref}.{ex}', leg, kw.get('w', 1.0), n <= 4))
                except Exception as e:
                    erros.append(f'{nomef}:{i+1}: {type(e).__name__} {e}')
                    while lin[i].strip() != '@@': i += 1
            elif ln.startswith('@@g '):
                a = shlex.split(ln[4:]); ex += 1; refs[a[1] if a[0] in ('linha','escala12','linhas','faixa') else '_'.join(a)] = f'Ex. {pref}.{ex}'
                try:
                    leg, itens = getattr(series, a[0])(*a[1:])
                    for _, p in itens: avisos += teoria.verificar(p); jobs.append((p, 0)); total += 1
                    out.append(('S', itens, f'Ex. {pref}.{ex}', leg))
                except Exception as e: erros.append(f'{nomef}:{i+1}: {type(e).__name__} {e}')
            else: out.append(ln)
            i += 1
        saidas.append((nomef, out))
    if erros: print('\n'.join(erros)); 
    ids = [p.id for p, _ in jobs]; dup = {x for x in ids if ids.count(x) > 1}
    if dup: print('IDs repetidos', dup); erros.append('dup')
    if avisos: print('AVISOS:\n' + '\n'.join(avisos))
    open(f'{RAIZ}/build/lint.txt', 'w').write('\n'.join(teoria.INFO))
    if erros: sys.exit(1)
    for _, out in saidas:
        for o in out:
            if not isinstance(o, str):
                for p in ([o[1]] if o[0] == 'P' else [q for _, q in o[1]]): audio.avisa(p, re.match(r'Ex\. (\w*)\.', o[2]).group(1))
    return saidas, jobs, refs, total

def main():
    so = sys.argv[1:]; erros = []
    saidas, jobs, refs, total = carregar()
    def r(j):
        try: return j[0].render(f'{RAIZ}/build/svg')
        except Exception as e: erros.append(f'{j[0].id}: {e}'); return []
    with ThreadPoolExecutor(4) as ex_: list(ex_.map(r, jobs))
    if erros: print('\n'.join(erros)); sys.exit(1)
    fs = lambda p: ['svg/' + os.path.basename(x) for x in p.render(f'{RAIZ}/build/svg')]
    def ref(m):
        if m.group(1) not in refs: print('REF INEXISTENTE', m.group(1), nomef)
        return refs.get(m.group(1), '???').replace(' ', '~')
    princ = ['#import "livro.typ": *', '#show: livro']
    open(f'{RAIZ}/build/livro.typ', 'w').write(open(f'{AQUI}/livro.typ').read())
    for nomef, out in saidas:
        t = ['#import "livro.typ": *']
        for o in out:
            if isinstance(o, str): t.append(re.sub(r'\{\{(\w+)\}\}', ref, o))
            elif o[0] == 'P':
                arr = '(' + ''.join(tstr(x) + ',' for x in fs(o[1])) + ')'
                t.append(f'#partitura("{o[2]}", {"[" + re.sub(r'\{\{(\w+)\}\}', ref, o[3]) + "]" if o[3] else "none"}, {arr}, {o[4]}, {"true" if o[5] else "false"})')
            else:
                t.append(f'#serie("{o[2]}", [{o[3]}], (' + ''.join(f'({tstr(n)},(' + ''.join(tstr(z) + ',' for z in fs(p)) + ')),' for n, p in o[1]) + '))')
        open(f'{RAIZ}/build/{nomef}', 'w', encoding='utf8').write('\n'.join(t))
        if not so or any(nomef.startswith(x) for x in so): princ.append(f'#include "{nomef}"')
    open(f'{RAIZ}/build/principal.typ', 'w').write('\n'.join(princ))
    alvo = f'{RAIZ}/build/previa.pdf' if so else f'{RAIZ}/Piano_Jazz_do_Zero.pdf'
    r = subprocess.run(['typst', 'compile', f'{RAIZ}/build/principal.typ', alvo], capture_output=True, text=True)
    print(r.stderr[-3000:]); print(total, 'partituras')
    if r.returncode == 0: print(subprocess.run(f'pdfinfo "{alvo}" | grep -E "Pages|File size"', shell=True, capture_output=True, text=True).stdout)
if __name__ == '__main__': main()
