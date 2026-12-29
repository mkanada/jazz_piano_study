#cap("Escalas e acordes", [A escala é o acorde deitado. O acorde é a escala em pé.], objetivos: (
  [associar cada tipo de acorde a uma escala principal;],
  [usar os modos sem decorar 84 escalas;],
  [tratar escalas como fonte de melodia, não como melodia.]))

== A ideia

Empilhe as notas de ré dórico em terças: ré fá lá dó mi sol si. É Dm7 com 9ª, 11ª e 13ª. *Acorde e escala são o mesmo conjunto de sons*, organizados de modo diferente. Daí a pergunta prática: diante de um acorde, que notas estão disponíveis?

== Os modos da escala maior

Comece a escala de dó em cada uma das suas notas e você tem os sete modos:

#table(columns: (auto, auto, auto, auto, 1fr),
  [Modo], [De], [Graus], [Acorde], [Em uma frase],
  [Jônio], [dó], [1 2 3 4 5 6 7], [maj7], [a escala maior],
  [Dórico], [ré], [1 2 ♭3 4 5 6 ♭7], [m7], [menor com luz; o ii],
  [Frígio], [mi], [1 ♭2 ♭3 4 5 ♭6 ♭7], [m7, sus♭9], [espanhol],
  [Lídio], [fá], [1 2 3 ♯4 5 6 7], [maj7♯11], [maior flutuante],
  [Mixolídio], [sol], [1 2 3 4 5 6 ♭7], [7], [o V; o blues],
  [Eólio], [lá], [1 2 ♭3 4 5 ♭6 ♭7], [m7 (vi)], [menor natural],
  [Lócrio], [si], [1 ♭2 ♭3 4 ♭5 ♭6 ♭7], [m7♭5], [o ii do menor])

@@p c15a bpl=3 key=C h="Dm7 | G7 | Cmaj7"
c: Dórico, mixolídio e jônio no ii–V–I: sete notas, três pontos de partida.
t: d4/8 e4 f4 g4 a4 b4 c5 d5 | g4 a4 b4 c5 d5 e5 f5 g5 | c4 d4 e4 f4 g4 a4 b4 c5
l: 1 2 b3 4 5 6 b7 1 1 2 3 4 5 6 b7 1 1 2 3 4 5 6 7 1
@@

#dica[No ii–V–I maior não pense em três escalas. Pense em *uma* (a do I) e em *três conjuntos de notas de repouso* (as dos acordes). Os modos valem mais quando o acorde fica parado muito tempo.]

@@g linha c15b "ii–V–I em colcheias nos 12 tons: sobe o dórico, desce o mixolídio, pousa na 3ª." "Dm7 | G7 | Cmaj7 | %" "d4/8 e4 f4 g4 a4 b4 c5 d5 | f5 e5 d5 c5 b4 a4 g4 f4 | e4/1 | r/1" "" "" 1 0 "57,82"

== Notas a tratar com cuidado

Nem toda nota da escala serve para *parar*. A 4ª sobre maj7 e sobre 7 fica a um semitom da 3ª: ótima de passagem, ruim de repouso. Chamam-na _avoid note_, mas o nome exagera. Teste você mesmo:

@@p c15c bpl=2 key=C h="Cmaj7 | Cmaj7"
c: O fá de passagem (primeiro compasso) e o fá parado (segundo). Ouça a diferença.
t: g4/8 f4 e4 d4 e4/2 | g4/4 f4/2.
b: c3+e3+b3/1 | c3+e3+b3
@@

== A menor melódica e suas filhas

A menor melódica do jazz é a escala maior com a 3ª abaixada: 1 2 ♭3 4 5 6 7, igual na subida e na descida. Três dos seus modos resolvem problemas difíceis:

#table(columns: (auto, auto, auto, 1fr),
  [Modo], [Acorde], [Atalho], [Exemplo],
  [Menor melódica (1º)], [m6, mMaj7], [ela mesma], [Cm6: dó menor melódica],
  [Lídio ♭7 (4º)], [7(♯11)], [melódica uma 5ª acima], [C7(♯11): sol menor melódica],
  [Lócrio ♮2 (6º)], [m7♭5], [melódica uma 3ª menor acima], [Dm7♭5: fá menor melódica],
  [Alterada (7º)], [7alt], [melódica meio tom acima], [G7alt: lá♭ menor melódica])

@@p c15d bpl=4 key=C h="Dm7b5 | G7alt | Cm6 | %"
c: O ii–V–i menor com três melódicas: fá, lá♭ e dó.
t: f4/8 g4 ab4 bb4 c5 d5 e5 f5 | eb5 db5 cb5 bb4 ab4 g4 f4 eb4 | d4 eb4 f4 g4 a4 b4 c5 d5 | eb5/1
b: d3+c4/1 | g3+b3 | c3+a3 | c3+a3
@@

== Escalas simétricas

*Diminuta.* Alterna tom e semitom, oito notas. Só existem três no teclado, assim como só existem três acordes diminutos.
- Sobre C°7: *tom–semitom* (1 2 ♭3 4 ♭5 ♭6 6 7).
- Sobre C7(♭9): *semitom–tom* (1 ♭2 ♭3 3 ♯4 5 6 ♭7), que dá ♭9, ♯9, ♯11 e 13 naturais.

*Tons inteiros.* Seis notas, só duas escalas possíveis. Sobre C7(♯5). Um som de sonho; Monk a usava como assinatura. Um tempero: pouco.

@@p c15e bpl=3 key=C h="C7(b9) | C7#5 | Cdim7"
c: Diminuta semitom–tom, tons inteiros e diminuta tom–semitom, todas sobre dó.
t: c4/8 db4 eb4 e4 f#4 g4 a4 bb4 | c4/4 d4/8 e4 f#4 g#4 bb4/4 | c4/8 d4 eb4 f4 gb4 ab4 a4 b4
l: 1 b9 #9 3 #11 5 13 b7 1 9 3 #11 #5 b7 1 2 b3 4 b5 b6 6 7
@@

== A tabela que resolve 95% dos casos

#table(columns: (auto, 1fr, 1fr),
  [Se vir...], [Toque primeiro], [Para variar],
  [maj7, 6], [maior (jônia)], [lídia],
  [m7 (ii, iii, vi)], [dórica], [pentatônica menor],
  [m6, mMaj7], [menor melódica], [dórica],
  [7 que resolve em maior], [mixolídia], [lídia ♭7, diminuta, alterada],
  [7 que resolve em menor], [menor harmônica do tom de chegada], [alterada],
  [7 parado (blues)], [mixolídia + blues], [lídia ♭7],
  [7(♯11)], [lídia ♭7], [tons inteiros],
  [7alt], [alterada], [diminuta semitom–tom],
  [m7♭5], [lócria], [lócria ♮2],
  [°7], [diminuta tom–semitom], [menor harmônica do acorde seguinte],
  [7sus4], [mixolídia], [pentatônica do 4º grau])

== Transformar escala em melodia

Toque uma escala reta e ela soa como exercício. Quatro operações a transformam:

@@p c15f bpl=4 key=C tempo="Swing" h="Dm7 | % | % | %"
c: Ré dórico em quatro roupas: saltos de terça, tétrades, mudança de direção, com espaço.
t: d4/8 f4 e4 g4 f4 a4 g4 b4 | d4 f4 a4 c5 b4 g4 e4 g4 | a4 b4 c5 a4 g4 f4 g4 e4 | d4/4 r/8 a4 r c5 b4/4^
@@

#pratica[
  *Rotina dos meses 8 e 9 (12 min).*
  + {{c15b}}, tom do dia: 3 min.
  + Uma escala nova por semana, na ordem: dórica, mixolídia, lídia, menor melódica, alterada, diminuta: 4 min.
  + Um acorde parado na esquerda, dois minutos de melodia na direita, só com aquela escala, *cantando junto*: 5 min.
]
#pronto[
  - Digo a escala principal de cada um dos onze casos da tabela.
  - Improviso dois minutos em Dm7 sem subir nem descer mais de quatro notas seguidas da escala.
  - Toco a alterada de sol pensando em lá♭ menor melódica.
]
#fontes[
  - _Open Music Theory_, _Chord-Scale Theory_ (John Kocur), na unidade de jazz: #link("https://viva.pressbooks.pub/openmusictheory/")
  - BYU–Idaho, teoria para improvisação (PDF): #link("https://content.byui.edu/file/be14498b-aa3f-4b2a-b9e6-4fb3fdbd1d12/1/04%20Theory%201.pdf")
  - Mark Levine, _The Jazz Theory Book_ (Sher Music): a referência mais completa sobre o assunto.
]
