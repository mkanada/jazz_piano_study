#let azul = rgb("#17406d")
#let cobre = rgb("#b8501f")
#let claro = rgb("#eef3f8")
#let titulo-f = "Big Shoulders Display"
#let sans = "Fira Sans"
#let cap-num = counter("cap")
#let parte-atual = state("parte", "")

#let livro(corpo) = {
  set document(title: "Piano Jazz do Zero")
  set page(width: 195mm, height: 260mm, margin: (inside: 22mm, outside: 18mm, top: 22mm, bottom: 20mm),
    header: context {
      let p = here().page()
      let abre = query(selector(<abertura>)).any(x => x.location().page() == p)
      if not abre {
        let hs = query(heading.where(level: 1).before(here()))
        if hs.len() > 0 {
          set text(font: sans, size: 8pt, fill: luma(90))
          let t = hs.last().body
          if calc.even(p) [Piano Jazz do Zero #h(1fr)] else [#h(1fr) #t]
        }
      }
    },
    footer: context {
      let p = counter(page).get().first()
      set text(font: sans, size: 8.5pt, fill: luma(70))
      if here().page() > 2 { if calc.even(here().page()) [#p #h(1fr)] else [#h(1fr) #p] }
    })
  set text(font: "Libertinus Serif", size: 11pt, lang: "pt", region: "br")
  set par(justify: true, leading: 0.68em, spacing: 1em)
  set list(indent: 0.4em, spacing: 0.75em)
  set enum(indent: 0.4em, spacing: 0.75em)
  set heading(numbering: none)
  show heading.where(level: 1): it => it.body
  show heading.where(level: 2): it => block(above: 1.7em, below: 0.9em, sticky: true, text(font: titulo-f, weight: 700, size: 17pt, fill: azul, it.body))
  show heading.where(level: 3): it => block(above: 1.4em, below: 0.7em, sticky: true, text(font: sans, weight: 600, size: 10.5pt, fill: cobre, it.body))
  show link: set text(fill: azul)
  set table(stroke: (x, y) => (bottom: if y == 0 { 0.9pt + azul } else { 0.35pt + luma(200) }), inset: (x: 5pt, y: 5pt), align: left + horizon)
  show table: set text(size: 9.6pt)
  show table: it => block(breakable: false, width: 100%, above: 1.1em, below: 1.1em, it)
  show table: set par(justify: false, leading: 0.5em)
  show table.cell.where(y: 0): set text(font: sans, weight: 600, size: 8.8pt, fill: azul)
  corpo
}

#let parte(n, nome, texto) = {
  pagebreak(to: "odd", weak: true)
  parte-atual.update(nome)
  page(fill: azul, header: none, footer: none)[
    #metadata(none) <abertura>
    #set text(fill: white)
    #v(1fr)
    #text(font: titulo-f, weight: 800, size: 120pt)[#n]
    #v(-3em)
    #place(hide(heading(level: 1, outlined: false, bookmarked: false)[Parte #n]))
    #metadata((n, nome)) <parte>
    #text(font: titulo-f, weight: 700, size: 38pt)[#nome]
    #v(1em)
    #block(width: 80%, text(size: 12.5pt, texto))
    #v(2fr)
  ]
}

#let cap(nome, abertura, objetivos: ()) = {
  pagebreak(weak: true)
  cap-num.step()
  [#metadata(none) <abertura>]
  context {
    let n = cap-num.get().first()
    grid(columns: (auto, 1fr), column-gutter: 14pt, align: (bottom, bottom),
      text(font: titulo-f, weight: 800, size: 76pt, fill: cobre, top-edge: "cap-height", bottom-edge: "baseline")[#n],
      text(font: titulo-f, weight: 700, size: 30pt, fill: azul, bottom-edge: "baseline", hyphenate: false, par(justify: false, leading: 0.25em, nome)))
  }
  place(hide(heading(level: 1, nome)))
  v(0.8em)
  line(length: 100%, stroke: 0.9pt + azul)
  v(0.4em)
  text(size: 12pt, style: "italic", abertura)
  if objetivos.len() > 0 {
    v(0.3em)
    text(font: sans, size: 9pt, weight: 600, fill: cobre)[Ao fim deste capítulo você vai conseguir]
    set text(size: 10.5pt)
    list(..objetivos)
  }
  v(0.6em)
}
#let apendice(letra, nome, abertura) = {
  pagebreak(weak: true)
  [#metadata(none) <abertura>]
  grid(columns: (auto, 1fr), column-gutter: 14pt, align: (bottom, bottom),
      text(font: titulo-f, weight: 800, size: 60pt, fill: cobre, top-edge: "cap-height", bottom-edge: "baseline")[#letra],
      text(font: titulo-f, weight: 700, size: 28pt, fill: azul, bottom-edge: "baseline", nome))
  place(hide(heading(level: 1, [Apêndice #letra: #nome])))
  v(0.6em); line(length: 100%, stroke: 0.9pt + azul); v(0.4em)
  text(size: 12pt, style: "italic", abertura)
  v(0.6em)
}

#let caixa(rotulo, cor, corpo, fundo: claro) = block(width: 100%, fill: fundo, inset: (x: 11pt, y: 10pt), radius: 3pt, above: 1.3em, below: 1.3em, breakable: false)[
  #text(font: sans, size: 9pt, weight: 700, fill: cor)[#rotulo]
  #v(-0.35em)
  #set text(size: 10.3pt)
  #corpo
]
#let dica(c) = caixa("Dica", azul, c)
#let erro(c) = caixa("Erro comum", cobre, c, fundo: rgb("#fbf1ea"))
#let ouca(c) = caixa("Para ouvir", azul, c)
#let pratica(c) = caixa("Prática", cobre, c, fundo: rgb("#fbf1ea"))
#let pronto(c) = caixa("Pronto para seguir?", azul, c)
#let fontes(c) = { block(above: 1.8em, below: 0.6em, sticky: true, text(font: sans, size: 9pt, weight: 700, fill: cobre)[Para se aprofundar]); set text(size: 9.6pt, hyphenate: false, lang: "en"); set par(justify: false); c }

#let partitura(num, legenda, arqs, w, junto) = {
  let cab = if legenda != none { block(below: 0.45em, sticky: true, text(font: sans, size: 9pt)[#text(weight: 700, fill: cobre)[#num]#h(0.6em)#legenda]) }
  block(width: 100%, above: 1.25em, below: 1.25em, breakable: not junto)[
    #cab
    #for (i, a) in arqs.enumerate() { block(above: if i == 0 { 0.3em } else { 0.75em }, below: 0em, breakable: false, sticky: i == 0 and arqs.len() > 1, image(a, width: w * 100%)) }
  ]
}
// sistema curto com nome do tom à esquerda, para séries em 12 tons
#let serie(num, legenda, itens) = {
  block(below: 0.5em, above: 1.3em, sticky: true, text(font: sans, size: 9pt)[#text(weight: 700, fill: cobre)[#num]#h(0.6em)#legenda])
  for (i, it) in itens.enumerate() {
    block(breakable: false, above: 0.55em, below: 0em, sticky: i == 0 and itens.len() > 1, grid(columns: (12.5mm, 1fr), align: (left + horizon, left), text(font: sans, size: 8.6pt, weight: 600, fill: azul, it.at(0)), stack(spacing: 4pt, ..it.at(1).map(a => image(a, width: 100%)))))
  }
  v(0.8em)
}

// teclado("C4:1 E4:3 G4:5") — desenha as teclas com rótulos
#let _pc = (C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11)
#let _ler(s) = {
  let ps = s.split(":")
  let m = ps.at(0).match(regex("^([A-G])(b|#)?(\d)$"))
  let (l, a, o) = m.captures
  (_pc.at(l) + (if a == "b" { -1 } else if a == "#" { 1 } else { 0 }) + 12 * int(o), if ps.len() > 1 { ps.at(1).replace("b", "♭").replace("#", "♯").replace("_", " ") } else { "" })
}
#let teclado(s, de: none, ate: none, lar: 7.2mm, alt: 25mm, legenda: none) = {
  let ns = s.split(" ").filter(x => x != "").map(_ler)
  let mn = calc.min(..ns.map(x => x.at(0))); let mx = calc.max(..ns.map(x => x.at(0)))
  let a = if de != none { _ler(de).at(0) } else { let k = calc.rem(mn, 12); mn - k + (if k >= 5 { 5 } else { 0 }) }
  let b = if ate != none { _ler(ate).at(0) } else { let k = calc.rem(mx, 12); mx - k + (if k <= 4 { 4 } else { 11 }) }
  let brancas = (0, 2, 4, 5, 7, 9, 11)
  let d = (:)
  for n in ns { d.insert(str(n.at(0)), n.at(1)) }
  let x = 0; let bs = (); let ps = ()
  for n in range(a, b + 1) {
    if calc.rem(n, 12) in brancas { bs.push((n, x)); x += 1 } else { ps.push((n, x)) }
  }
  block(breakable: false, above: 1.1em, below: 1.1em, width: 100%, align(center)[
    #box(width: lar * x, height: alt)[
      #for (n, i) in bs {
        let on = str(n) in d
        place(dx: lar * i, rect(width: lar, height: alt, stroke: 0.6pt + luma(60), fill: if on { rgb("#f3c9ad") } else { white })[])
        if on { place(dx: lar * i, dy: alt - 5.2mm, box(width: lar, align(center, text(font: sans, size: 8pt, weight: 600, d.at(str(n)))))) }
      }
      #for (n, i) in ps {
        let on = str(n) in d
        place(dx: lar * i - lar * 0.31, rect(width: lar * 0.62, height: alt * 0.62, stroke: 0.6pt + luma(20), fill: if on { cobre } else { luma(25) })[])
        if on { place(dx: lar * i - lar * 0.5, dy: alt * 0.62 - 5mm, box(width: lar, align(center, text(font: sans, size: 7.4pt, weight: 600, fill: white, d.at(str(n)))))) }
      }
    ]
    #if legenda != none { v(0.2em); text(font: sans, size: 8.6pt, fill: luma(60), legenda) }
  ])
}
#let tecs(..xs) = grid(columns: xs.pos().len(), column-gutter: 8pt, ..xs.pos())
#let linhas-escrita(n) = for i in range(n) { v(1.6em); line(length: 100%, stroke: 0.4pt + luma(170)) }
