#cap("Ler música: alturas e ritmo", [Partitura é um gráfico: para cima é mais agudo, para a direita é depois. O resto são detalhes.], objetivos: (
  [ler notas nas claves de sol e de fá;],
  [contar semibreves, mínimas, semínimas, colcheias, pausas, pontos e ligaduras;],
  [ler um trecho simples a duas mãos.]))

== A pauta e as claves

A música é escrita em cinco linhas e quatro espaços. A *clave* diz que nota mora em cada um. A mão direita costuma ler em clave de *sol*; a esquerda, em clave de *fá*. Juntas, ligadas por uma chave, formam o *sistema de piano*.

@@p c2a notime=1 livre=1 bpl=1 w=1
c: Clave de sol: do dó central ao sol acima da pauta.
t: c4/4 d4 e4 f4 g4 a4 b4 c5 d5 e5 f5 g5
l: dó ré mi fá sol lá si dó ré mi fá sol
@@

@@p c2b notime=1 livre=1 bpl=1 w=1
c: Clave de fá: do sol grave ao dó central.
b: g2/4 a2 b2 c3 d3 e3 f3 g3 a3 b3 c4
lb: sol lá si dó ré mi fá sol lá si dó
@@

O dó central fica numa linha suplementar entre as duas pautas: logo abaixo da clave de sol, logo acima da clave de fá. É a mesma tecla.

Não decore vinte notas de uma vez. Decore *faróis* e leia o resto por vizinhança:

#table(columns: (1fr, 1fr),
  [Clave de sol], [Clave de fá],
  [dó central: 1ª linha suplementar abaixo], [dó central: 1ª linha suplementar acima],
  [sol: 2ª linha (a clave se enrola nela)], [fá: 4ª linha (entre os dois pontos)],
  [dó agudo: 3º espaço], [dó grave: 2º espaço])

#dica[Leia *contornos*, não nomes. De linha para espaço vizinho é passo (um dedo ao lado); de linha para linha é salto de terça (pula um dedo). Um leitor fluente nomeia a primeira nota e depois só mede distâncias.]

@@p c2c bpl=4 notime=0
c: Só passos e saltos de terça. Nomeie apenas a primeira nota de cada compasso.
t: c4/4 e4 g4 e4 | d4 f4 e4 c4 | e4 g4 f4 d4 | c4/1
@@

@@p c2d bpl=4
c: O mesmo na clave de fá.
b: g3/4 e3 c3 e3 | f3 d3 e3 g3 | e3 c3 d3 b2 | c3/1
@@

== Sustenidos, bemóis e bequadros

Um *acidente* antes da nota vale até o fim do compasso, só naquela altura: ♯ sobe um semitom, ♭ desce um semitom, ♮ cancela. Quando os mesmos acidentes valem a música toda, vão para o começo da pauta: é a *armadura de clave*.

@@p c2e bpl=2 w=.8
c: No primeiro compasso, o segundo fá também é sustenido. Na barra seguinte o efeito termina.
t: f4/4 f#4 g4 f#4 | f4 e4 eb4 d4
@@

== Quanto dura cada nota

#table(columns: (1fr, 1fr, 1fr, 1fr, 1fr),
  [Figura], [semibreve], [mínima], [semínima], [colcheia],
  [Tempos em 4/4], [4], [2], [1], [½])

A *fórmula de compasso* aparece no início: em 4/4, cada compasso tem quatro tempos de semínima. Conte em voz alta "1, 2, 3, 4". Nas colcheias, encaixe "e" no meio: "1 e 2 e 3 e 4 e".

@@p c2f bpl=4
c: Cada compasso soma quatro tempos. Bata palmas contando em voz alta.
t: g4/1 | g4/2 g4 | g4/4 g4 g4 g4 | g4/8 g4 g4 g4 g4 g4 g4 g4
l: 1 1 3 1 2 3 4 1 e 2 e 3 e 4 e
@@

*Pausas* são silêncio contado, com as mesmas durações. *Ponto* acrescenta metade do valor: mínima pontuada vale 3 tempos, semínima pontuada vale 1½. *Ligadura* entre duas notas iguais soma os valores: toque só a primeira.

@@p c2g bpl=4
c: Pausas, pontos e ligadura. As pausas também se contam.
t: g4/4 r g4 r | g4/2. g4/4 | g4/4. g4/8 g4/2~ | g4/4 r g4/2
l: 1 3 1 4 1 2e 3 3
@@

O jazz adora notas *fora do tempo*, nos "e". Comece já:

@@p c2h bpl=4
c: Síncopes. O pé marca 1, 2, 3, 4; a mão cai entre as batidas.
t: r/8 g4 r g4 r g4 r g4 | g4/4. g4/8~ g4/2 | r/4 g4/8 g4 r g4/4 g4/8 | g4/8 g4/4 g4/8~ g4/2
@@

#erro[Bater o pé nas notas em vez de batê-lo no tempo. O pé é o baterista: não muda nunca, mesmo quando a mão está em silêncio. Se o pé acompanha a síncope, volte e fale a contagem.]

== A primeira leitura a duas mãos

Leia na vertical: o que está alinhado soa junto. Antes de tocar, siga este ritual de 30 segundos, que serve para qualquer partitura do resto da sua vida:

+ Qual a armadura e a fórmula de compasso?
+ Qual a nota mais rápida? O andamento é decidido por ela.
+ Onde as mãos mudam de posição?
+ Tem algum trecho repetido?

@@p c2i bpl=4
c: Estudo de leitura nº 1. A esquerda toca notas longas.
t: e4/4 d4 c4 d4 | e4 e4 e4/2 | d4/4 d4 d4/2 | e4/4 g4 g4/2 | e4/4 d4 c4 d4 | e4 e4 e4 e4 | d4 d4 e4 d4 | c4/1
b: c3/1 | c3 | g3 | c3 | c3 | c3 | g3 | c3
@@

@@p c2j bpl=4
c: Estudo de leitura nº 2. As mãos conversam: quando uma segura, a outra anda.
t: g4/2 e4/4 f4 | g4/1 | a4/4 g4 f4 e4 | d4/1 | e4/2 g4 | f4/4 e4 d4/2 | c4/4 e4 d4 b3 | c4/1
b: c3/1 | e3/4 f3 g3 e3 | f3/1 | g3/4 f3 e3 d3 | c3/1 | f3/2 g3 | e3/2 g3 | c3/1
@@

@@p c2k bpl=4 meter=3/4
c: Estudo de leitura nº 3, em compasso ternário (3/4): três tempos por compasso.
t: e4/4 g4 g4 | f4 a4 a4 | g4 f4 e4 | d4/2. | e4/4 g4 g4 | f4 a4 g4 | f4 e4 d4 | c4/2.
b: c3/2. | f3 | c3 | g3 | c3 | f3 | g3 | c3
@@

== Outros sinais que você vai encontrar

- *Barra dupla com dois pontos* (_ritornello_): repita o trecho entre os sinais.
- *Casas 1 e 2*: na primeira vez toque a casa 1; na repetição, pule para a 2.
- *D.C. al Fine*: volte ao começo e pare em "Fine". *D.S. al Coda*: volte ao sinal e, ao chegar em "To Coda", salte para a coda.
- *Staccato* (ponto na nota): curta. *Acento* (>): mais forte. *Tenuto* (traço): valor inteiro. *Marcato* (∧): forte e curta, muito usado no swing.
- *Tercina* (3): três notas no espaço de duas. Fundamental para o swing.

@@p c2l bpl=4
c: Semínimas, colcheias e tercinas. Diga "1 e 2 e", depois "1-ta-ta 2-ta-ta", sem mudar o pulso.
t: g4/4 g4 g4 g4 | g4/8 g4 g4 g4 g4 g4 g4 g4 | { g4 g4 g4 } { g4 g4 g4 } { g4 g4 g4 } { g4 g4 g4 } | g4/1
@@

#pratica[
  *Rotina das semanas 3 e 4 (25 min).*
  + Aquecimento, {{c1c}}: 2 min.
  + Ritmo: bater palmas em {{c2f}} a {{c2h}} com metrônomo a 60: 5 min.
  + Ler em voz alta uma linha de cada clave: 3 min.
  + Estudos 1, 2 e 3: cada mão, depois juntas, a 50 bpm: 10 min.
  + *Leitura nova*: qualquer música infantil ou de método, uma vez só, sem voltar: 5 min.
]
#pronto[
  - Nomeio qualquer nota da pauta em até dois segundos.
  - Bato o {{c2h}} com o pé firme.
  - Toco o Estudo nº 2 a 60 bpm sem parar.
]
#fontes[
  - _Open Music Theory_ (livro-texto aberto, em inglês), unidade de fundamentos: #link("https://viva.pressbooks.pub/openmusictheory/")
  - Bohumil Med, _Teoria da Música_ (Musimed): a referência brasileira de consulta.
  - Qualquer método de piano para adultos serve de leitura diária complementar; o que importa é ser fácil e novo.
]
