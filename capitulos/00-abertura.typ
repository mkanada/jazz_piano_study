#page(fill: azul, margin: 0mm, header: none, footer: none)[
  #metadata(none) <abertura>
  #set text(fill: white)
  #place(top + left, dx: 18mm, dy: 24mm, block(width: 150mm)[
    #set par(leading: 0.16em, justify: false)
    #text(font: titulo-f, weight: 800, size: 118pt, top-edge: "cap-height")[Piano#linebreak()Jazz]
    #v(-1.6em)
    #text(font: titulo-f, weight: 600, size: 44pt, fill: rgb("#f0a878"))[do zero]
  ])
  #place(top + left, dx: 18mm, dy: 158mm, block(width: 120mm, text(font: sans, size: 12pt)[Um curso completo em 30 capítulos: do primeiro dó à improvisação, com partituras, exercícios nos 12 tons, repertório e plano de estudo]))
  #place(bottom + left, box(width: 195mm, height: 62mm, {
    let l = 195mm / 14
    for i in range(14) { place(dx: l * i, rect(width: l, height: 62mm, fill: white, stroke: 0.8pt + azul)) }
    for i in (0, 1, 3, 4, 5, 7, 8, 10, 11, 12) { place(dx: l * (i + 1) - l * 0.3, rect(width: l * 0.6, height: 38mm, fill: if i in (1, 4, 8, 11) { cobre } else { rgb("#0b1f36") })) }
  }))
]
#page(header: none, footer: none)[
  #metadata(none) <abertura>
  #v(1fr)
  #set text(size: 9.6pt)
  *Piano Jazz do Zero* \
  Edição de estudo pessoal, dezembro de 2026.

  Texto, exercícios, estudos e arranjos foram escritos para este livro. As melodias do repertório são tradicionais ou de compositores mortos há mais de 70 anos, prazo da lei brasileira (Lei 9.610/98, art. 41). Standards ainda protegidos são apenas citados e recomendados; suas melodias não aparecem aqui.

  Os exercícios nos 12 tons foram gerados por programa a partir de regras de teoria musical, e toda a partitura passou por verificação automática de duração dos compassos e de coerência entre cifras e acordes. Nenhum pianista tocou o livro inteiro antes de você: se algo soar errado, desconfie da página e confira com um professor ou com uma gravação.

  Partituras gravadas com Verovio (projeto _verovio_flutter_bridge_), fonte musical Leland. Diagramação em Typst.
]

#[
  #metadata(none) <abertura>
  #text(font: titulo-f, weight: 700, size: 30pt, fill: azul)[Sumário]
  #v(0.5em)
  #set text(size: 9.2pt)
  #set par(leading: 0.5em)
  #context {
    let itens = query(selector(<parte>).or(heading.where(level: 1, outlined: true)))
    let n = 0
    for x in itens {
      if x.func() == metadata {
        block(above: 0.95em, below: 0.5em, sticky: true, text(font: titulo-f, weight: 700, size: 14pt, fill: cobre)[Parte #x.value.at(0) · #x.value.at(1)])
      } else {
        let corpo = x.body
        let t = repr(corpo)
        let ehcap = not t.contains("Apêndice") and not t.contains("Antes de começar") and not t.contains("Os tópicos")
        if ehcap { n += 1 }
        if t.contains("Dicionário de acordes") { block(above: 0.95em, below: 0.5em, sticky: true, text(font: titulo-f, weight: 700, size: 14pt, fill: cobre)[Apêndices]) }
        block(above: 0.52em, below: 0.52em, link(x.location(), text(fill: black)[#box(width: 1.9em)[#if ehcap [#n]]#corpo #box(width: 1fr, repeat[ .]) #counter(page).at(x.location()).first()]))
      }
    }
  }
]
#pagebreak()
#[
  #metadata(none) <abertura>
  #place(hide(heading(level: 1)[Antes de começar]))
  #text(font: titulo-f, weight: 700, size: 30pt, fill: azul)[Antes de começar]
]

Você não precisa saber ler partitura, ter "ouvido" nem ter estudado piano clássico para começar este livro. Precisa de um instrumento com teclas, de meia hora por dia (o plano de 24 meses conta com 45 minutos; com 30, estique as datas) e de paciência para tocar devagar.

O jazz costuma ser apresentado como uma montanha de teoria. Na prática, um pianista de jazz faz três coisas ao mesmo tempo: *mantém o ritmo*, *toca a harmonia* (os acordes) e *conta uma história* (a melodia ou o improviso). Todo o livro serve a uma dessas três coisas. Quando um assunto parecer abstrato, pergunte a qual delas ele serve, e ele volta a fazer sentido.

== Como o livro está organizado

- *Parte 1, Fundamentos.* O instrumento, a leitura, as escalas, as tríades e a independência das mãos. Quem já toca pode ler por cima e fazer só os testes "Pronto para seguir?".
- *Parte 2, A linguagem do jazz.* Swing, acordes de sétima, _shells_, o ii–V–I, o blues e a leitura de cifras. Ao terminar, você toca músicas de verdade.
- *Parte 3, Voicings e improvisação.* _Rootless_, escalas, frases, acompanhamento, baixo e formas.
- *Parte 4, Harmonia avançada e estilos.* Substituições, dominantes alteradas, blocos, modal, bossa, choro e baladas.
- *Parte 5, Música e rotina.* Repertório arranjado, plano de 24 meses e método para tirar solos de ouvido.
- *Apêndices.* Dicionários de acordes e de escalas, caderno dos 12 tons, leituras à primeira vista (uma por semana, a partir da terceira), treino de ouvido, treinos de teoria com respostas, glossário, discografia, fontes, técnica com dedilhado e faixas de acompanhamento.

== Como estudar cada capítulo

+ *Ouça primeiro.* Cada capítulo indica gravações. Escute antes de tocar; jazz é uma língua falada, e a partitura é só a transcrição.
+ *Leia com as mãos no teclado.* Toque cada exemplo na hora em que ele aparece.
+ *Faça a "Prática".* Ela tem minutagem. Cumpra o tempo, não a quantidade. É *uma Prática por dia*: quando dois ou três capítulos se sobrepõem no calendário, eles se revezam. O capítulo 30 mostra a escala de cada mês.
+ *Passe pelo "Pronto para seguir?".* Se falhar em um item, siga adiante assim mesmo, mas deixe o item na sua rotina diária.

#dica[Exercícios "nos 12 tons" não são para uma tarde. Faça *um tom por dia*. Doze dias depois você deu a volta completa sem perceber.]

== Convenções

#table(columns: (34mm, 1fr),
  [Sinal], [Significado],
  [Cmaj7], [Dó maior com sétima maior. Em livros brasileiros é comum C7M; nos americanos, também CΔ],
  [Cm7, C7], [Dó menor com sétima; dó com sétima (dominante)],
  [Cm7♭5], [Meio-diminuto. Também escrito Cø ou Cm7(♭5)],
  [C°7], [Diminuto com sétima],
  [1, ♭3, 5, ♭7...], [Graus contados a partir da fundamental do acorde. Aparecem embaixo de muitas notas],
  [ii, V, I], [Acordes da tonalidade em algarismos romanos; minúsculo indica acorde menor],
  [Dó central], [A tecla C4, no meio do piano. As oitavas são numeradas: C3 é o dó abaixo, C5 o de cima],
  [1 a 5 sobre a nota], [Dedos: 1 polegar, 2 indicador, 3 médio, 4 anular, 5 mínimo, nas duas mãos],
  [_pp p mp mf f ff_], [Volume, de muito suave a muito forte. O garfo que abre pede para crescer; o que fecha, para diminuir],
  [Colchete sob a pauta], [Pedal direito abaixado. O vão entre dois colchetes é a troca],
  [Linha ondulada], [Acorde arpejado: as notas entram de baixo para cima, depressa],
  [m.d. / m.e.], [Mão direita / mão esquerda])

#pagebreak()
#[
  #metadata(none) <abertura>
  #place(hide(heading(level: 1)[Os tópicos do estudo]))
  #text(font: titulo-f, weight: 700, size: 30pt, fill: azul)[Os tópicos do estudo]
]

Esta é a lista do que um pianista de jazz precisa saber, na ordem em que o livro trabalha. As fontes consultadas (cursos, livros-texto abertos, currículos universitários) concordam na sequência geral: acordes de sétima, _shells_, ii–V–I, blues, _rootless_, e só depois alterações e substituições. Divergem em detalhes, como a hora de introduzir os _rootless_; aqui eles vêm depois do blues e dos primeiros temas, para que você já tenha música onde usá-los.

#[
#set text(size: 9pt)
#show table: set text(size: 9pt)
#table(columns: (7mm, 47mm, 1fr, 15mm),
  inset: (x: 4pt, y: 3.7pt),
  [Nº], [Tópico], [Por que importa], [Mês],
  [1], [Corpo, instrumento e som], [Evita dor e vício de postura; tudo depende disso], [1],
  [2], [Leitura e ritmo básico], [Dá acesso a livros, cifras e songbooks], [1],
  [3], [Escalas maiores e ciclo das quintas], [Mapa das 12 tonalidades], [1–3],
  [4], [Intervalos e tríades], [Matéria-prima de todo acorde], [2],
  [5], [Coordenação e primeiras músicas], [Duas mãos com funções diferentes], [2–3],
  [6], [Swing], [O sotaque; sem ele, notas certas soam erradas], [3],
  [7], [Acordes de sétima e cifras], [O vocabulário harmônico mínimo], [4],
  [8], [Escuta e história], [Modelo de som na cabeça], [sempre],
  [9], [_Shells_ e notas-guia], [Primeiro acompanhamento profissional], [4],
  [10], [ii–V–I maior], [A progressão mais comum do repertório], [4–5],
  [11], [ii–V–i menor], [A outra metade do repertório], [5],
  [12], [Blues], [Forma, linguagem e primeiro improviso], [5–6],
  [13], [_Lead sheet_ e forma], [Como transformar uma página em música], [6],
  [14], [_Rootless voicings_], [O som "moderno" da mão esquerda], [7–8],
  [15], [Escalas e acordes], [Quais notas combinam, e por quê], [8–9],
  [16], [Pentatônicas], [Frases abertas e seguras], [9],
  [17], [Improvisação melódica], [Motivo, espaço, nota-alvo], [10–11],
  [18], [Linguagem bebop], [Cromatismo com direção], [11–13],
  [19], [Acompanhamento (_comping_)], [O que você faz em 80% do tempo num grupo], [10–12],
  [20], [Baixo: _walking_ e _stride_], [Tocar sozinho sem banda], [12–14],
  [21], [Rhythm changes e formas], [Segunda forma mais tocada depois do blues], [13–14],
  [22], [Substituições], [Variar a harmonia com lógica], [14–15],
  [23], [Dominantes alteradas], [Tensão e cor], [15–16],
  [24], [Drop 2 e blocos], [Melodia harmonizada a duas mãos], [16–17],
  [25], [Jazz modal e quartas], [O som dos anos 1960], [17–18],
  [26], [Valsa, bossa, samba, choro], [Ritmos fora do swing; a ponte com o Brasil], [18–19],
  [27], [Baladas e rearmonização], [Som, pedal e bom gosto], [20–21],
  [28], [Introduções, finais e grupo], [Tocar com gente], [22],
  [29], [Repertório], [Dezesseis peças completas], [4–24],
  [30], [Rotina e transcrição], [O método que continua depois do livro], [sempre],
)]
