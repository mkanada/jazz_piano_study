#!/usr/bin/env python3
"""Desenha partituras num PNG para conferir a olho: ver.py saida.png id [id ...]"""
import sys, os, shutil, subprocess, montar
saidas, jobs, refs, _ = montar.carregar(); por = {p.id: p for p, _ in jobs}
B = f'{montar.RAIZ}/build'; t = '#set page(width: 21cm, height: auto, margin: 8mm)\n#set text(size: 9pt)\n'
ids = [i for a in sys.argv[2:] for i in (por if a == '*' else [q for q in por if q.startswith(a[:-1])] if a.endswith('*') else [a])]
for i in ids:
    t += f'*{i}* #refs\n'.replace('#refs', refs.get(i, '')) + ''.join(f'\n#image("svg/{os.path.basename(f)}", width: {por[i].w * 100}%)\n' for f in por[i].render(f'{B}/svg'))
open(f'{B}/ver.typ', 'w').write(t); r = subprocess.run(['typst', 'compile', '--ppi', '95', f'{B}/ver.typ', f'{B}/ver.png'], capture_output=True, text=True); print(r.stderr[-800:])
shutil.move(f'{B}/ver.png', sys.argv[1])
