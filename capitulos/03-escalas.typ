#cap("Escalas maiores e o ciclo das quintas", [A escala maior é a régua. Todo acorde e toda escala do livro são medidos a partir dela.], objetivos: (
  [montar a escala maior a partir de qualquer nota;],
  [tocar escalas com o dedilhado padrão;],
  [usar o ciclo das quintas como mapa de estudo.]))

== A receita

Toda escala maior segue o mesmo desenho de distâncias (T = tom, S = semitom):

#align(center, text(font: sans, size: 12pt, weight: 600)[T – T – S – T – T – T – S])

A partir do dó, a receita cai toda nas brancas. A partir do sol, a sétima nota precisa ser *fá♯* para respeitar o T–S final. É só isso que uma armadura de clave é: o registro dos ajustes necessários para manter a receita.

#tecs(
  teclado("C4:1 D4:2 E4:3 F4:4 G4:5 A4:6 B4:7 C5:1", de: "C4", ate: "E5", lar: 6.4mm, legenda: [Dó maior]),
  teclado("G3:1 A3:2 B3:3 C4:4 D4:5 E4:6 Gb4:7 G4:1", de: "F3", ate: "B4", lar: 6.4mm, legenda: [Sol maior: o 7 é fá♯]))

Os *graus* de 1 a 7 são o vocabulário do livro inteiro. "♭3" quer dizer a terceira nota da escala maior, abaixada um semitom. Quando lermos "1 ♭3 5 ♭7", você só precisa saber a escala maior daquela fundamental.

== O ciclo das quintas

Subindo de quinta em quinta (dó, sol, ré...) ganha-se um sustenido por vez. Descendo de quinta em quinta (dó, fá, si♭...) ganha-se um bemol.

#align(center, block(breakable: false, {
  let ts = ("C", "G", "D", "A", "E", "B", "G♭ / F♯", "D♭", "A♭", "E♭", "B♭", "F")
  let ac = ("0", "1♯", "2♯", "3♯", "4♯", "5♯", "6♭ / 6♯", "5♭", "4♭", "3♭", "2♭", "1♭")
  box(width: 84mm, height: 84mm, {
    place(center + horizon, circle(radius: 40mm, stroke: 1pt + azul, fill: claro))
    place(center + horizon, circle(radius: 22mm, stroke: 0.6pt + azul, fill: white))
    for i in range(12) {
      let a = i * 30deg - 90deg
      place(center + horizon, dx: 33mm * calc.cos(a), dy: 33mm * calc.sin(a), text(font: titulo-f, weight: 700, size: if i == 6 { 11pt } else { 16pt }, fill: azul, ts.at(i)))
      place(center + horizon, dx: 25mm * calc.cos(a), dy: 25mm * calc.sin(a), text(font: sans, size: 7pt, fill: cobre, ac.at(i)))
    }
    place(center + horizon, text(font: sans, size: 8.5pt, align(center)[jazz anda\ no sentido\ anti-horário]))
  })
}))

O sentido *anti-horário* (C, F, B♭, E♭, A♭, D♭, G♭, B, E, A, D, G) é o mais importante para nós. A maioria dos acordes do jazz anda assim: G7 vai para C, C7 vai para F. Quando o livro disser "nos 12 tons", use *essa ordem*. Decore-a como quem decora um telefone.

#pratica[*Recitar o ciclo (1 min por dia).* Diga C–F–B♭–E♭–A♭–D♭–G♭–B–E–A–D–G em voz alta, no banho ou no ônibus, até sair sem pensar. Depois comece de qualquer ponto.]

== Dedilhado: a passagem do polegar

Sete notas, cinco dedos. A solução é dividir a escala em um grupo de *três* e um de *quatro*, passando o polegar por baixo da mão. Regras que valem quase sempre:

- o polegar toca *teclas brancas*;
- o dedo 4 aparece *uma vez* por oitava, sempre na mesma nota;
- a mão desliza de lado, sem girar o cotovelo.

@@p c3a bpl=2 key=C
c: Dó maior, uma oitava, mãos separadas. Observe onde o polegar passa (m.d.: depois do 3; m.e.: o dedo 3 passa por cima do polegar).
t: c4/4-1 d4-2 e4-3 f4-1 | g4-2 a4-3 b4-4 c5-5 | c5 b4 a4 g4 | f4 e4 d4 c4
b: c3/4-5 d3-4 e3-3 f3-2 | g3-1 a3-3 b3-2 c4-1 | c4 b3 a3 g3 | f3 e3 d3 c3
@@

#erro[Correr. Escala rápida e irregular ensina irregularidade. A velocidade certa é aquela em que *nenhuma* nota sai diferente das outras. Suba o metrônomo de 4 em 4 bpm, só depois de três repetições limpas.]

== As doze escalas

Aprenda *uma por semana* na rotina, começando por esta ordem: C, G, F, D, B♭, A, E♭, E, A♭, D♭, G♭, B. As primeiras seis cobrem boa parte do repertório; as outras vêm com o tempo. Não espere dominar as doze para seguir o livro.

@@g escalas_maiores 1
@@g escalas_maiores 2
@@g escalas_maiores 3

== Três maneiras de estudar a mesma escala

Repetir igual cansa e rende pouco. Varie:

@@p c3b bpl=2
c: Em terças quebradas: a escala vira melodia.
t: c4/8 e4 d4 f4 e4 g4 f4 a4 | g4 b4 a4 c5 b4 d5 c5/4 | c5/8 a4 b4 g4 a4 f4 g4 e4 | f4 d4 e4 c4 d4 b3 c4/4
@@

@@p c3c bpl=4
c: Em ritmos diferentes, com acento nos "e". Isto já é treino de swing.
t: c4/8 d4> e4 f4> g4 a4> b4 c5> | d5 c5> b4 a4> g4 f4> e4 d4> | c4/4 r/8 g4/8> r/4 c5/4> | r/8 g4> r/4 c4/2
@@

@@p c3d bpl=4
c: Em grupos de quatro a partir de cada grau (sequência).
t: c4/8 d4 e4 f4 d4 e4 f4 g4 | e4 f4 g4 a4 f4 g4 a4 b4 | g4 a4 b4 c5 a4 b4 c5 d5 | c5/1
@@

== Relativa menor

Toda escala maior tem uma irmã menor com as mesmas notas, que começa no *sexto grau*. A relativa de dó maior é lá menor. É por isso que as armaduras servem a dois tons. O jazz usa várias escalas menores (capítulos 11 e 15); por ora guarde só o parentesco:

#table(columns: (auto, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr), inset: 4pt,
  [Maior], [C], [F], [B♭], [E♭], [A♭], [D♭], [G♭], [B], [E], [A], [D], [G],
  [Menor], [Am], [Dm], [Gm], [Cm], [Fm], [B♭m], [E♭m], [G♯m], [C♯m], [F♯m], [Bm], [Em])

#pratica[
  *Rotina de escalas (8 min por dia neste capítulo; depois, 5 min como aquecimento).*
  + Escala da semana, mãos separadas: 2 min.
  + Mãos juntas, uma oitava, depois duas: 3 min.
  + Uma variação (terças, acento ou sequência): 2 min.
  + Uma escala já aprendida, sorteada: 1 min.
]
#pronto[
  - Recito o ciclo das quintas anti-horário em menos de dez segundos.
  - Toco C, G, F e B♭ em uma oitava, mãos juntas, a 60 bpm em semínimas.
  - Digo o 3º, o 5º e o 7º graus de dó, fá e si♭ sem contar nos dedos.
]
#fontes[
  - Indiana University, proficiência de piano para alunos de jazz (mostra até onde as escalas levam): #link("https://intranet.music.indiana.edu/departments/academic/jazz/Jazz%20Piano%20Proficiency%20for%20Pianists.html")
  - Hanon, _O Pianista Virtuoso_: use poucos exercícios, lentos e com swing. Não é obrigatório.
]
