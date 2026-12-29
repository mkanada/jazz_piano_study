#cap("Acordes de sétima e cifras", [A tríade diz se é claro ou escuro. A sétima diz para onde o acorde quer ir.], objetivos: (
  [montar os cinco acordes de sétima sobre qualquer fundamental;],
  [ler qualquer cifra de um songbook;],
  [tocar o campo harmônico em sétimas.]))

== Os cinco acordes

Acrescente mais uma terça sobre a tríade e o acorde ganha *sétima*. No jazz, quase não se toca tríade pura; a sétima é o padrão. Cinco tipos dão conta de praticamente todo o repertório:

#table(columns: (auto, auto, auto, 1fr),
  [Nome], [Graus], [Cifras], [Função usual],
  [Maior com 7ª maior], [1 3 5 7], [Cmaj7, C7M, CΔ], [repouso (I) ou IV],
  [Dominante], [1 3 5 ♭7], [C7], [tensão (V); no blues, também repouso],
  [Menor com 7ª], [1 ♭3 5 ♭7], [Cm7, C–7], [preparação (ii), ou iii, vi],
  [Meio-diminuto], [1 ♭3 ♭5 ♭7], [Cm7♭5, Cø], [ii do tom menor],
  [Diminuto], [1 ♭3 ♭5 ♭♭7], [C°7, Cdim7], [passagem])

@@p c7a bpl=5 h="Cmaj7 | C7 | Cm7 | Cm7b5 | Cdim7"
c: A escada de sétimas. A cada passo, uma nota desce meio tom.
t: c4+e4+g4+b4/1 | c4+e4+g4+bb4 | c4+eb4+g4+bb4 | c4+eb4+gb4+bb4 | c4+eb4+gb4+a4
l: 7 b7 b3 b5 bb7
@@

A nota "♭♭7" do diminuto é a sétima menor abaixada mais uma vez: em dó, si♭♭, que no teclado é o lá. O diminuto divide a oitava em quatro partes iguais de três semitons, e por isso C°7, E♭°7, G♭°7 e A°7 têm *as mesmas teclas*. Só existem três diminutos diferentes no piano.

#tecs(
  teclado("C4:1 E4:3 G4:5 B4:7", de: "C4", ate: "B4", lar: 6mm, alt: 21mm, legenda: [Cmaj7]),
  teclado("C4:1 E4:3 G4:5 Bb4:b7", de: "C4", ate: "B4", lar: 6mm, alt: 21mm, legenda: [C7]),
  teclado("C4:1 Eb4:b3 G4:5 Bb4:b7", de: "C4", ate: "B4", lar: 6mm, alt: 21mm, legenda: [Cm7]))

== Ouvir a diferença

Toque os cinco em sequência, segurando quatro tempos cada um, e dê a cada som *a sua palavra*: maj7 "tarde", 7 "fome", m7 "chuva"... O que importa é a associação ser sua. Depois feche os olhos, peça a alguém que toque um deles, e adivinhe.

== A série completa

Toque *uma linha por dia*, cada mão, depois juntas. Diga o nome do acorde antes de tocar.

@@g setimas 0
@@g setimas 6

== O campo harmônico em sétimas

Empilhando terças com as notas de dó maior, cada grau ganha o seu tipo de acorde. Decore a linha de baixo; ela vale nos 12 tons:

@@p c7b bpl=7 h="Cmaj7 | Dm7 | Em7 | Fmaj7 | G7 | Am7 | Bm7b5"
c: Campo harmônico de dó maior em sétimas.
t: c4+e4+g4+b4/1 | d4+f4+a4+c5 | e4+g4+b4+d5 | f4+a4+c5+e5 | g4+b4+d5+f5 | a4+c5+e5+g5 | b4+d5+f5+a5
l: Imaj7 ii7 iii7 IVmaj7 V7 vi7 vii∅
@@

Três observações que economizam anos:

- Só existe *um* dominante (V7) em cada tom maior. Ver um acorde "7" já conta a tonalidade provável: G7 aponta para C.
- ii, iii e vi são todos *m7*: o som isolado não diz o grau; o contexto diz.
- Os acordes maiores são só I e IV.

== Funções: casa, estrada, precipício

Os sete acordes se agrupam em três papéis:

#table(columns: (auto, auto, 1fr),
  [Função], [Graus], [Sensação],
  [Tônica], [I, iii, vi], [em casa],
  [Subdominante], [ii, IV], [saiu de casa],
  [Dominante], [V, vii∅], [precisa voltar])

O motor do V7 é o *trítono* entre a sua 3ª e a sua ♭7. Em G7, são si e fá: o si quer subir ao dó, o fá quer descer ao mi. Toque e ouça:

@@p c7c bpl=2 w=.7 h="G7 | Cmaj7"
c: O trítono si–fá se resolve em dó–mi.
t: b3+f4/1 | c4+e4
b: g2/1 | c3
l: 3–b7 1–3
@@

== Como ler qualquer cifra

Leia em quatro pedaços, sempre nesta ordem: *fundamental* + *tríade* + *sétima* + *enfeites*.

#table(columns: (auto, auto, 1fr),
  [Cifra], [Graus], [Observação],
  [C6], [1 3 5 6], [repouso sem o brilho do maj7],
  [Cm6], [1 ♭3 5 6], [tônica menor],
  [CmMaj7], [1 ♭3 5 7], [menor com sétima maior; som de filme policial],
  [C7sus4], [1 4 5 ♭7], [a 4ª no lugar da 3ª],
  [C9, C13], [... ♭7 9 (13)], [dominante com extensões: a 7ª está subentendida],
  [Cadd9], [1 3 5 9], [9ª sem sétima],
  [C7(♭9)], [1 3 5 ♭7 ♭9], [dominante alterada],
  [C7alt], [1 3 ♭7 + ♭9 ♯9 ♭5 ♯5], [você escolhe as alterações],
  [C/E], [tríade de C, baixo em mi], [a nota depois da barra é o baixo])

#erro[Confundir *C7* com *Cmaj7*. O "7" sozinho é sempre a sétima *menor*. A sétima maior precisa ser anunciada: maj7, 7M ou Δ.]

== Estudo: sétimas com inversões

Em posição fundamental, as sétimas pulam. Com inversões, valem as duas regras do capítulo 4.

@@p c7d bpl=4 h="Cmaj7 | Am7 | Dm7 | G7 | Em7 | Am7 | Dm7 G7 | Cmaj7"
c: Estudo de condução em sétimas. Só uma ou duas vozes mudam de cada vez.
t: e4+g4+b4+c5/1 | e4+g4+a4+c5 | d4+f4+a4+c5 | d4+f4+g4+b4 | d4+e4+g4+b4 | c4+e4+g4+a4 | c4+d4+f4+a4/2 b3+d4+f4+g4 | b3+c4+e4+g4/1
b: c3/1 | a2 | d3 | g2 | e3 | a2 | d3/2 g2 | c3/1
@@

@@p c7e bpl=4 key=F h="Fmaj7 | Dm7 | Gm7 | C7 | Am7 | Dm7 | Gm7 C7 | Fmaj7"
c: O mesmo caminho em fá, com ritmo.
t: a3+c4+e4+f4/2 r/8 a3+c4+e4+f4 r/4 | a3+c4+d4+f4/2 r/8 a3+c4+d4+f4 r/4 | g3+bb3+d4+f4/2 r/8 g3+bb3+d4+f4 r/4 | g3+bb3+c4+e4/2 r/8 g3+bb3+c4+e4 r/4 | g3+a3+c4+e4/2 r/8 g3+a3+c4+e4 r/4 | f3+a3+c4+d4/2 r/8 f3+a3+c4+d4 r/4 | f3+g3+bb3+d4/2 e3+g3+bb3+c4 | e3+f3+a3+c4/1
b: f2/1 | d3 | g2 | c3 | a2 | d3 | g2/2 c3 | f2/1
@@

#pratica[
  *Rotina (12 min por dia).*
  + Série de sétimas, um tom por dia: 4 min.
  + Campo harmônico em sétimas no tom do dia: 3 min.
  + Ditado de cifras: escreva dez cifras ao acaso, toque-as sem parar: 3 min.
  + {{c7d}} ou {{c7e}}: 2 min.
]
#pronto[
  - Toco qualquer dos cinco acordes, em qualquer tom, em três segundos.
  - Digo a função de Dm7 em C, em B♭ e em F.
  - Reconheço de ouvido maj7, 7 e m7.
]
#fontes[
  - Puget Sound, _Music Theory for the 21st-Century Classroom_, voicings de jazz: #link("https://musictheory.pugetsound.edu/mt21c/JazzChordVoicings.html")
  - _Open Music Theory_, unidade de jazz: #link("https://viva.pressbooks.pub/openmusictheory/chapter/jazz-voicings/")
  - MuseScore, acordes de sétima para iniciantes: #link("https://musescore.com/articles/materials/jazz-piano/jazz-piano-for-beginners")
]
