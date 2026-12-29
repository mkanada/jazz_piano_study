#!/usr/bin/env python3
"""Livro -> página web com áudio.  Rode antes: montar.py e audio.py.  Usa web/modelo.html; saída em build/site/"""
import sys, os, re, json, glob, subprocess, html, shutil
from concurrent.futures import ThreadPoolExecutor
import montar, texto
from montar import RAIZ, tstr
B = f'{RAIZ}/build'; W = f'{B}/web'; S = f'{B}/site'
PACOTE = 1_500_000
def tipografia():
    s = open(f'{RAIZ}/ferramentas/livro.typ', encoding='utf8').read()
    tec = s[s.index('// teclado('):s.index('#let tecs(')].replace('#let teclado(', '#let _teclado(').replace('width: 100%, align(center)[', '[')
    cores = '\n'.join(l for l in s.split('\n') if re.match(r'#let (azul|cobre|claro|titulo-f|sans) =', l))
    return cores + '\n' + tec + '''
#let E(t, ..a, c) = html.elem(t, attrs: a.named(), c)
#let _al = align
#let desenho(c) = E("figure", class: "des", html.frame(c))
#let parte(n, nome, texto) = E("div", class: "parte", E("p", texto))
#let cap(nome, abertura, objetivos: ()) = { E("p", class: "abre", abertura); if objetivos.len() > 0 { E("div", class: "obj", { E("h3")[Ao fim deste capítulo você vai conseguir]; list(..objetivos) }) } }
#let apendice(l, nome, abertura) = E("p", class: "abre", abertura)
#let titulo(c) = E("h2", class: "tit", c)
#let caixa(cl, r, c) = E("aside", class: cl, { E("h3", r); c })
#let dica(c) = caixa("dica", "Dica", c)
#let erro(c) = caixa("erro", "Erro comum", c)
#let ouca(c) = caixa("dica", "Para ouvir", c)
#let pratica(c) = caixa("erro", "Prática", c)
#let pronto(c) = caixa("dica", "Pronto para seguir?", c)
#let fontes(c) = E("div", class: "fontes", { E("h3")[Para se aprofundar]; c })
#let ex(num, leg, ids) = E("section", class: "ex", { E("p", class: "leg", { E("b", num); if leg != none [ #leg] }); for i in ids { html.elem("div", attrs: ("data-sc": i)) } })
#let ref(i, t) = html.elem("a", attrs: (href: "#", "data-ref": i), t)
#let teclado(s, legenda: none, ..a) = E("figure", class: "tec", { html.frame(_teclado(s, ..a)); if legenda != none { E("figcaption", legenda) } })
#let tecs(..xs) = E("div", class: "tecs", { for x in xs.pos() { x } })
#let columns(n, ..a, c) = E("div", class: "cols", c)
#let align(p, c) = context if target() == "html" { E("div", class: "meio", c) } else { _al(p, c) }
#let block(..a, c) = if "below" in a.named() { E("p", c) } else { desenho({ set text(font: sans); std.box(inset: 1mm, c) }) }
#let linhas-escrita(n) = none
'''
def svg(p, glifos):
    r = []
    for f in p.render(f'{B}/svg'):
        x = open(f, encoding='utf8').read(); sid = re.search(r'overflow="visible" id="(\w+)"', x).group(1)
        for g, corpo in re.findall(rf'<g id="(E\w+)-{sid}">(.*?)</g>', x, re.S):
            assert glifos.setdefault(g, corpo) == corpo, g
        x = re.sub(r'<\?xml.*?\?>|<desc>.*?</desc>|<defs>.*?</defs>|<style.*?</style>', '', x, flags=re.S)
        x = re.sub(r'<g id="\w+" class="[^"]*placeholder[^"]*"><ellipse[^>]*/></g>', '', x)
        x = re.sub(rf'xlink:href="#(E\w+)-{sid}"', r'href="#\1"', x)
        x = x.replace(f' id="{sid}"', '').replace(' version="1.1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"', '').replace(' color="black"', '')
        x = re.sub(r' id="n(\d+)"', r' data-n="\1"', x); x = re.sub(r' id="\w+"', '', x)
        x = re.sub(r'font-family="FreeSans"', 'font-family="FreeSans,Arial,sans-serif"', x)
        assert '#' + sid not in x and '-' + sid not in x
        assert 'placeholder' not in x
        r.append(x.strip())
    return ''.join(r)
def tabela(m):
    linhas = re.findall(r'<tr>.*?</tr>', m.group(0), re.S); n = linhas[0].count('<td')
    cab = linhas[0].replace('<td', '<th').replace('</td>', '</th>'); cl = 'stack' if n in (4, 5) else 'larga' if n > 5 else 'peq'
    return f'<div class="scroll"><table class="{cl}"><thead>{cab}</thead><tbody>{"".join(linhas[1:])}</tbody></table></div>'
def tempo(s): return f'{int(s + .5) // 60}:{int(s + .5) % 60:02d}'
def nat(t): return re.sub(r'[*_]', '', re.sub(r'\{\{(\w+)\}\}', lambda m: REFS.get(m.group(1), ''), t))      # texto puro: a página escapa ao mostrar
REFS = {}
def main():
    saidas, _, refs, total = montar.carregar(); REFS.update(refs)
    A = {a['id']: a for a in json.load(open(f'{B}/audio.json'))}; assert len(A) == total
    os.makedirs(W, exist_ok=True); shutil.rmtree(S, ignore_errors=True); os.makedirs(f'{S}/c'); os.makedirs(f'{S}/audio'); os.makedirs(f'{S}/abc'); os.makedirs(f'{S}/musicxml'); TX = {x[0].id: x[5:7] for x in texto.tudo()}
    open(f'{W}/livro.typ', 'w').write(tipografia())
    def r(m): return f'#ref("{m.group(1)}")[{refs[m.group(1)].replace(" ", "~")}]'
    caps = []; parte = None; n = 0; trab = []
    for nomef, out in saidas:
        src = '\n'.join(o for o in out if isinstance(o, str)); t = ['#import "livro.typ": *', '#set text(lang: "pt")']; ps = []
        m = re.search(r'#parte\((\d), "([^"]+)"', src)
        if m: parte = [int(m.group(1)), m.group(2)]
        m = re.search(r'#cap\("([^"]+)"', src); a = re.search(r'#apendice\("(\w)", "([^"]+)"', src)
        if m: n += 1; cod, nome = str(n), m.group(1)
        elif a: cod, nome = a.groups(); parte = [6, 'Apêndices']
        else: cod, nome = 'inicio', 'Antes de começar'
        for o in out:
            if isinstance(o, str): t.append(re.sub(r'\{\{(\w+)\}\}', r, o)); continue
            its = [o[1]] if o[0] == 'P' else [p for _, p in o[1]]; ps += its
            leg = re.sub(r'\{\{(\w+)\}\}', r, o[3]) if o[3] else None
            t.append(f'#ex("{o[2]}", {"[" + leg + "]" if leg else "none"}, (' + ''.join(tstr(p.id) + ',' for p in its) + '))')
        x = '\n'.join(t)
        if cod == 'inicio':
            x = '\n'.join(t[:2]) + '\n' + x[x.index('#[\n  #metadata(none) <abertura>\n  #place(hide(heading(level: 1)[Antes de começar'):]
            x = re.sub(r'#\[\n  #metadata\(none\) <abertura>\n  #place\(hide\(heading\(level: 1\)\[(.*?)\]\)\)\n.*?\n\]', lambda m: '' if m.group(1) == nome else f'#titulo[{m.group(1)}]', x, flags=re.S)
        open(f'{W}/{nomef}', 'w', encoding='utf8').write(x)
        c = dict(cod=cod, nome=nome, parte=parte, ps=ps, f=nomef, leg={}); caps.append(c)
        for o in out:
            if not isinstance(o, str):
                for p in ([o[1]] if o[0] == 'P' else [p for _, p in o[1]]): c['leg'][p.id] = nat(o[3] or '')
    def comp(c):
        o = f"{W}/{c['f'][:-4]}.html"; q = subprocess.run(['typst', 'compile', '--root', B, '--features', 'html', '-f', 'html', f"{W}/{c['f']}", o], capture_output=True, text=True)
        c['av'] = sorted(set(re.findall(r'(?:warning|error): (.*)', q.stderr)) - {'html export is under active development and incomplete'})
        assert q.returncode == 0, c['f'] + q.stderr[-1500:]
        return open(o, encoding='utf8').read()
    with ThreadPoolExecutor(4) as ex: H = list(ex.map(comp, caps))
    lista = []; pac = bytearray(); npac = 0; vistos = 0
    def fecha():
        nonlocal pac, npac
        if pac: open(f'{S}/audio/p{npac:02d}.mp3', 'wb').write(pac); npac += 1; pac = bytearray()
    for c, h in zip(caps, H):
        if c['av']: print(c['f'], c['av'])
        h = h[h.index('<body>') + 6:h.rindex('</body>')]; gl = {}; tm = {}; por = {p.id: p for p in c['ps']}; mapa = {}
        for p in c['ps']:
            a = A[p.id]; d = open(f"{RAIZ}/{a['mp3']}", 'rb').read()
            if pac and len(pac) + len(d) > PACOTE: fecha()
            mapa[p.id] = len(lista)
            lista.append(dict(id=p.id, cap=c['cod'], ref=a['ref'], nome=a['nome'], leg=c['leg'][p.id], tom=p.key, compasso=None if p.livre or p.notime else p.meter, dur=a['dur'], bpm=a['bpm'], sw=int(a['swing']), pac=npac, ini=len(pac), tam=len(d))); pac += d
            tm[p.id] = [[x, y, ','.join(i[1:] for i in ids)] for x, y, ids in a['t']]
        def sc(m):
            i = m.group(1); a = A[i]; p = por[i]; ri = f"{a['ref']}{', ' + a['nome'] if a['nome'] else ''}"
            nm = f'<b>{html.escape(a["nome"])}</b>' if a['nome'] and not a['nome'].startswith('parte') else ''
            est = 1 if p.w >= 1 else round(p.w, 2)
            oc = p.oculta; return (f'<div class="sc{" oculta" if oc else ""}" id="x-{i}" data-i="{mapa[i]}"><div class="lin">{nm}<button class="ouvir" type="button" aria-label="Ouvir {html.escape(ri)}">Ouvir</button>'
                    f'<small>{tempo(a["dur"])}</small>' + ('<button class="mostra" type="button" aria-expanded="false">Mostrar a partitura</button>' if oc else '') + '<span class="fmt"><button type="button" data-f="abc" aria-expanded="false">ABC</button><button type="button" data-f="xml" aria-expanded="false">MusicXML</button></span>' + f'</div><div class="scroll"><div class="pauta" style="--w:{est}">{svg(p, gl)}</div></div></div>')
        h, k = re.subn(r'<div data-sc="(\w+)"></div>', sc, h); assert k == len(c['ps']), (c['f'], k, len(c['ps'])); vistos += k
        h = re.sub(r'<table.*?</table>', tabela, h, flags=re.S)
        h = re.sub(r'<a href="#" data-ref="(\w+)">', r'<a href="#x-\1" data-ref="\1">', h)
        sp = '<svg class="gl" width="0" height="0" aria-hidden="true"><defs>' + ''.join(f'<g id="{g}">{x}</g>' for g, x in sorted(gl.items())) + '</defs></svg>' if gl else ''
        if c['ps']:                 # texto para ler sem ver a partitura: um arquivo ABC por capítulo; MusicXML por id
            open(f"{S}/abc/{c['cod']}.txt", 'w', encoding='utf8').write(texto.CAB.replace('{titulo}', ('capítulo ' if c['cod'].isdigit() else 'apêndice ') + c['cod'] + ': ' + c['nome']) + '\n' + '\n'.join(TX[p.id][0] for p in c['ps']))
            json.dump({p.id: TX[p.id][1] for p in c['ps']}, open(f"{S}/musicxml/{c['cod']}.json", 'w', encoding='utf8'), ensure_ascii=False, indent=0)
        c['n'] = len(c['ps']); c['seg'] = sum(A[p.id]['dur'] for p in c['ps'])
        json.dump(dict(html=sp + h, t=tm), open(f"{S}/c/{c['cod']}.json", 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    fecha(); assert vistos == total == len(lista)
    open(f'{S}/lista.json', 'w', encoding='utf8').write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in lista) + '\n]')
    ind = ''; ant = None
    for c in caps:
        if c['parte'] and c['parte'] != ant:
            if ant: ind += '</ol></section>'
            ant = c['parte']; ind += f'<section><h2>{ant[1]}</h2><ol>'
        if not c['parte']: continue
        q = f'{c["n"]} partituras' if c['n'] > 1 else '1 partitura' if c['n'] else 'só texto'
        ind += f'<li><a href="#cap-{c["cod"]}"><b>{c["cod"]}</b><span>{html.escape(c["nome"])}<small data-cap="{c["cod"]}">{q}</small></span></a></li>'
    ind += '</ol></section>'
    m = open(f'{RAIZ}/web/modelo.html', encoding='utf8').read()
    info = [dict(cod=c['cod'], nome=c['nome'], n=c['n'], parte=c['parte'][1] if c['parte'] else '') for c in caps]
    horas = sum(a['dur'] for a in A.values()) / 3600
    m = m.replace('{{INDICE}}', ind).replace('{{CAPS}}', json.dumps(info, ensure_ascii=False)).replace('{{N}}', str(total)).replace('{{HORAS}}', f'{horas:.0f}')
    assert '{{' not in m; open(f'{S}/index.html', 'w', encoding='utf8').write(m)
    fs = [f for f in glob.glob(f'{S}/**', recursive=True) if os.path.isfile(f)]
    print(len(fs), 'arquivos', round(sum(map(os.path.getsize, fs)) / 1e6, 1), 'MB; maior json', max(os.path.getsize(f) for f in glob.glob(f'{S}/c/*')) // 1000, 'KB; pacotes', npac)
if __name__ == '__main__': main()
