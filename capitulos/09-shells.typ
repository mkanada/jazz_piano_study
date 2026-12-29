#cap("Shells e notas-guia", [Duas notas bastam para dizer qualquer acorde. Saber quais é meio caminho.], objetivos: (
  [acompanhar qualquer cifra com duas notas na esquerda;],
  [ouvir e tocar linhas de notas-guia;],
  [tocar um tema inteiro com shells.]))

== O que pode sair do acorde

Em Cmaj7 há quatro notas: 1, 3, 5, 7. Qual faz menos falta?

- A *5ª* não informa quase nada: é igual em Cmaj7, C7 e Cm7. Sai primeiro.
- A *3ª* diz se é maior ou menor. Fica.
- A *7ª* diz se é maj7 ou dominante. Fica.
- A *fundamental* diz o nome do acorde. Fica, enquanto não houver baixista.

Sobram 1–3–7. Como três notas espaçadas não cabem confortavelmente no grave, o pianista toca *duas por vez*: 1–3 ou 1–7. Essa casca é o _shell voicing_. Bud Powell construiu uma carreira com ela.

#tecs(
  teclado("D3:1 C4:b7", de: "C3", ate: "E4", lar: 6.6mm, alt: 21mm, legenda: [Dm7 como 1–♭7]),
  teclado("D3:1 F3:b3", de: "C3", ate: "E4", lar: 6.6mm, alt: 21mm, legenda: [Dm7 como 1–♭3]))

@@p c9a bpl=5 h="Cmaj7 | C7 | Cm7 | Cm7b5 | C6"
c: Shells 1–7 sobre dó. O último usa a 6ª no lugar da 7ª.
b: c3+b3/1 | c3+bb3 | c3+bb3 | c3+bb3 | c3+a3
lb: 1–7 1–b7 1–b7 1–b7 1–6
@@

Cm7 e C7 ficam iguais no formato 1–♭7. Quem desempata é a 3ª, na mão direita ou no próximo acorde. Não é defeito: é economia.

#dica[*Limite do grave.* Intervalos pequenos embolam lá embaixo. Regra prática: 1–3 não desce muito abaixo do dó grave (C3); 1–7 pode ir até perto do fá ou mi abaixo dele.]

== Alternar as formas

No ciclo das quintas, a fundamental salta uma quarta. Se você *alternar* 1–7 e 1–3, a voz de cima quase não se move:

@@p c9b bpl=4 key=C h="Dm7 | G7 | Cmaj7 | %"
c: ii–V–I, forma A: 1–7, 1–3, 1–7. A voz de cima desce dó, si, si.
b: d3+c4/1 | g3+b3 | c3+b3 | c3+b3
lb: 1–b7 1–3 1–7 .
@@

@@p c9c bpl=4 key=C h="Dm7 | G7 | Cmaj7 | %"
c: ii–V–I, forma B: 1–3, 1–7, 1–3. A voz de cima faz fá, fá, mi.
b: d3+f3/1 | g2+f3 | c3+e3 | c3+e3
lb: 1–b3 1–b7 1–3 .
@@

Toque as duas até a mão saber sozinha. Depois, um tom por dia:

@@g linha c9d "ii–V–I com shells, forma A, nos 12 tons." "Dm7 | G7 | Cmaj7 | %" "" "d3+c4/1 | g3+b3 | c3+b3 | c3+b3/2 r" "" 1 0 "" "38,63"

@@g linha c9e "ii–V–I com shells, forma B, nos 12 tons." "Dm7 | G7 | Cmaj7 | %" "" "d3+f3/1 | g2+f3 | c3+e3 | c3+e3/2 r" "" 1 0 "" "36,60"

== Notas-guia: a melodia escondida

A 3ª e a 7ª são chamadas *notas-guia*, porque guiam o ouvido de um acorde ao outro. No ciclo das quintas, a 7ª de um acorde desce para a 3ª do seguinte, e a 3ª vira a 7ª:

@@p c9f bpl=4 key=C h="Dm7 | G7 | Cmaj7 | %"
c: Notas-guia no ii–V–I. Duas vozes, movimento mínimo.
t: f4+c5/1 | f4+b4 | e4+b4 | e4+b4
l: b3–b7 b7–3 3–7 .
b: d3/1 | g2 | c3 | c3
@@

Quem ouve essas duas linhas ouve a harmonia inteira. Elas são três coisas ao mesmo tempo: um acompanhamento, uma melodia de fundo para arranjos e o *esqueleto dos improvisos* do capítulo 17.

@@p c9g bpl=4 key=C h="Dm7 | G7 | Cmaj7 | % | Dm7 | G7 | Cmaj7 | %" tempo="Swing"
c: Da nota-guia à melodia: nos quatro primeiros compassos a linha nua, nos seguintes enfeitada.
t: c5/1 | b4 | b4 | r | c5/4. d5/8 c5/4 a4 | b4/8 c5 b4 g4 f4/4 d4 | e4/8 g4 b4/2. | r/1
b: d3+f3/1 | g2+f3 | c3+e3 | c3+e3 | d3+f3 | g2+f3 | c3+e3 | c3+e3
@@

== Shells com a melodia

Melodia na direita, _shell_ na esquerda: já é uma versão apresentável de qualquer standard. Aqui, "Saints" com harmonia de jazz:

@@p c9h pick=4 bpl=5,5 key=F tempo="Swing" h=". | F6 | % | % | F7 | Bb6 | Dm7 | G7 | Gm7 C7 | F6"
c: "Saints" com shells, versão abreviada.
t: r/4 f4 a4 bb4 | c5/1 | r/4 f4 a4 bb4 | c5/1 | r/4 f4 a4 bb4 | c5/2 a4 | f4 a4 | g4/2. a4/8 g4 | f4/2 e4 | f4/1
b: r/1 | f2+d3/1 | f2+d3 | f2+d3 | f2+eb3 | bb2+g3 | d3+c4 | g2+f3 | g2+f3/2 c3+e3 | f2+d3/1
@@

== Um caminho com oito acordes

Muitos standards andam pelo campo harmônico inteiro de quarta em quarta. É o caso da primeira parte de "Autumn Leaves" (Joseph Kosma), talvez o primeiro tema que se estuda no mundo todo. A progressão, em sol menor:

@@p c9i bpl=4 key=Gm h="Cm7 | F7 | Bbmaj7 | Ebmaj7 | Am7b5 | D7 | Gm7 | %"
c: Ciclo diatônico em sol menor com shells alternados. Observe a voz de cima descendo por grau.
b: c3+bb3/1 | f3+a3 | bb2+a3 | eb3+g3 | a2+g3 | d3+f#3 | g2+f3 | g2+f3
lb: 1–b7 1–3 1–7 1–3 1–b7 1–3 1–b7 .
@@

@@p c9j bpl=4 key=Gm tempo="Swing médio, 100" h="Cm7 | F7 | Bbmaj7 | Ebmaj7 | Am7b5 | D7 | Gm7 | % | Cm7 | F7 | Bbmaj7 | Ebmaj7 | Am7b5 | D7 | Gm7 | %" rpt=1-16 dyn="1:mp;9:mf;13-15:>"
c: "Folhas no Bolso", estudo original sobre esse ciclo.
t: r/4 eb4/8 g4 bb4/4 g4 | a4/4. g4/8 f4/2 | r/4 d4/8 f4 a4/4 f4 | g4/2. r/4 | r/4 c4/8 eb4 g4/4 eb4 | f#4/4. eb4/8 d4/2 | r/8 d4 f4 g4 bb4/4 a4 | g4/2. r/4 | r/8 eb4 g4 bb4 d5/4 c5 | a4/8 c5 r a4 f4/2 | r/8 d4 f4 a4 c5/4 bb4 | g4/8 bb4 r g4 eb4/2 | r/8 c4 eb4 g4 c5/4 a4 | f#4/8 a4 c5 a4 eb4/4 d4 | d4/8 f4 g4 bb4~ bb4/4 a4 | g4/2. r/4
b: c3+bb3/1 | f3+a3 | bb2+a3 | eb3+g3 | a2+g3 | d3+f#3 | g2+f3 | g2+f3 | c3+bb3/2 r/8 c3+bb3/4. | f3+a3/2 r/8 f3+a3/4. | bb2+a3/2 r/8 bb2+a3/4. | eb3+g3/2 r/8 eb3+g3/4. | a2+g3/2 r/8 a2+g3/4. | d3+f#3/2 r/8 d3+f#3/4. | g2+f3/1 | g2+f3/2 r
@@

#erro[Ler o _shell_ como "duas notas quaisquer". Diga em voz alta os graus enquanto toca: "um-sete, um-três". Sem o nome, vira geografia, e geografia não transpõe.]

#pratica[
  *Rotina (12 min).*
  + {{c9d}} e {{c9e}}, tom do dia: 4 min.
  + Notas-guia na direita, fundamental na esquerda, mesmo tom: 3 min.
  + Pegue uma página qualquer de songbook e toque *só shells*, sem melodia, com o clique no 2 e 4: 5 min.
]
#pronto[
  - Toco ii–V–I com shells nas formas A e B em seis tons.
  - Canto a linha das notas-guia enquanto toco as fundamentais.
  - Toco "Folhas no Bolso" sem parar a 80 bpm.
]
#fontes[
  - Piano With Jonny, exercício básico de shells em ii–V–I: #link("https://pianowithjonny.com/piano-lessons/the-ultimate-beginner-jazz-chord-exercise/")
  - _Jazz Almanac_, guia para iniciantes (shells, ii–V–I): #link("https://neuro-psycho-group.github.io/Jazz-Almanac/beginners.html")
  - _Open Music Theory_, voicings e o paradigma 3–7: #link("https://viva.pressbooks.pub/openmusictheory/chapter/jazz-voicings/")
]
