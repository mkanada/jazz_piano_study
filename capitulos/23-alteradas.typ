#cap("Dominantes alteradas e estruturas superiores", [O acorde de sétima é o lugar onde o jazz guarda os temperos.], objetivos: (
  [nomear e tocar todas as tensões de um dominante;],
  [formar acordes complexos com uma tríade simples;],
  [escolher a tensão de acordo com a resolução.]))

== As tensões

Um dominante tem dois ossos: a 3ª e a ♭7. O resto é livre.

#table(columns: (auto, 1fr, 1fr),
  [Tensão], [Em C7], [Cor],
  [♭9], [ré♭], [escura, dramática; clássica em tom menor],
  [9], [ré], [clara, macia],
  [♯9], [mi♭], [blues e atrito],
  [♯11 (♭5)], [fá♯], [brilho lídio, ironia],
  [♭13 (♯5)], [lá♭], [quente, pede resolução],
  [13], [lá], [aberta, "de cinema"])

@@p c23a bpl=6 key=C h="C7(b9) | C9 | C7(#9) | C7(#11) | C7(b13) | C13"
c: Seis cores sobre o mesmo esqueleto (mi–si♭).
t: g4+db5/1 | g4+d5 | g4+eb5 | d4+f#4+c5 | d4+ab4+c5 | d4+a4+c5
b: c3+e3+bb3/1 | c3+e3+bb3 | c3+e3+bb3 | c3+e3+bb3 | c3+e3+bb3 | c3+e3+bb3
@@

*Quando usar o quê:* se o V7 resolve em acorde *menor*, ♭9 e ♭13 soam naturais. Se resolve em *maior*, 9 e 13 são neutras, e as alteradas aumentam a surpresa. Se *não resolve* (blues, bossa parada), 9, 13 e ♯11.

== Estruturas superiores

Decorar "♯9 ♭13 com ♭5" é difícil. Tocar uma *tríade maior* é fácil. A ideia das _upper structures_ é essa: esqueleto na esquerda, tríade comum na direita, e o ouvido soma tudo.

#table(columns: (auto, auto, auto, 1fr),
  [Tríade sobre C7], [Distância], [Tensões], [Uso],
  [D (ré fá♯ lá)], [II], [9 ♯11 13], [não resolve ou resolve em maior; som lídio ♭7],
  [E♭ (mi♭ sol si♭)], [♭III], [♯9 5 ♭7], [blues, funk],
  [G♭ (sol♭ si♭ ré♭)], [♭V], [♭5 ♭7 ♭9], [alterada; é o próprio acorde do trítono],
  [A♭ (lá♭ dó mi♭)], [♭VI], [♭13 1 ♯9], [alterada, resolve em menor],
  [A (lá dó♯ mi)], [VI], [13 ♭9 3], [diminuta; resolve em maior ou menor])

@@p c23b bpl=5 key=C h="C13(#11) | C7(#9) | C7(b9,b5) | C7(#9,b13) | C13(b9)"
c: As cinco tríades sobre dó: D, E♭, G♭, A♭ e A.
t: d4+f#4+a4+d5/1 | eb4+g4+bb4+eb5 | gb4+bb4+db5 | ab4+c5+eb5 | a4+c#5+e5
b: c3+e3+bb3/1 | c3+e3+bb3 | c3+e3+bb3 | c3+e3+bb3 | c3+e3+bb3
l: II bIII bV bVI VI
@@

Depois inverta as tríades: a tensão que ficar em cima vira melodia.

@@g linha c23c "Duas estruturas em cada tom: V7 com ♭VI (alterada) e com II (♯11), resolvendo." "G7(#9,b13) | Cmaj7 | G13(#11) | Cmaj7" "eb4+g4+bb4/1 | d4+e4+g4 | e4+a4+c#5 | d4+g4+b4" "f3+b3/1 | e3+b3 | f3+b3 | e3+b3" "" 0 0 "58,80" "46,66"

A primeira estrutura, sobre G7, é a tríade de *E♭*; a segunda, a de *A*. Diga em voz alta: "sexta bemol... segunda".

== Alterada = trítono

Um G7alt completo e um D♭13 têm quase as mesmas notas. Três caminhos levam ao mesmo lugar:

- rootless de D♭7 (trítono);
- lá♭ menor melódica (escala alterada);
- pentatônica de si♭ menor.

@@p c23d bpl=4 key=C h="Dm7 | G7alt | Cmaj7 | % | Dm7 | G7alt | Cmaj7 | %" tempo="Swing"
c: Duas linhas alteradas com a sua harmonia.
t: a4/8 c5 e5 g5 f5 e5 d5 c5 | bb4 ab4 g4 f4 eb4 db4 b3 bb3 | b3 d4 e4 g4 b4/4 g4 | r/1 | f5/8 e5 c5 a4 d5 c5 a4 f4 | ab4 bb4 b4 eb5 f5 eb5 db5 ab4 | g4 b4 d5 f#5 e5/4 b4 | r/1
b: f3+a3+c4+e4/1 | f3+bb3+cb4+eb4/2 r | e3+g3/1 | r | f3+a3+c4+e4 | f3+bb3+cb4+eb4 | e3+g3+b3+d4 | r
@@

== Diminuta no dominante

A escala semitom–tom sobre V7(♭9) tem 13 natural e se repete a cada três semitons. Uma frase vira quatro, só movendo a mão:

@@p c23e bpl=4 key=C h="C13(b9) | % | % | Fmaj7" tempo="Swing"
c: Um desenho deslocado de terça menor em terça menor.
t: e4/8 g4 db5 c5 g4 bb4 e5 eb5 | bb4 db5 g5 gb5 db5 e5 bb5 a5 | g5 e5 db5 bb4 a4 gb4 eb4 db4 | c4/1
b: e3+bb3/1 | e3+bb3 | e3+bb3 | e3+a3
@@

== Sus: a dominante sem pressa

C7sus4 troca a 3ª pela 4ª. Um jeito fácil: *tríade maior um tom abaixo* sobre a fundamental: B♭/C. Ou *ii sobre V*: Gm7/C. É o som de "Maiden Voyage".

@@p c23f bpl=4 key=C h="C7sus4 | C7sus4 | C13 | Fmaj7"
c: Sus como tríade (B♭/C), como quartas, resolvendo em C13 e em F.
t: f4+bb4+d5/1 | g4+c5+f5 | e4+a4+d5 | e4+a4+c5
b: c3+bb3/1 | c3+bb3+d4 | c3+bb3 | f2+c3
@@

== Voicings alterados para duas mãos

Vários acordes abaixo abrem uma *décima* na esquerda, com uma nota no meio. A linha ondulada é o sinal de _arpejo_: toque de baixo para cima, rápido, com o pedal segurando. Se nem assim couber na sua mão, há duas saídas: passe a nota de cima da esquerda para o polegar direito, ou deixe-a de fora quando a direita já a toca. Nunca force a abertura.

@@p c23g bpl=4 key=Cm h="Dm7b5 | G7alt | Cm6 | % | Fm7 | Bb7(b9) | Eb6 | %"
c: Resoluções completas, menor e maior.
t: f4+ab4+c5+e5/1 | f4+bb4+eb5 | d4+g4+c5 | d4+g4+c5 | g4+c5+eb5 | f4+cb5+d5 | g4+c5+f5 | g4+c5+f5
b: d3+c4/1 | g2+f3+b3w | c3+eb3+a3 | c3+eb3+a3 | f3+eb4+ab4w | bb2+ab3+d4w | eb3+bb3 | eb3+bb3
@@

@@p c23h bpl=4 key=Cm tempo="Balada, 60" h="Cm6 | Ab13(#11) | Dm7b5 | G7(#9,b13) | Cm6 | F13(#11) | Dm7b5 G7alt | Cm6" dyn="1:p;3-5:<;5:mf;7-8:>" ped=1
c: "Tempero", estudo original de cor harmônica.
t: d5/2. c5/4 | d5/2 c5 | ab4+c5/2 f4+ab4 | eb4+bb4/1 | a4+d5/2. eb5/4 | g4+b4+d5/1 | ab4+c5+e5/2 bb4+eb5 | g4+d5/1
b: c3+a3+eb4/1w | ab2+gb3+c4w | d3+c4/1 | g2+f3+b3/1w | c3+a3+eb4w | f2+eb3+a3w | d3+c4/2 g2+f3+b3w | c3+a3+eb4/1w
@@

#pratica[
  *Rotina dos meses 15 e 16 (12 min).*
  + {{c23c}}, um tom por dia: 4 min.
  + G7 fixo na esquerda, passear pelas cinco tríades em inversões: 4 min.
  + ii–V–i de um standard menor, cada vez com outra tensão no V: 4 min.
]
#pronto[
  - Digo que tríade tocar sobre F7 para ter ♯11 e 13.
  - Resolvo V7alt em maior e em menor em seis tons.
  - Ouço a diferença entre ♭9 e ♯9 sem olhar.
]
#fontes[
  - Piano With Jonny, cinco tríades superiores maiores: #link("https://pianowithjonny.com/piano-lessons/upper-structure-triads-the-ultimate-piano-chord-hack/")
  - The Jazz Piano Site, _Upper Structures_: #link("https://www.thejazzpianosite.com/jazz-piano-lessons/jazz-chord-voicings/upper-structures/")
  - PianoGroove, relações de trítono nas estruturas superiores: #link("https://pianogroove.com/live-seminars/upper-structure-tritone-relationships/")
  - Mark Levine, _The Jazz Piano Book_ (Sher Music), capítulo sobre _Upper Structures_.
]
