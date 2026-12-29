#cap("Melodia em blocos e drop 2", [Quando a melodia inteira caminha em acordes, o piano vira um naipe de saxofones.], objetivos: (
  [harmonizar uma melodia com a escala de sexta diminuta;],
  [transformar posição fechada em drop 2;],
  [usar blocos no clímax de um arranjo.]))

== Posição fechada em quatro vozes

A melodia fica em cima e três notas do acorde se penduram logo abaixo. O problema são as notas da melodia que *não* são do acorde. A solução é a escala de Barry Harris do capítulo 18: notas de C6 recebem *C6*; as outras recebem *Ddim7*.

@@p c24a bpl=4 key=C h="C6 Ddim7 | C6 Ddim7 | C6 Ddim7 | C6 Ddim7"
c: A escala de dó (com sol♯/lá♭) harmonizada em posição fechada. A melodia é a nota mais aguda.
t: e4+g4+a4+c5/2 f4+ab4+b4+d5 | g4+a4+c5+e5 ab4+b4+d5+f5 | a4+c5+e5+g5 b4+d5+f5+ab5 | c5+e5+g5+a5 d5+f5+ab5+b5
l: dó ré mi fá sol lá♭ lá si
@@

== Mãos travadas (_locked hands_)

O estilo que George Shearing popularizou nos anos 1940 e 50: os quatro sons na direita e a *melodia dobrada* uma oitava abaixo, na esquerda. As mãos andam coladas.

@@p c24b bpl=4 key=C tempo="Swing" h="C6 | % | Dm7 G7@2 | C6"
c: Locked hands. Os diminutos são acordes de passagem. A esquerda toca só a nota mais aguda da direita, oitava abaixo.
t: e4+g4+a4+c5/4 f4+ab4+b4+d5 g4+a4+c5+e5/2 | a4+c5+e5+g5/4 g4+a4+c5+e5 f4+ab4+b4+d5 e4+g4+a4+c5 | f4+a4+c5+d5 f4+g4+b4+d5 f4+ab4+b4+d5/2 | e4+g4+a4+c5/1
b: c4/4 d4 e4/2 | g4/4 e4 d4 c4 | d4 d4 d4/2 | c4/1
@@

== Drop 2

Pegue a posição fechada e *abaixe uma oitava a segunda voz de cima para baixo*. O som abre, e a mão esquerda passa a ter uma linha de baixo-tenor.

@@p c24c bpl=2 w=.75 key=C h="C6 | C6"
c: De fechada para drop 2: o lá (segunda voz) desce uma oitava e vai para a esquerda.
t: e4+g4+a4+c5/1 | e4+g4+c5
b: r/1 | a3
@@

A nota da esquerda fica, em geral, uma décima abaixo da melodia. A escala inteira em drop 2:

@@p c24d bpl=4 key=C h="C6 Ddim7 | C6 Ddim7 | C6 Ddim7 | C6 Ddim7"
c: Sexta diminuta em drop 2.
t: e4+g4+c5/2 f4+ab4+d5 | g4+a4+e5 ab4+b4+f5 | a4+c5+g5 b4+d5+ab5 | c5+e5+a5 d5+f5+b5
b: a3/2 b3 | c4 d4 | e4 f4 | g4 ab4
@@

@@g linha c24e "Acorde de 6ª e seu diminuto em drop 2, nos 12 tons." "C6 Ddim7 | C6 Ddim7 | C6 | %" "e4+g4+c5/2 f4+ab4+d5 | g4+a4+e5 ab4+b4+f5 | a4+c5+g5/1 | a4+c5+g5/2 r" "a3/2 b3 | c4 d4 | e4/1 | e4/2 r" "" 1 0 "58,84" junto

== Todos os acordes são sextas

A escala parece servir só ao acorde C6, mas veja: *Am7 = C6*. *Dm7 = F6*. *Fmaj7* aceita *Am7 = C6* por cima. *G7* aceita *Bm7♭5 = Dm6*. Com sextas maiores e menores você cobre tudo:

#table(columns: (auto, 1fr, 1fr),
  [Acorde], [Use], [Regra],
  [C6, Cmaj7], [C6 (ou G6 para maj7 e 9)], [a própria; ou a 5ª],
  [Am7], [C6], [3ª menor acima],
  [G7], [Dm6], [5ª acima, sexta menor],
  [G7alt], [A♭m6], [meio tom acima, sexta menor],
  [Bm7♭5], [Dm6], [3ª menor acima, sexta menor])

@@p c24f bpl=4 key=C h="Dm7 | G7 | Cmaj7 | % | Dm7 | G7alt | Cmaj7 | %"
c: ii–V–I em drop 2: F6, Dm6 (ou A♭m6), G6.
t: f4+a4+d5/2 a4+c5+f5 | a4+b4+f5 f4+a4+d5 | g4+b4+e5 e4+g4+d5 | d4+e4+b4/1 | c5+d5+a5/2 a4+c5+f5 | ab4+cb5+f5 f4+ab4+eb5 | e4+g4+d5 d4+e4+b4 | b3+e4+g4/1
b: c4/2 d4 | d4 b3 | d4 b3 | g3/1 | f4/2 d4 | eb4 cb4 | b3 g3 | c3/1
@@

== A irmã menor

A tabela acima usou *Dm6* e *A♭m6*, mas até aqui só harmonizamos a escala de um acorde de sexta *maior*. A menor funciona igual: abaixe a 3ª. A escala fica 1 2 ♭3 4 5 ♭6 6 7, e o diminuto que preenche os buracos é *o mesmo* de C6: Ddim7 (ré fá lá♭ si).

@@p c24i bpl=4 key=Cm h="Cm6 Ddim7 | Cm6 Ddim7 | Cm6 Ddim7 | Cm6 Ddim7"
c: Sexta diminuta *menor* em drop 2. Compare com o {{c24d}}: só o mi virou mi♭.
t: eb4+g4+c5/2 f4+ab4+d5 | g4+a4+eb5 ab4+b4+f5 | a4+c5+g5 b4+d5+ab5 | c5+eb5+a5 d5+f5+b5
b: a3/2 b3 | c4 d4 | eb4 f4 | g4 ab4
@@

Vale para Cm6 como tônica, mas também para todos os acordes que a tabela traduz em sexta menor. Um exemplo: sobre F7 ou Am7♭5, pense em Cm6 e ande por esta mesma escala.

@@g linha c24j "Acorde de sexta menor e seu diminuto em drop 2, nos 12 tons." "Cm6 Ddim7 | Cm6 Ddim7 | Cm6 | %" "eb4+g4+c5/2 f4+ab4+d5 | g4+a4+eb5 ab4+b4+f5 | a4+c5+g5/1 | a4+c5+g5/2 r" "a3/2 b3 | c4 d4 | eb4/1 | eb4/2 r" "" 1 1 "58,84" junto

@@p c24k bpl=4 key=Cm h="Dm7b5 | G7alt | Cm6 | %"
c: ii–V–i menor só com sextas menores: Fm6, A♭m6, Cm6. É a mesma forma de mão em três lugares.
t: f4+ab4+d5/2 ab4+c5+f5 | ab4+cb5+f5 f4+ab4+eb5 | g4+a4+eb5 eb4+g4+c5 | g4+a4+eb5/1
b: c4/2 d4 | eb4 cb4 | c4 a3 | c4/1
@@

== Blocos à maneira de Red Garland

Mais simples e muito eficaz no último chorus: a esquerda toca o *rootless* em ritmo; a direita toca *oitava com uma nota no meio* na melodia, tudo junto. A nota do meio é a 5ª acima da de baixo; quando ela não serve ao acorde, use a 4ª.

@@p c24g bpl=4 key=F tempo="Swing" h="F7 | Bb7 | F7 | %"
c: Blocos em oitava, com uma nota no meio, sobre blues em fá. No B♭7, o meio (ré) forma um trítono com o lá♭. As mãos atacam juntas.
t: c5+g5+c6/4^ r/8 a4+d5+a5> r c5+g5+c6 a4+d5+a5/4 | c5+g5+c6/4^ r/8 ab4+d5+ab5> r/2 | c5+g5+c6/4^ r/8 a4+d5+a5> r f4+c5+f5 a4+d5+a5/4 | f4+c5+f5/4^ r r/2
b: eb3+g3+a3+d4/4^ r/8 eb3+g3+a3+d4 r eb3+g3+a3+d4 eb3+g3+a3+d4/4 | d3+g3+ab3+c4/4^ r/8 d3+g3+ab3+c4 r/2 | eb3+g3+a3+d4/4^ r/8 eb3+g3+a3+d4 r eb3+g3+a3+d4 eb3+g3+a3+d4/4 | eb3+g3+a3+d4/4^ r r/2
@@

== Aplicação

@@p c24h bpl=4 key=F tempo="Swing médio, 104" h="F6 | D7(b9) | Gm7 | C7 | F6 | D7(b9) | Gm7 C7 | F6" dyn="1:mp;5:mf;7-8:>"
c: "Uma Página" em drop 2. A melodia longa recebe acorde; a curta anda sozinha.
t: d4+f4+c5/2 c4+d4+a4/4 a3+c4+f4 | a3+c4+f#4/4. c4+eb4+a4/8~ c4+eb4+a4/2 | d4+f4+bb4/2 bb3+d4+g4/4 f3+g3+d4 | g3+bb3+e4/4. bb3+d4+g4/8~ bb3+d4+g4/2 | d4+f4+c5/2 c4+d4+a4/4 a3+c4+f4 | f#4/8 a4 c5 f#4+a4+d5~ f#4+a4+d5/2 | d4+f4+bb4/8 a4 g4 f4 g3+bb3+e4/4 bb3+d4+g4 | a3+c4+f4/2. r/4
b: a3/2 f3/4 d3 | eb3/4. f#3/8~ f#3/2 | g3/2 f3/4 bb2 | d3/4. e3/8~ e3/2 | a3/2 f3/4 d3 | r/4. c4/8~ c4/2 | g3/2 d3/4 e3 | d3/2. r/4
@@

#erro[Tocar blocos pesados. O segredo é timbrar: a nota de cima com o dobro do volume das de dentro. Estude tocando a melodia forte e as outras quase mudas.]
#ouca[*George Shearing Quintet*, "Lullaby of Birdland" (1952). *Red Garland*, "Groovy". *Bill Evans*, solos em blocos em "I Should Care". *Barry Harris* em qualquer balada.]
#pratica[
  *Rotina dos meses 16 e 17 (15 min).*
  + {{c24d}}, depois {{c24e}} no tom do dia: 4 min.
  + {{c24j}}, tom do dia: 3 min.
  + ii–V–I maior e menor em drop 2, {{c24f}} e {{c24k}}: 4 min.
  + Quatro compassos de uma melodia que você já toca, em blocos, timbrando a voz de cima: 4 min.
]
#pronto[
  - Toco a escala de sexta diminuta, maior e menor, em drop 2 em quatro tons.
  - Harmonizo a primeira frase de uma melodia em blocos.
  - Uso blocos por oito compassos num blues.
]
#fontes[
  - Wikipedia, _Locked hands style_ e _Block chord_: #link("https://en.wikipedia.org/wiki/Locked_hands_style")
  - Piano With Jonny, guia de drop 2: #link("https://pianowithjonny.com/piano-lessons/drop-2-piano-voicings-the-complete-guide/")
  - The Jazz Piano Site, posição fechada em quatro vozes: #link("https://www.thejazzpianosite.com/jazz-piano-lessons/jazz-chord-voicings/four-way-close/?amp=1")
  - Mark Levine, _The Drop 2 Book_ (Sher Music).
]
