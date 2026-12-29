#cap("Intervalos e tríades", [Acorde é uma pilha de intervalos. Aprenda a medir a pilha e você nunca mais decora acorde.], objetivos: (
  [reconhecer e tocar os doze intervalos;],
  [montar tríades maiores, menores, diminutas e aumentadas;],
  [encadear acordes com inversões, movendo pouco a mão.]))

== Intervalos

Intervalo é a distância entre duas notas. O nome tem duas partes: o *número* (quantas letras de uma à outra, contando as duas) e a *qualidade* (quantos semitons exatamente).

#table(columns: (auto, 1fr, auto, 1fr),
  [Semitons], [Intervalo (grau)], [A partir do dó], [Lembra o quê],
  [1], [2ª menor (♭2, ♭9)], [ré♭], [tema de _Tubarão_],
  [2], [2ª maior (2, 9)], [ré], [começo da escala],
  [3], [3ª menor (♭3)], [mi♭], [som triste, início de "Greensleeves"],
  [4], [3ª maior (3)], [mi], [começo de "Saints"],
  [5], [4ª justa (4, 11)], [fá], [começo do "Hino Nacional", "Amazing Grace"],
  [6], [trítono (♯4, ♭5, ♯11)], [fá♯ / sol♭], [sirene; o coração do blues e do V7],
  [7], [5ª justa (5)], [sol], [vazio, aberto],
  [8], [6ª menor (♭6, ♯5, ♭13)], [lá♭], [tensão romântica],
  [9], [6ª maior (6, 13)], [lá], [doce; começo de "My Bonnie"],
  [10], [7ª menor (♭7)], [si♭], [blues],
  [11], [7ª maior (7)], [si], [quase a oitava; brilho],
  [12], [8ª justa], [dó], [a mesma nota, outra altura])

@@p c4a bpl=6
c: Os doze intervalos a partir do dó. Toque, cante a nota de cima, confira.
t: c4+db4/2 c4+d4 | c4+eb4 c4+e4 | c4+f4 c4+f#4 | c4+g4 c4+ab4 | c4+a4 c4+bb4 | c4+b4 c4+c5
l: b2 2 b3 3 4 #4 5 b6 6 b7 7 8
@@

#dica[Treine ouvido junto com dedo. Cinco minutos por dia num aplicativo de percepção, começando só com 3ª menor, 3ª maior e 5ª, mudam a forma como você escuta discos em um mês.]

== As quatro tríades

Tríade são três notas em terças: 1, 3 e 5. Mudando meio tom aqui e ali, surgem quatro tipos:

#table(columns: (auto, auto, auto, 1fr),
  [Tipo], [Graus], [Cifra], [Som],
  [Maior], [1 3 5], [C], [estável, claro],
  [Menor], [1 ♭3 5], [Cm], [estável, escuro],
  [Diminuta], [1 ♭3 ♭5], [C°], [instável, quer se mover],
  [Aumentada], [1 3 ♯5], [C+], [suspensa, flutuante])

@@p c4b bpl=4 h="C | Cm | Cdim | C+"
c: As quatro tríades sobre dó. Do primeiro ao terceiro, só uma nota muda por vez.
t: c4+e4+g4/1 | c4+eb4+g4 | c4+eb4+gb4 | c4+e4+g#4
l: 1–3–5 1–b3–5 1–b3–b5 1–3–#5
@@

== Inversões

A mesma tríade pode ter o 1, o 3 ou o 5 embaixo. São a *posição fundamental*, a *primeira* e a *segunda inversão*. O acorde é o mesmo; muda o peso e, sobretudo, muda onde a mão está.

#tecs(
  teclado("C4:1 E4:3 G4:5", de: "C4", ate: "E5", lar: 5mm, alt: 20mm, legenda: [Fundamental]),
  teclado("E4:3 G4:5 C5:1", de: "C4", ate: "E5", lar: 5mm, alt: 20mm, legenda: [1ª inversão]),
  teclado("G4:5 C5:1 E5:3", de: "C4", ate: "E5", lar: 5mm, alt: 20mm, legenda: [2ª inversão]))

@@g triades maior
@@g triades menor

== Condução de vozes: mova pouco

Aqui está a ideia mais importante do capítulo. Para ir de C a F, você *pode* pular a mão inteira. Mas o dó pertence aos dois acordes: deixe-o parado e mova só os outros dedos.

@@p c4c bpl=4 h="C | F | G | C"
c: Tudo em posição fundamental: a mão pula, o som pula.
t: c4+e4+g4/1 | f4+a4+c5 | g4+b4+d5 | c4+e4+g4
b: c3/1 | f3 | g3 | c3
@@

@@p c4d bpl=4 h="C | F | G | C"
c: Com inversões: a mão quase não sai do lugar. Isso é condução de vozes.
t: c4+e4+g4/1 | c4+f4+a4 | b3+d4+g4 | c4+e4+g4
b: c3/1 | f2 | g2 | c3
@@

Duas regras resolvem quase tudo:

+ *Nota comum fica.*
+ *As outras andam para a mais próxima.*

Tudo o que vem depois (_shells_, _rootless_, drop 2) são aplicações dessas duas regras.

== Os acordes de uma tonalidade

Empilhe terças sobre cada grau da escala maior, usando só notas da escala. Surgem sempre os mesmos tipos:

@@p c4e bpl=7 h="C | Dm | Em | F | G | Am | Bdim" 
c: Campo harmônico de dó maior, em tríades.
t: c4+e4+g4/1 | d4+f4+a4 | e4+g4+b4 | f4+a4+c5 | g4+b4+d5 | a4+c5+e5 | b4+d5+f5
l: I ii iii IV V vi vii°
@@

Os algarismos romanos dizem a *função*, não a nota: I–IV–V em dó é C–F–G; em fá, é F–B♭–C. Pensar em números é o que permite tocar a mesma música em outro tom, e é assim que músicos de jazz se comunicam no palco.

@@p c4f bpl=4 h="C | Am | F | G | C | Am | Dm G | C"
c: Estudo de tríades. A esquerda faz o baixo, a direita conduz as vozes.
t: c4+e4+g4/2 c4+e4+g4 | c4+e4+a4 c4+e4+a4 | c4+f4+a4 c4+f4+a4 | b3+d4+g4 b3+d4+g4 | c4+e4+g4/4 r c4+e4+g4 r | c4+e4+a4 r c4+e4+a4 r | d4+f4+a4/2 b3+d4+g4 | c4+e4+g4/1
b: c3/1 | a2 | f2 | g2 | c3/2 g2 | a2 e3 | d3 g2 | c3/1
@@

@@p c4g bpl=4 key=F h="F | Dm | Bb | C | F | Dm | Gm C | F"
c: O mesmo estudo em fá. Compare: os números não mudaram (I, vi, IV, V, ii).
t: a3+c4+f4/2 a3+c4+f4 | a3+d4+f4 a3+d4+f4 | bb3+d4+f4 bb3+d4+f4 | g3+c4+e4 g3+c4+e4 | a3+c4+f4/4 r a3+c4+f4 r | a3+d4+f4 r a3+d4+f4 r | bb3+d4+g4/2 g3+c4+e4 | a3+c4+f4/1
b: f2/1 | d3 | bb2 | c3 | f2/2 c3 | d3 a2 | g2 c3 | f2/1
@@

#pratica[
  *Rotina (10 min, dentro da sessão).*
  + Um tom por dia: tríade maior e menor em três inversões, cada mão: 4 min.
  + {{c4f}} em dó; na semana seguinte em fá e sol: 4 min.
  + Alguém (ou um aplicativo) sorteia: "Mi♭ menor!". Toque em dois segundos: 2 min.
]
#pronto[
  - Monto qualquer tríade maior ou menor em até três segundos.
  - Toco o {{c4d}} sem olhar para a mão direita.
  - Sei o ii e o V de C, F, G e B♭.
]
#fontes[
  - _Open Music Theory_, capítulos sobre intervalos e tríades: #link("https://viva.pressbooks.pub/openmusictheory/")
  - Almir Chediak, _Harmonia e Improvisação_, vol. 1 (Lumiar / Irmãos Vitale): a cifra como se usa no Brasil.
]
