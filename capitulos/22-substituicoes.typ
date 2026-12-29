#parte(4, "Harmonia avançada e estilos", [Substituições, tensões, blocos, quartas, compassos brasileiros e baladas. Menos regras, mais escolhas.])
#cap("Substituições", [Trocar um acorde é como trocar uma palavra: o sentido fica, o tom muda.], objetivos: (
  [usar dominantes secundárias e o ii que as precede;],
  [aplicar a substituição por trítono com naturalidade;],
  [ligar acordes com diminutos e empréstimos do menor.]))

== Dominantes secundárias

Qualquer acorde da tonalidade pode ganhar o *seu próprio V7*. Em dó: A7 empurra para Dm7, B7 para Em7, C7 para F, D7 para G7, E7 para Am7. Lê-se "V de ii" (V7/ii), e assim por diante.

@@p c22a bpl=4 key=C h="Cmaj7 | Am7 | Dm7 | G7 | Cmaj7 | A7 | Dm7 | G7"
c: A mesma volta sem e com dominante secundária. A diferença é uma nota: dó vira dó♯.
t: b3+e4+g4/1 | c4+e4+g4 | c4+f4+a4 | b3+f4+a4 | b3+e4+g4 | c#4+e4+g4 | c4+f4+a4 | b3+f4+a4
b: c3/1 | a2 | d3 | g2 | c3 | a2 | d3 | g2
@@

O passo seguinte: antes do V, ponha o *seu ii*. A7 vira Em7♭5–A7, porque resolve em acorde menor. É assim que o blues básico virou o blues de Parker:

#table(columns: (auto, 1fr, 1fr, 1fr, 1fr),
  [Comp.], [1], [2], [3], [4],
  [Básico], [F7], [F7], [F7], [F7],
  [Parker], [Fmaj7], [Em7♭5 A7], [Dm7 G7], [Cm7 F7])

@@p c22b bpl=4 key=F tempo="Swing" h="Fmaj7 | Em7b5 A7(b9) | Dm7 G7 | Cm7 F7 | Bb7 | Bbm7 Eb7 | Am7 | Abm7 Db7 | Gm7 | C7 | Fmaj7 Dm7 | Gm7 C7"
c: _Bird blues_: a forma de 12 compassos com ii–Vs descendo por tom.
t: a3+c4+e4+g4/1 | g3+bb3+d4/2 g3+bb3+c#4 | f3+a3+c4+e4 f3+a3+b3+e4 | eb3+g3+bb3+d4 eb3+g3+a3+d4 | d4+g4+ab4+c5/1 | db4+f4+ab4+c5/2 db4+f4+g4+c5 | c4+e4+g4+b4/1 | cb4+eb4+gb4+bb4/2 cb4+eb4+f4+bb4 | bb3+d4+f4+a4/1 | bb3+d4+e4+a4 | a3+c4+e4+g4/2 a3+c4+e4+f4 | bb3+d4+f4+a4 bb3+d4+e4+a4
b: f2/1 | e2/2 a2 | d3 g2 | c3 f2 | bb2/1 | bb2/2 eb3 | a2/1 | ab2/2 db3 | g2/1 | c3 | f2/2 d3 | g2 c3
@@

== Trítono: o truque favorito

O trítono de G7 é si–fá. Que outro dominante tem as mesmas duas notas? *D♭7*: fá–dó♭ (= si). A 3ª de um é a ♭7 do outro. Portanto os dois podem trocar de lugar, e as fundamentais ficam exatamente a um trítono de distância.

#tecs(
  teclado("G3:1 B3:3 F4:b7", de: "F3", ate: "F4", lar: 6.6mm, alt: 21mm, legenda: [G7: si é a 3ª, fá é a ♭7]),
  teclado("Db3:1 F3:3 B3:b7", de: "C3", ate: "B3", lar: 6.6mm, alt: 21mm, legenda: [D♭7: fá é a 3ª, si (dó♭) é a ♭7]))

@@p c22c bpl=3 key=C h="Dm7 | G7 | Cmaj7 | Dm7 | Db7 | Cmaj7"
c: Com a troca, o baixo desce por semitom: ré, ré♭, dó. As vozes de cima quase não mudam.
t: f4+c5/1 | f4+b4 | e4+b4 | f4+c5 | f4+cb5 | e4+b4
b: d3/1 | g2 | c3 | d3 | db3 | c3
@@

*Atalho valioso:* o rootless de D♭7 (fá lá♭... ou fá si♭ dó♭ mi♭) é um G7 alterado. Quem sabe dominantes rootless já sabe dominantes alteradas: basta tocar as do *outro lado* do ciclo.

@@g linha c22d "ii–subV–I nos 12 tons." "Dm7 | Db7 | Cmaj7 | %" "f4+a4+c5+e5/1 | f4+bb4+cb5+eb5 | e4+g4+b4+d5 | e4+g4+b4+d5/2 r" "d3/1 | db3 | c3 | c3/2 r" "" 1 0 "58,82" "36,56"

#dica[Cheque a melodia antes de trocar. A substituição funciona se a nota da melodia for boa *nos dois* dominantes. Sobre G7: si, fá, ré♭, lá♭, mi♭ e si♭ passam bem para D♭7. Ré, sol e lá viram ♭9, ♯11 e ♭13 — possível, mas ouça antes.]

== Diminutos de passagem

O diminuto liga dois acordes vizinhos por semitom. É um V7(♭9) disfarçado: C♯°7 é A7(♭9) sem fundamental, e por isso leva a Dm7.

@@p c22e bpl=4 key=C h="Cmaj7 C#dim7 | Dm7 D#dim7 | Em7 A7 | Dm7 G7"
c: Diminutos ascendentes entre I, ii e iii.
t: e4+g4+b4/2 e4+g4+bb4 | f4+a4+c5 f#4+a4+c5 | g4+b4+d5 g4+b4+c#5 | f4+a4+c5 f4+a4+b4
b: c3/2 c#3 | d3 d#3 | e3 a2 | d3 g2
@@

Também desce: Em7 – E♭°7 – Dm7, som de samba-canção e de Jobim.

@@p c22f bpl=4 key=C h="Em7 | Ebdim7 | Dm7 | G7"
c: O diminuto descendente, comum na bossa nova.
t: d4+g4+b4/1 | c4+gb4+a4 | c4+f4+a4 | b3+f4+a4
b: e3/1 | eb3 | d3 | g2
@@

== Empréstimo do menor

Em dó maior, você pode pegar acordes de dó *menor*. Os mais usados:

- *Fm7 ou Fm6* no lugar ou depois de F: a "4ª menor", nostalgia instantânea.
- *B♭7* resolvendo em C: a _backdoor_, entrada pelos fundos. Fm7–B♭7–Cmaj7.
- *A♭maj7* (o ♭VI) no lugar do I, para adiar um final.

Vizinho desses, mas de outra família, é o *D♭maj7* (♭II) antes do acorde final. Ele não pertence a dó menor, onde o ré é natural: vem do modo *frígio*, e a harmonia clássica o chama de _napolitano_.

@@p c22g bpl=4 key=C h="Fmaj7 | Fm7 Bb7 | Em7 A7(b9) | Dm7 G7 | Cmaj7 | Abmaj7 | Dbmaj7 | Cmaj7" tempo="Swing lento"
c: Oito compassos com empréstimos: a queda fá maior–fá menor, o A♭maj7 emprestado de dó menor e, por fim, o ♭II (D♭maj7).
t: a4/4 c5 e5/2 | eb5/4. d5/8 c5/4 ab4 | b4/2 bb4/4 a4 | a4/4. g4/8 f4/4 d4 | e4/2. g4/4 | c5/4. bb4/8 g4/4 eb4 | f4/2. ab4/4 | g4/1
b: f3+a3+c4+e4/1 | f3+ab3+c4/2 d3+ab3+c4 | d3+g3+b3 c#3+g3+bb3 | c3+f3+a3 b2+f3+a3 | c3+e3+b3/1 | ab2+g3+c4w | db3+f3+c4 | c3+e3+b3
@@

== Ciclos de terças: uma espiada

Em 1959–60, John Coltrane gravou "Giant Steps": três centros tonais separados por terças maiores (em si, sol e mi♭), cada um precedido do seu V7. É assunto para depois do livro, mas toque uma vez para ouvir o desenho:

@@p c22h bpl=4 key=C h="Cmaj7 Eb7 | Abmaj7 B7 | Emaj7 G7 | Cmaj7"
c: Ciclo de terças maiores: dó, lá♭, mi, dó.
t: b4+e5+g5/2 db5+g5+bb5 | c5+eb5+g5 d#5+a5+b5 | d#5+g#5+b5 d5+f5+b5 | e5+g5+b5/1
b: c3/2 eb3 | ab2 b2 | e3 g2 | c3/1
@@

== Um roteiro para rearmonizar

+ Marque o que é *alvo* (onde a harmonia repousa) e o que é *caminho*.
+ Mexa só no caminho.
+ Antes de cada alvo, tente: V7, depois ii–V, depois subV, depois ii do subV.
+ Confira cada nota longa da melodia contra o acorde novo.
+ Grave. Volte no dia seguinte e apague metade.

@@p c22i bpl=4 key=F tempo="Swing médio, 116" h="Fmaj7 | Gm7 Gb7(b9) | Fmaj7 G7sus4 | Cm7 B7(b9) | Bbmaj7 | Bbm7 A7(b9) | Am7 Ab7(b9) | Gm7 Gb7alt"
c: "Avenida" rearmonizada. A melodia é, nota por nota, a do {{c10k}}; só mudou o caminho entre os alvos.
t: a4/4 c5/8 a4 r g4 f4/4 | bb4/8 a4 g4 f4 e4 g4 bb4/4 | a4/2 r/8 c5 d5 f5 | eb5 d5 c5 bb4 a4 c5 eb5/4 | d5/2 r/8 f5 d5 bb4 | db5 bb4 ab4 f4 g4 bb4 db5/4 | c5/8 a4 g4 e4 f#4 a4 c5/4 | bb4/8 a4 g4 f4 e4 d4 c4/4
b: f2+e3/1 | g2+f3/2 gb2+e3 | f2+e3 g2+f3 | c3+bb3 b2+a3 | bb2+a3/1 | bb2+ab3/2 a2+g3 | a2+g3 ab2+gb3 | g2+f3 gb2+e3
@@

Compare com o original: C7, F7, E♭7 e D7 viraram os seus trítonos (G♭7, B7, A7 e A♭7), e o baixo passou a andar por semitom. O G7sus4 do compasso 3 é o V de Cm7. Confira as notas da melodia contra os acordes novos: sobre G♭7, mi é a ♭7, sol a ♭9 e si♭ a 3ª. Por isso funciona.

#pratica[
  *Rotina dos meses 14 e 15 (12 min).*
  + {{c22d}}, tom do dia: 4 min.
  + Blues de Parker em fá, só harmonia: 4 min.
  + Pegar quatro compassos de um standard e escrever duas versões: 4 min.
]
#pronto[
  - Digo o trítono substituto de qualquer dominante em dois segundos.
  - Explico por que C♯°7 leva a Dm7.
  - Rearmonizei oito compassos e a melodia continuou soando bem.
]
#fontes[
  - Wikipedia, _Tritone substitution_: #link("https://en.wikipedia.org/wiki/Tritone_substitution")
  - _Open Music Theory_, _Embellishing Chords_ e _Substitutions_, na unidade de jazz: #link("https://viva.pressbooks.pub/openmusictheory/")
  - Piano With Jonny, o blues de Charlie Parker: #link("https://pianowithjonny.com/piano-lessons/bird-blues-charlie-parkers-reharm-of-the-12-bar-blues/")
  - Yamaha, rearmonização com diminutos: #link("https://hub.yamaha.com/keyboardist-reharmonizing-songs-part-1")
]
