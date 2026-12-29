# Exercícios do Zywny para o "Piano Jazz do Zero"

Que exercícios o Zywny precisa ter para **treinar** e **testar** as habilidades deste método. Cada descrição diz o que o aluno faz, o que o app sorteia, a regra de acerto, os níveis, a prova e o retorno.

Base usada: os 30 capítulos e os apêndices; e, no Zywny, `docs/licoes/formato-v1.md`, os planos EX00–EX24 e o código do `zywny-aprendizado` e do `zywny-comum`, como estavam em 29/12/2026.

## 1. Resumo

- São **40 exercícios**: 6 já cabem no Zywny de hoje, 23 pedem extensão de um tipo que existe e 11 são novos.
- Antes deles há **6 correções de base** (seção 3). As duas primeiras são urgentes: hoje o app marca como atrasado, ou como nota perdida, quem toca a melodia com swing; e o molde rootless cobra 9ª e 13ª naturais mesmo quando a cifra pede ♭9 e ♭13.
- O método tem **85 critérios** em "Pronto para seguir?". A seção 6 liga cada um a um exercício e diz se o app mede tudo, só uma parte ou nada.
- A **seção 8** traz as 22 adaptações do Zywny: arquivo, mudança, critério de aceite e que exercício depende de cada uma.
- Os números marcados com **(c)** são propostas minhas, a calibrar com gente tocando. Os outros vêm do método ou do Zywny atual.

## 2. Convenções

**Situação.** *Já dá*: basta escrever o exercício ou a trilha. *Estender*: falta chave, modo ou medidor num tipo que existe. *Novo*: não há tipo que sirva.

**Janelas de tempo.** As do Zywny: até 75 ms é certo; de 75 a 150 ms é cedo ou tarde; além disso a nota faltou. Ataques a menos de 60 ms formam um acorde.

**Níveis.** Os do Zywny: subníveis a–d, três rodadas limpas para subir, e o **d é a prova**. Quando não digo outra coisa, a escada varia nesta ordem: menos ajuda na tela → mais tons → mais andamento.

**Os 12 tons.** Na ordem do método: C F B♭ E♭ A♭ D♭ G♭ B E A D G.

**Prova a frio.** O capítulo 30 pede "teste sem aquecer". Vale como prova só a **primeira tentativa do dia** naquele exercício. As seguintes são treino.

**O que o app não ouve.** Só chegam nota, força, soltura e pedal. Voz, postura, olhar e dedo usado não chegam. Onde o método pede isso, o exercício diz "autoavaliação" e **não aprova sozinho**.

**Material do método.** Cite as partituras pelo `id` (`c10k`), nunca pela referência (`Ex. 10.11`), que muda quando entra um exemplo novo. O MusicXML está em `texto/musicxml/`; os dados, em `build/site/lista.json`.

## 3. Correções de base, antes dos exercícios

### B1. Swing na melodia escrita

**Problema.** O swing do exercício hoje desloca os acordes, mas não a melodia. O `MelodyJudge` do `play-lead-sheet` compara cada nota com a posição escrita, reta. No `play-score`, o swing só aparece como medidor. Com swing de tercina, a segunda colcheia chega 10.000 ÷ bpm milissegundos depois da posição reta:

| Andamento | Atraso | O que o app diz |
| --- | --- | --- |
| 60 | 167 ms | nota perdida |
| 80 | 125 ms | tarde |
| 116 | 86 ms | tarde |
| 160 | 63 ms | certo |

São 347 partituras do método com swing. Quem toca bem é reprovado.

**O que fazer.** Aplicar o deslocamento a toda colcheia de contratempo escrita, no alvo do juiz, no som e no cursor. A partitura continua reta. Tercinas e semicolcheias escritas não mudam. **Decidido em 29/12/2026** (ver 8.1).

**Quanto deslocar.** Não fixar em 67. O capítulo 6 ensina que a razão cai com o andamento. Proposta **(c)**: 67% até 90 bpm, descendo em linha reta até 58% em 200 bpm. Aceitar como swing uma mediana de até 6 pontos para cada lado, sem passar abaixo de 54. O MusicXML declara 2:1 fixo; não use esse valor para corrigir.

### B2. Voicings com tensões e com a ordem das vozes

**Problema.** Rodei os moldes do `zywny_music` com os acordes do método:

| Acorde | O método toca | O Zywny hoje |
| --- | --- | --- |
| `G7alt`, `G7(b9)` rootless | ♭7 ♭9 3 ♭13 | cobra 9 e 13 naturais; recusa o do método |
| `Dm7b5` rootless | ♭3 ♭5 ♭7 1 | cobra só três notas; com a fundamental, recusa |
| `Dm7` "So What" | mi lá ré sol si | cobra ré sol dó fá lá; recusa o do método |
| `Dm7` a duas mãos | 1 · ♭3 ♭7 9 | nenhum molde |
| Rootless A e B | dois moldes | o mesmo conjunto; só a nota do baixo separa os dois |
| `C6` fechado e em drop 2 | dois moldes | não distingue: aceita um pelo outro |

**O que fazer.**
1. A tensão escrita na cifra substitui a natural: ♭9 ou ♯9 no lugar da 9; ♭13 no lugar da 13; `alt` = ♭9 e ♭13.
2. O juiz confere a **ordem das vozes**, de baixo para cima, e não só o conjunto.
3. Aceitar uma lista de graus no exercício: `voicing: [b7, b9, 3, b13]`.
4. Criar os moldes: `two-hand-a` (1 · 3 7 9; no dominante 1 · ♭7 3 13), `two-hand-b` (as notas-guia trocadas), `rootless-3` (3, 7 e uma cor), `so-what-9` (9 5 1 11 13) e `sixth-dim` com a sua versão em drop 2.

### B3. Metrônomo do jazz

Hoje o clique soa em todos os tempos, com acento no 1. Faltam três modos:

- `click: 2-4`: só nos tempos 2 e 4. A contagem inicial é falada ou clicada inteira, para o aluno saber onde está o 1.
- `click: {on: 4, off: 4}`: some por N compassos e volta.
- `click: farol`: só no começo de cada grupo (o 1 e o 4 em 5/4; o 1, o 3 e o 5 em 7/4 agrupado em 2+2+3).

### B4. Compassos 5/4 e 7/4

O formato só aceita 4/4, 3/4, 2/4, 6/8 e C. Incluir 5/4 (3+2) e 7/4 (2+2+3), com o agrupamento escrito no exercício, e um estilo de base `swing-5`. Material: `c26l`, `c26m`, `c26n`, `s_fx_fm`.

### B5. O método como biblioteca

- **Frases.** O `echo` só aceita os licks da casa, em graus da escala. Ele precisa ler um trecho de partitura: `source: {score: c10h, bars: 1-2}`.
- **Grades.** Ler as cifras do MusicXML, para que "Avenida" (`c10k`) sirva de grade em qualquer exercício.
- **Escalas que faltam:** blues maior, bebop maior, bebop dórica, lócria ♮2 e sexta diminuta maior e menor.
- **Turnarounds que faltam:** diminuto e Tadd Dameron.
- **Cuidados.** 15 partituras têm ritornello; 111 não têm fórmula de compasso (são tabelas de acordes ou notas soltas, não servem para tocar no tempo); `c6d`, `c19a`, `c19b`, `c26d`, `c26g` e `c26j` tratam de ritmo, então a altura não deve ser cobrada nelas.

### B6. Ficha de prova por critério

Cada critério do método vira um registro com quatro estados: *não tentado*, *treinando*, *provado a frio* (com data) e *autoavaliado*. Um critério provado volta para revisão depois de 30 dias **(c)**. Isso atende ao rodízio do capítulo 30, que nos meses 22 a 24 manda retomar um "Pronto para seguir?" antigo.

## 4. Os exercícios

### Grupo 1 — Teclado, leitura e teoria rápida

#### J01. Ache a tecla
- **Treina:** cap. 1, geografia do teclado. **Tipo:** `find-key`. **Situação:** já dá.
- **O aluno** vê o nome de uma nota e toca. Na variante "todas as oitavas", toca aquela nota em todo o teclado.
- **Sorteio:** brancas; depois pretas (com ♯ e ♭); nunca a mesma nota duas vezes seguidas.
- **Acerto:** a primeira tecla é a certa. O app registra o tempo de cada resposta.
- **Níveis:** a) brancas, 5 s; b) brancas, 2 s; c) as 12, 2 s; d) as 12, **1 s**, 20 notas, 95% **(c)**.
- **Prova da variante:** todas as oitavas em 5 s.
- **Retorno:** as três notas mais lentas, com o tempo.

#### J02. Som igual
- **Treina:** cap. 1, controle do toque. **Tipo:** `play-score` com o medidor `evenness`. **Situação:** estender (volume pedido).
- **O aluno** toca `c1a`, `c1b`, `c1c` e `c1d` quatro vezes: muito fraco, fraco, médio e forte.
- **Acerto:** notas certas; `evenness` de até 8 de força **(c)**; cada volta com mediana pelo menos 12 acima da anterior, o mesmo passo que o medidor de dinâmica já usa.
- **Níveis:** a) mãos separadas, um volume; b) separadas, quatro volumes; c) juntas em `c1c`; d) `c1d`, quatro volumes, sem parar.
- **Retorno:** um traço com a força de cada nota; destaca a que saltou.
- **Autoavaliação:** tensão no ombro e no punho, com a pergunta ao fim de 20 minutos.

#### J03. Leia e toque
- **Treina:** cap. 2 e Apêndice D. **Tipos:** `name-note`, `rhythm`, `play-score`. **Situação:** já dá.
- **Três partes:** nomear notas nas duas claves; bater ritmos (`c2f`, `c2g`, `c2h`, `c2l`); tocar os estudos `c2i`, `c2j`, `c2k` e as leituras `l13` a `l104`, uma por dia, **uma vez só**.
- **Prova:** nota em até **2 s**, 20 notas, 95% **(c)**; `c2h` inteiro com 90%; `c2j` a **60 bpm** em tempo real, sem parar.
- **Retorno:** separa erro de altura de erro de ritmo; diz qual dos dois domina.

#### J04. Relâmpago de teoria
- **Treina:** caps. 3, 4, 7, 10, 14, 15, 22 e 23. **Tipo:** `theory-quiz`. **Situação:** estender (tópicos novos).
- **O aluno** vê a pergunta e responde **no teclado** sempre que a resposta for nota ou acorde; na tela, quando for nome.
- **Tópicos e limites:**

| Tópico | Pergunta de exemplo | Limite | Existe? |
| --- | --- | --- | --- |
| Ciclo das quintas | "Toque o ciclo a partir de dó, descendo por quintas" (12 notas) | 10 s no total | não, só o próximo passo |
| Grau da escala | "3º grau de si♭" | 3 s **(c)** | sim |
| ii e V | "ii e V de sol" | 5 s | sim |
| Função | "Dm7 em si♭ é…" | 5 s **(c)** | sim |
| Qual nota do voicing | "Neste rootless de Gm7, toque a 3ª" | 3 s **(c)** | não |
| Escala do acorde | os **onze** casos da tabela do cap. 15 | 5 s **(c)** | não |
| Atalho da melódica | "G7alt = que menor melódica?" → lá♭ | 5 s **(c)** | não |
| Trítono | "Substituto de E♭7" → A7 | **2 s** | não |
| Dominante secundária | "V de iii em dó" → B7 | 5 s **(c)** | não |
| Diminuto disfarçado | "C♯°7 é que dominante com ♭9?" → A7 | 5 s **(c)** | não |
| Tríade superior | "Sobre F7, que tríade dá ♯11 e 13?" → sol maior | 5 s **(c)** | não |
| Pentatônica por acorde | "5º do ii em fá" → ré menor | 5 s **(c)** | não |

- **Acerto:** aceitar a nota certa em qualquer oitava. Em nomes, aceitar o enarmônico só quando o método o aceita (ver a dica do cap. 11).
- **Prova:** 24 perguntas de um tópico, 90% dentro do limite **(c)**.
- **Retorno:** a regra em uma frase, com o acorde soando. Para o diminuto: "C♯°7 é A7(♭9) sem fundamental".

#### J05. Escalas com destino
- **Treina:** caps. 3, 11, 12, 15, 16 e 18; Apêndices B e J. **Tipo:** `play-pattern`. **Situação:** estender.
- **O aluno** toca a escala do dia no tom do dia. Material: `s_esc_*`, `s_c12d_*`, `s_c12f_*`, `s_c16b_*`, `s_c18b_*`, `s_esmh_*`, `s_esmm_*`, `s_arp_*`, `s_ard_*`.
- **Extensão 1, começo livre:** o app diz "desça a bebop de sol a partir da 3ª". Acerto: além das notas, **todo tempo cai em nota do acorde** (1 3 5 ♭7).
- **Extensão 2, "pense em outra":** a tela mostra só "G7alt"; o aluno toca lá♭ menor melódica a partir de sol.
- **Provas:** C, G, F e B♭, uma oitava, mãos juntas, semínimas a **60**; pentatônica menor nos 12 tons, sem pausa entre eles, a 80 **(c)**; bebop dominante descendo das quatro notas do acorde, em três tons sorteados, clique no 2 e 4.
- **Retorno:** no bebop, pinta os tempos em que caiu nota de fora do acorde.

### Grupo 2 — Acordes e condução

#### J06. Monte o acorde
- **Treina:** caps. 4 e 7. **Tipo:** `play-chord`. **Situação:** já dá.
- **O aluno** vê a cifra e toca. Tríades maiores, menores, diminutas e aumentadas; depois maj7, 7, m7, m7♭5 e °7.
- **Níveis:** a) uma qualidade, fundamental em tecla branca; b) uma qualidade, 12 tons; c) qualidades misturadas, com inversão livre; d) **3 s** por acorde, 24 acordes, 95% **(c)**.
- **Retorno:** qual nota faltou, pelo grau ("a 7ª desceu meio tom demais"); depois, a lista dos acordes lentos volta no treino seguinte.
- **Material:** `s_trimaior_*`, `s_trimenor_*`, `c7a`, `s_set_*`.

#### J07. A volta dos 12 tons
- **Treina:** caps. 9, 10, 11, 14, 19, 22, 23 e 24. É o exercício central do método. **Tipo:** `play-chart` com `keys`. **Situação:** estender (pede B2 e a troca automática de forma).
- **O aluno** toca uma progressão curta e segue para o próximo tom **sem parar o tempo**. A tela mostra a cifra do próximo tom dois compassos antes.
- **Sorteio:** ordem dos tons por ciclo de quintas; por tom inteiro descendo (a ordem da faixa `s_fx_fd`); sorteada.
- **Regra nova:** `forms: alternate`. No primeiro acorde o app aceita A ou B; daí em diante cobra a alternância. Mede também o movimento total das vozes entre um acorde e outro.
- **Versões:**

| Versão | Progressão | Material | Prova |
| --- | --- | --- | --- |
| Shells A e B | ii–V–I | `s_c9d_*`, `s_c9e_*` | seis tons em cada forma |
| Duas mãos | ii–V–I, ritmo Charleston | `s_c10c_*`, `c10d` | **12 tons a 80** |
| Menor | iiø–V–i | `s_c11d_*` | Cm Gm Dm Am Fm sem parar |
| Rootless | ii–V–I | `s_c14c_*`, `s_c14d_*` | **12 tons sem pausa** |
| Rootless menor | iiø–V–i | `s_c14f_*` | seis tons |
| Cinco vozes | ii–V–I | `s_c19e_*` | 12 tons |
| Trítono | ii–subV–I | `s_c22d_*` | seis tons |
| Tríades superiores | V7alt–I e V7alt–i | `s_c23c_*`, `c23g` | **seis tons, maior e menor** |
| Drop 2 | ii–V–I | `s_cdk_*`, `c24f`, `c24k` | quatro tons |

- **Acerto:** molde e ordem das vozes; ataque na janela; nenhum compasso vazio entre tons.
- **Níveis:** a) partitura visível, 60; b) só cifra, 60; c) só o nome do tom, 80; d) só "próximo", tons sorteados, 80.
- **Retorno:** tom a tom, em verde ou vermelho; "a mão pulou 7 semitons em E♭: você repetiu a forma A".

#### J08. Mão quieta
- **Treina:** cap. 4 (`c4d`), cap. 7 (`c7d`), cap. 9 (`c9i`). **Tipo:** `play-chord` com `voice-leading`. **Situação:** já dá.
- **O aluno** toca a progressão; o app só aceita sem ressalva a inversão mais próxima da anterior.
- **Acerto:** movimento de até 4 semitons somados nas tríades e até 3 nos shells **(c)**. O limite de cada passagem deve ser calculado: o menor movimento possível, mais 1.
- **Prova:** `c4d` sem partitura, duas voltas, sem erro. "Sem olhar" é autoavaliação.
- **Retorno:** um desenho das vozes, com linhas curtas em verde e saltos em vermelho.

#### J09. Quartas e acordes modais
- **Treina:** cap. 25. **Tipo:** `play-pattern`. **Situação:** estender (padrão `quartal-climb`; pede B2).
- **O aluno** sobe e desce pilhas de três notas em quartas, só com notas do modo, na esquerda (`c25b`); depois o par "So What" e vizinho (`c25a`, `s_cdm_*`).
- **Acerto:** cada pilha tem três notas do modo, a duas notas de distância entre si. Quartas aumentadas são certas quando o modo as pede.
- **Prova:** ré, mi♭, sol e dó dóricos, uma oitava, 60 bpm em mínimas **(c)**.
- **Retorno:** aponta a pilha em que a mão "corrigiu" uma quarta aumentada para justa.

#### J10. Sexta diminuta e blocos
- **Treina:** caps. 18 e 24. **Tipos:** `play-pattern` e `play-lead-sheet`. **Situação:** estender (padrão `sixth-diminished`; estilos `locked-hands` e `drop-2-melody`, já previstos no EX17).
- **Etapa 1:** a escala em blocos, fechada (`c24a`) e em drop 2 (`c24d`, `c24i`, `s_c24e_*`, `s_c24j_*`).
- **Etapa 2:** a tela mostra só uma melodia de quatro compassos com cifra; o aluno põe os blocos. Regra: nota do acorde recebe o acorde de sexta; nota de passagem recebe o diminuto. As trocas do cap. 24 valem (Dm7 = F6; G7 = Dm6; G7alt = A♭m6).
- **Etapa 3:** oito compassos de blocos dentro de um blues, à maneira de Red Garland (`c24g`).
- **Acerto:** a melodia é a nota mais aguda; as quatro vozes na ordem do molde; mãos juntas (medidor `together`).
- **Prova:** maior e menor em drop 2 em **quatro tons**; a primeira frase de "Uma Página" (`c13a`) em blocos, comparável a `c24h`; `c24g` por oito compassos.
- **Timbre:** voz de cima acima das outras, com `balance` de 15 **(c)**.

### Grupo 3 — Tempo e swing

#### J11. O clique que não vira
- **Treina:** cap. 6. **Tipo:** `play-pattern`, `play-score` e `play-chart` com `click: 2-4`. **Situação:** estender (B3).
- **O aluno** toca com o clique só no 2 e no 4. A esquerda faz dó no 1 e sol no 3, para o app saber onde o aluno sente o 1.
- **Acerto, a virada:** a cada dois compassos, o app compara os ataques com a grade certa e com a mesma grade deslocada em um tempo. Se a deslocada encaixar melhor em duas medidas seguidas, o clique **virou**.
- **Níveis:** a) semínimas numa nota, 60; b) escala em colcheias, 80; c) uma célula de `c6e`, 100; d) **um minuto** a 120 sem virar.
- **Retorno:** "virou no compasso 9: você passou a sentir o clique no 1 e no 3". Se virar, o app conta de novo e segue, sem zerar.

#### J12. O clique que some
- **Treina:** pulso interno, usado do cap. 6 ao 28. **Tipo:** o mesmo, com `click: {on, off}`. **Situação:** estender (B3).
- **O aluno** continua tocando enquanto o clique some. Quando volta, o app mede a distância entre o 1 do aluno e o 1 real.
- **Níveis (some por):** a) 1 compasso; b) 2; c) 4; d) 8.
- **Prova:** na volta, até **75 ms** de diferença com 4 compassos de silêncio; até 150 ms com 8 **(c)**.
- **Retorno:** "você correu 2% nos compassos sem clique".
- **Balada:** a mesma prova a 60 bpm, com `c27e`. É como se mede "sem correr".

#### J13. Swing e acento
- **Treina:** cap. 6. **Tipo:** `play-score` com `swing` e `accents`. **Situação:** estender (B1; acento por posição, não só pelo sinal escrito).
- **O aluno** toca `c6b`, uma escala, `c6g` e `c18i`.
- **Medidas:** posição da segunda colcheia, contra a curva de B1; força da colcheia fraca menos a da forte; duração (ligado).
- **Acerto:** mediana na faixa do andamento; fracas **4 a 20** de força acima das fortes **(c)**; ligação de 80% **(c)**.
- **Contra o swing galopado:** se a segunda colcheia passar de 72% e soar curta, o retorno diz "está galopando: ligue as notas".
- **Prova:** oito compassos em três andamentos (80, 120, 160). A razão tem de **cair** do lento para o rápido.
- **Retorno:** dois gráficos, posição e força. Depois a gravação do aluno e a pergunta do método: "você ouve a diferença?".

#### J14. A mesma melodia, dois balanços
- **Treina:** cap. 26. **Tipo:** novo, `contrast`. **Situação:** novo.
- **O aluno** toca oito compassos conhecidos (`c13a`) duas vezes seguidas: com swing e com colcheias iguais. A base muda de estilo entre uma e outra.
- **Acerto:** na versão reta, mediana entre 47% e 53%; na versão com swing, dentro da curva; diferença de pelo menos **8 pontos (c)**; as mesmas alturas nas duas.
- **Níveis:** a) uma por vez; b) seguidas, com pausa; c) seguidas, sem pausa; d) o app manda trocar no meio, um compasso antes.
- **Retorno:** as duas gravações tocadas uma depois da outra.

#### J15. Células rítmicas
- **Treina:** caps. 6 e 19. **Tipo:** `rhythm`. **Situação:** estender (swing e modo "de cor").
- **O aluno** lê e toca, numa nota só ou num acorde, as doze células de `c6e` e os oito ritmos de `c19a` e `c19b`. O pé, ou a esquerda, marca as semínimas.
- **Modo "de cor":** o app mostra só o nome ("Charleston", "Red Garland"); o aluno toca dois compassos.
- **Sorteio:** a mesma célula nunca duas vezes seguidas; na prova, sequência de oito.
- **Prova:** os **oito ritmos lendo e depois de cor**, a 116, com 85% dos ataques certos em cada um **(c)**.
- **Retorno:** o ritmo pedido e o tocado, um em cima do outro.

#### J16. Antecipe
- **Treina:** caps. 6 e 13. **Tipo:** novo, `displace`. **Situação:** novo.
- **O aluno** vê uma melodia escrita no tempo (`c5e`, `c13b`) e toca com ritmo próprio, adiantando ou atrasando notas.
- **Acerto:** as **alturas na mesma ordem**; cada nota a no máximo dois tempos do lugar escrito **(c)**; antecipação é a nota que caiu na colcheia anterior ao tempo escrito e durou até ele.
- **Níveis:** a) o app marca quais notas antecipar; b) marca só o compasso; c) pede "duas antecipações"; d) livre.
- **Prova:** "Saints" com swing e **pelo menos duas antecipações** escolhidas pelo aluno.
- **Retorno:** a melodia escrita e a tocada, em duas linhas, com setas. Modelo a mostrar no fim: `c13d`.

### Grupo 4 — Acompanhar

#### J17. Charleston nas oito posições
- **Treina:** cap. 19. **Tipo:** `play-chart`. **Situação:** estender (chave `shift`, em colcheias).
- **O aluno** toca o desenho do Charleston sobre ii–V–I, começando no 1; na volta seguinte, no "1 e"; depois no 2; até as oito.
- **Acerto:** dois ataques por compasso no lugar certo; o **mesmo voicing** em todas as posições; se um ataque cai antes do compasso novo, ele já traz o acorde seguinte.
- **Níveis:** a) uma posição por rodada; b) troca a cada quatro compassos; c) a cada dois; d) posição sorteada e falada um compasso antes, com clique no 2 e 4.
- **Retorno:** um mostrador de oito casas; as fracas voltam mais vezes.

#### J18. A voz de cima canta
- **Treina:** cap. 19. **Tipo:** `play-chart` com regra nova `top-voice`. **Situação:** estender.
- **O aluno** acompanha um blues com voicings à escolha. A nota mais aguda de cada acorde deve formar uma melodia por grau.
- **Acerto:** acorde certo (3ª e 7ª presentes, nada fora da cifra e das suas tensões); a voz de cima anda **até 2 semitons**, ou repete, em 85% das trocas **(c)**; não fica parada mais de quatro trocas.
- **Níveis:** a) a linha vem escrita (`c19f`); b) só a primeira nota e a direção; c) livre; d) **um blues inteiro**, em fá ou si♭ sorteado.
- **Retorno:** só a voz de cima, tocada sozinha, para o aluno ouvir se canta.

#### J19. Acompanhe o solista
- **Treina:** cap. 19, reagir e calar-se. **Tipo:** novo, `comp-listen`. **Situação:** novo.
- **O aluno** ouve um solo gravado sobre a base (`c10k`, `c12h`, `c17b`, `c18j`) e acompanha. O app sabe onde o solo toca e onde respira.
- **Medidas:** ataques nos **buracos** contra ataques em cima de notas do solo; quantidade de ataques por compasso; se o fim da frase ficou livre; registro (não cruzar com o solista).
- **Acerto (c):** acordes 90% certos; pelo menos metade dos ataques nos buracos; média de até **2,5 ataques por compasso**; pelo menos um compasso inteiro calado em cada oito.
- **Contra os dois erros do capítulo:** avisa se o mesmo ritmo se repetiu por mais de 16 compassos, e também se nenhum se repetiu por quatro.
- **Níveis:** a) o app acende os buracos; b) sem ajuda, solo com muito espaço; c) solo denso; d) o solo muda de densidade no meio.
- **Prova:** dois choruses. Depois o aluno ouve e responde se "encheu demais"; essa parte é autoavaliação.

#### J20. Esquerda que não se abala
- **Treina:** caps. 5, 12 e 26. **Tipo:** novo, `ostinato`. **Situação:** novo.
- **O aluno** mantém um padrão na esquerda enquanto a direita muda de tarefa a cada quatro compassos: nada → notas longas → contratempos → melodia → ritmo livre.
- **Padrões:** os quatro de `c5a`; shuffle (`c12j`) e boogie (`c12k`); baixo de bossa (`c26c`), surdo de samba (`c26h`); valsa (`c26a`).
- **Acerto:** só a **esquerda** aprova: 90% dos ataques na janela e desvio-padrão de até 30 ms **(c)**. O app compara a esquerda antes e depois de cada mudança da direita; é ali que ela balança.
- **Provas:** "Saints" com **dois padrões diferentes**; baixo de bossa por 16 compassos enquanto a direita passa por quatro ritmos.
- **Variante "fale":** a tela mostra perguntas simples para responder em voz alta. O app mede só a esquerda; a fala é autoavaliação.
- **Retorno:** "a esquerda atrasou 40 ms quando a direita entrou no contratempo".

#### J21. Caminhe
- **Treina:** cap. 20. **Tipo:** `play-chart` com `walking-bass`. **Situação:** estender (regra por tempo e retorno).
- **O aluno** inventa a linha, uma semínima por tempo.
- **Regra por tempo:** 1 = fundamental na troca de acorde (no segundo compasso do mesmo acorde vale também 3ª ou 5ª); 2 = nota do acorde ou da escala; 3 = nota do acorde; 4 = **meio tom ou um tom** da próxima fundamental. Hoje o Zywny aceita também a 4ª e a 5ª justas no tempo 4; aqui isso fica numa opção, desligada.
- **Outras medidas:** a mesma nota não se repete através da barra; faixa de E1 a C4 **(c)**; direção não muda a cada nota.
- **Níveis:** a) completar só o tempo 4 (modelos em `c20b`); b) tempos 3 e 4; c) linha inteira num ii–V–I–VI (`c20a`, `s_cdc_*`); d) **blues de fá e de si♭, clique no 2 e 4**, dois choruses; depois com Charleston na direita (`c20d`).
- **Acerto:** 85% dos tempos na regra **(c)**, contados por tempo.
- **Retorno:** quatro porcentagens, uma por tempo. "Tempo 4: 55%. É ele que faz a linha andar."

#### J22. O salto do stride
- **Treina:** cap. 20. **Tipos:** `play-chart` com `stride`, mais um modo novo. **Situação:** estender.
- **Etapa 1, salto silencioso (`c20g`):** toca o baixo e pousa sobre o acorde **sem tocar**; só toca quando o app mandar. O app não vê a mão no ar: mede o acerto do acorde na primeira tentativa e o tempo de reação ao sinal, até 300 ms **(c)**.
- **Etapa 2, no tempo (`c20f`, `s_cdd_*`):** fundamental e quinta no baixo, acorde perto do dó central.
- **Prova:** **16 compassos a 90**, 90% **(c)**, com a cortina que esconde a partitura. "Sem olhar para a esquerda" é autoavaliação.
- **Retorno:** erro separado em *caiu antes*, *caiu depois* e *errou por uma tecla*, com a direção do erro.

#### J23. Levadas
- **Treina:** cap. 26, valsa, bossa, samba, montuno. **Tipo:** `play-chart`. **Situação:** estender (só o samba com base em 2/4; a bossa de dois compassos já se escreve como molde).
- **Material:** `c26a`, `c26e`, `s_cdn_*`, `c26h`, `c26k`; faixas `s_fx_fj`, `s_fx_fk`, `s_fx_fl`.
- **Acerto:** ritmo de cada mão; **colcheias retas** (47% a 53%) em bossa e samba, com aviso próprio: "você está tocando bossa com swing".
- **Prova (c):** um chorus de cada levada com a base, 85%.

### Grupo 5 — Forma e grupo

#### J24. Nunca se perca
- **Treina:** caps. 8, 12, 16, 21, 25 e 28. **Tipo:** `follow-form`. **Situação:** estender (`break` de 8 e 16 compassos).
- **Três partes:**
  1. `where`, já dá: a base toca, a grade some, o app pergunta "em que compasso estamos?".
  2. **Volta no ponto**, a estender: o aluno acompanha; a tela pede "pare". Ele conta por dentro 8 ou 16 compassos e volta **no compasso e no acorde certos**.
  3. **Se se perder:** o app desloca a base de propósito e o aluno tem de achar o próximo 1 da forma. Treina a regra do cap. 28: parar, ouvir o baixo, entrar no 1.
- **Provas:** **dez choruses** de blues sem sair da forma; **três choruses** de rhythm changes (`c21e`, `s_fx_ff`) a **120** com shells; "Planalto" (`c25f`, `s_fx_fg`) entrando na ponte no compasso 17, com cinco repetições **(c)**.
- **Perder a forma** é: por dois compassos seguidos, os acordes tocados casam melhor com outro ponto da grade. Um acorde errado não conta como se perder.
- **Retorno:** o mapa da forma, com o ponto em que saiu e quanto levou para voltar.

#### J25. Turnarounds, começos e finais
- **Treina:** caps. 21 e 28. **Tipo:** `follow-form` com `intro-outro`, `tag` e `trading`. **Situação:** estender (modos previstos no EX20, ainda recusados).
- **Turnarounds:** o app diz o nome ("com trítonos, em si♭"); o aluno toca dois compassos, em círculo. São seis no cap. 21; quatro estão em `c21d`.
- **Introduções:** turnaround (`c28a`), pedal (`c28b`), vamp (`c28f`), últimos oito compassos. **Finais:** Basie (`c28c`), tag (`c28d`), balada (`c28e`), Ellington (`c28h`), cromático (`c28i`).
- **Dinâmica da rodada:** o app sorteia tom, introdução e final. O aluno faz a introdução, um chorus e o final sem parar.
- **Trocas de quatro:** quatro compassos do aluno, quatro da bateria. Acerto: silêncio nos da bateria e entrada no tempo 1 certo.
- **Provas:** **cinco turnarounds em C, F e B♭**; **duas introduções e dois finais em F, B♭ e E♭**.
- **Contar o tema:** o aluno marca dois compassos numa tecla antes de começar; acerto com até 3% de erro no andamento pedido **(c)**. A voz é autoavaliação.

#### J26. Cinco e sete
- **Treina:** cap. 26. **Tipo:** `play-chart` com `click: farol`. **Situação:** estender (B3 e B4).
- **O aluno** segura o vamp (`c26l`), depois "Passo de Cinco" (`c26m`), depois sete (`c26n`).
- **Níveis:** a) bater só o começo dos grupos; b) esquerda sozinha; c) as duas mãos; d) **dois minutos** de vamp em cinco, com o farol sumindo no segundo minuto.
- **Acerto:** 90% dos começos de grupo na janela **(c)**. Se o aluno passa a tocar em quatro, o app reconhece (o baixo escorrega um tempo por compasso) e diz.

#### J27. Concerto
- **Treina:** caps. 9, 12, 14, 18, 26, 28 e 29. **Tipo:** novo, `performance`. **Situação:** novo.
- **O aluno** toca uma peça, ou três seguidas, do começo ao fim. Nada corrige, pinta ou para. **Parar é o único erro grave.**
- **Acerto:** nenhuma pausa maior que dois tempos fora da partitura; volta ao ponto certo depois de um tropeço; notas certas acima de 85% **(c)**; andamento final a até 5% do inicial **(c)**.
- **De cor:** a partitura some depois da contagem, ou desde o início.
- **Provas:** "Folhas no Bolso" (`c9j`) a **80**; blues em **F, B♭ e C sem ler**; "Pão na Chapa" (`c12i`) com rootless em F e B♭; um chorus de "Rua 52" (`c18j`) a **120**; tema de 32 compassos **de cor** (`c21e` ou `c25f`); balada de cor a **60** (`c27e` ou `c27g`); **três peças** do cap. 29 (`c29a` a `c29f`) sem parar.
- **Peças de fora:** Nazareth (oito compassos) entra pela coleção de músicas do Zywny, com a mesma regra.
- **Retorno:** só no fim, e primeiro o que deu certo. "Tropeçou no compasso 12 e voltou em um compasso: ótimo."

### Grupo 6 — Do papel à música

#### J28. Aprenda em camadas
- **Treina:** caps. 5 e 13. **Tipo:** `play-score` com `hand: sequence` e `practice: cumulative`. **Situação:** já dá.
- **O aluno** aprende oito compassos nesta ordem: ritmo da direita → direita → esquerda → juntas, devagar → no andamento. Cada camada em trechos de dois compassos, com uma nota a mais para emendar.
- **Troca de camada:** duas rodadas limpas. Dois erros no mesmo lugar baixam o andamento em 10% **(c)**: o cap. 30 diz que, nesse caso, o erro é do andamento.
- **Prova:** **oito compassos novos em uma sessão** (`c5g`), de até 45 minutos.

#### J29. Uma cifra, três versões
- **Treina:** cap. 13. **Tipo:** `play-lead-sheet`. **Situação:** estender (B1; base; tons).
- **O aluno** recebe só melodia e cifra (`c13a`) e toca: **versão 1**, shell na esquerda e melodia; **versão 2**, baixo na esquerda e notas-guia sob a melodia; **versão 3**, com vida.
- **Acerto:** v1 e v2 usam as regras de hoje (`pattern` com shell; `7-3-under-melody`). Na v2, acorde só sob notas de um tempo ou mais; nas curtas, a melodia sozinha está certa. Na v3 valem a regra de ordem do J16 e, na esquerda, a dos buracos do J19.
- **Prova:** versões 1 e 2 de uma página **nunca vista**, em até **30 minutos**, com o relógio na tela. O app precisa de um estoque: 77 das leituras do Apêndice D trazem cifra no MusicXML e servem, se o app mostrar só a melodia e a cifra.
- **Retorno:** abre o modelo do método ao lado (`c13b`, `c13c`, `c13d`), só depois da tentativa.

#### J30. Mude de tom com os números
- **Treina:** cap. 13. **Tipo:** novo, `transpose-by-degree`. **Situação:** novo.
- **O aluno** vê os **graus** (I6 VI7 ii7 V7) e a melodia no tom original; toca em outro tom sem ver a partitura transposta.
- **Níveis:** a) só fundamentais; b) shells; c) melodia sozinha; d) melodia com shells, **oito compassos**, tom sorteado.
- **Acerto:** as notas do novo tom, a 60 bpm, 85% **(c)**.
- **Retorno:** erro pelo grau: "no compasso 3 você tocou o ii do tom antigo". Conferência com `c13e`.

#### J31. Pedal e timbre de balada
- **Treina:** cap. 27. **Tipo:** `play-score` com `pedal` e `balance`. **Situação:** estender (andamento flexível; força do preenchimento).
- **Material:** `c27a`, `c27c`, `c27d`, `c27g`.
- **Pedal:** a regra que já existe serve: borrão se o pedal não sobe até 250 ms depois do acorde novo; buraco se não desce até 400 ms.
- **Timbre:** a voz pedida acima das outras. O capítulo pede três treinos: só a nota de cima forte; só a do polegar; só a **do meio**. O `balance-voice` já tem as três.
- **Preencher sem atropelar:** a força das notas do preenchimento fica abaixo da melodia, e nenhuma cai em cima da nota seguinte dela.
- **Rubato:** o app não cobra a grade; pede que cada compasso dure entre 80% e 130% da média **(c)** e que o baixo e a melodia do tempo 1 caiam juntos.
- **Prova:** `c27a` com **95% das trocas limpas (c)**. Sem pedal ligado, o app avisa e não reprova.

#### J32. Rearmonize
- **Treina:** caps. 22 e 27. **Tipo:** `harmonize` com `reharmonize`. **Situação:** estender (modo previsto no EX16, não roda).
- **O aluno** recebe oito compassos com melodia e cifra simples (`c27e`, `c10k`), escolhe trocas numa lista e toca o resultado.
- **Trocas:** V7 secundário; ii–V; trítono; ii do trítono; diminuto de passagem; empréstimo do menor.
- **Acerto automático:** o acorde novo chega ao **alvo** certo; nenhuma nota longa da melodia fica a um semitom acima da 3ª ou da 5ª do acorde **(c)**; a melodia não mudou. O gosto não é avaliado.
- **Freio do capítulo:** mais de três trocas em oito compassos gera um aviso, não um erro.
- **Níveis:** seguem os degraus 1 a 4 do cap. 27 (`c27e`, `c27h`, `c27i`, `c27f`).
- **Prova:** **oito compassos**, tocados sem parar, com a melodia intacta. Guardar e reabrir no dia seguinte, como manda o roteiro.
- **Variante "escreva":** o mesmo editor serve para o contrafact do cap. 21: oito compassos de melodia nova sobre rhythm changes, tocados e gravados. O app confere só se as 3ªs e 7ªs aparecem nas trocas; o resto é autoavaliação.

### Grupo 7 — Improvisar

#### J33. Mire a nota
- **Treina:** caps. 10, 11, 12 e 17. **Tipo:** `target-notes`. **Situação:** já dá.
- **Etapas:** só as 3ªs, no tempo 1 (`c17c`); chegar por escala (`c10g`, `c17d`); por cerco (`c17f`, `s_c17g_*`); 3ªs no blues (`c12h`).
- **Provas:** linha das 3ªs de um tema **de cor**; oito compassos em dó menor com o **mi♭ no compasso do i** (`c11e` como modelo), com qualquer coisa antes.
- **Ajuste:** quando a cifra é V7(♭9) em tom menor, a fonte `by-chord` usa a escala alterada; o cap. 11 pede **menor harmônica do tom**. Aceitar as duas.

#### J34. A frase nos 12 tons
- **Treina:** caps. 10, 11 e 18; Apêndice C. **Tipo:** `echo` com `transpose`. **Situação:** estender (B5; frases de quatro compassos; "minhas frases").
- **Passos por frase:** ouvir → repetir de ouvido em dó → tocar no ciclo → tocar com a esquerda → **usar num tema**.
- **Biblioteca:** `c10h`, `c10i`, `s_c10j_*`, `c11e`, `s_c11f_*`, `c18e`, `c18f`, `c18g`, `s_c18h_*`, `s_cde_*` a `s_cdi_*`.
- **Minhas frases:** o aluno grava a sua; o app a transpõe pela harmonia e cobra nos outros tons.
- **Usar num tema:** duas vezes por chorus, onde ele quiser. O app reconhece a frase pelos intervalos e pelo ritmo, com até duas notas diferentes **(c)**.
- **Provas:** **duas frases próprias em seis tons**; **quatro frases em 12 tons**, a 100 **(c)**.

#### J35. Improvise com uma regra
- **Treina:** caps. 11, 12, 15, 17 e 25. **Tipo:** `improvise` (EX19). **Situação:** novo (planejado, não feito). É o tipo que falta com mais uso no método.
- **O aluno** improvisa sobre a base com **uma** regra sorteada ou escolhida. O app cobra só essa regra. O resto vira retorno, sem nota.
- **Regras que o app mede:**

| Regra | Como medir |
| --- | --- |
| Só três notas (`c12g`) | todas as alturas no conjunto, em qualquer oitava |
| Só cinco notas vizinhas | distância entre a mais grave e a mais aguda |
| Até **4 notas seguidas** da escala | maior sequência de graus conjuntos na mesma direção |
| Só saltos | nenhum intervalo de 1 ou 2 semitons |
| Só semínimas | intervalos entre ataques de um tempo, ± 15% **(c)** |
| Nunca começar no tempo 1 | início de cada frase |
| Toda frase termina na 3ª | última nota antes de um tempo ou mais de silêncio |
| Frases de três compassos | distância entre inícios, ± 1 tempo |
| Uma frase por compasso ímpar | compassos pares em silêncio |
| Só no grave | tudo abaixo do dó central |
| Só a melodia, outro ritmo | regra de ordem do J16 |
| Toque dois, cale dois (`c17b`) | silêncio nos compassos marcados |
| Fique no motivo (`c17a`) | cada frase deriva do motivo |

- **Motivo:** o app compara intervalos e ritmo de cada frase com o motivo inicial e reconhece as oito transformações de `c17a`: repetido, em outra altura, invertido, esticado, encurtado, final diferente, deslocado, enfeitado. Acerto: **70% das frases** ligadas ao motivo **(c)**.
- **"Só a direita"** é medida pela esquerda calada. "Imite um cantor" e "cante cada nota" são autoavaliação.
- **Provas:** um chorus no motivo; **dois minutos em Dm7** sem passar de quatro notas seguidas da escala; chorus de três notas com pelo menos 25% de silêncio **(c)** e três ritmos diferentes; solo sobre "Planalto" com motivo reconhecível.
- **Retorno:** no máximo três frases, a primeira sobre algo que funcionou. Nunca um "solo nota 7".

#### J36. Sair e voltar
- **Treina:** cap. 16. **Tipo:** `improvise`, modo `in-out`. **Situação:** novo.
- **O aluno** toca dois compassos dentro, dois fora e dois de volta, sobre Dm7 parado (`c16g`). A tela mostra a faixa: *dentro*, *mais cor*, *fora*, *volta*.
- **Acerto:** em cada trecho, 85% das notas na coleção pedida **(c)**; a volta cai no tempo certo; a frase de fora **repete o desenho** da de dentro, meio tom acima.
- **Variante da fórmula:** "5º do ii, sobe, sobe" (`c16d`, `s_cdj_*`): lá menor, si♭ menor e si menor pentatônicas sobre o ii–V–I. Prova: **quatro tons**.
- **Prova:** 16 compassos sem perder a forma.

#### J37. Toque pela escala do acorde
- **Treina:** caps. 15 e 23. **Tipo:** `improvise`, modo `scale` com fonte por acorde. **Situação:** novo.
- **O aluno** ouve um acorde parado e faz melodia só com aquela escala; depois o app troca a escala sobre o **mesmo** acorde, para comparar a cor (G7: mixolídia → lídia ♭7 → alterada → diminuta).
- **Acerto:** 95% das notas na escala **(c)**; pelo menos uma vez, a nota característica (o si no dórico de ré); a 4ª sobre maj7 ou 7 não pode durar mais de um tempo (`c15c`).
- **Níveis:** na ordem do capítulo: dórica, mixolídia, lídia, menor melódica, alterada, diminuta.

### Grupo 8 — Ouvir

#### J38. Que cor é essa?
- **Treina:** caps. 7, 9, 23 e Apêndice E. **Tipos:** `listen-chord`, `listen-interval`. **Situação:** estender (tensões; estilos).
- **Etapas:** intervalos (`eb`), começando por 3ªm, 3ªM e 5ªJ, com um novo a cada **9 em 10**; maj7, 7 e m7; os cinco acordes (`ec`); as seis tensões sobre o mesmo dominante (`c23a`); **♭9 contra ♯9**.
- **Acerto:** escolha na tela, ou **tocar o acorde ouvido**, que é melhor.
- **Sorteio:** mudar fundamental, registro e distribuição, para o aluno não decorar o som de um exemplo.
- **Prova:** 20 acordes, 90% **(c)**; ♭9 e ♯9, 18 em 20 **(c)**.
- **Cantar as notas-guia (`ed`, `c9f`):** autoavaliação. O app toca o baixo, cala, e depois mostra a linha para conferir.

#### J39. Tire de ouvido
- **Treina:** cap. 30 e Apêndice E, que não têm lista de "Pronto para seguir?"; por isso não aparece na seção 6. **Tipo:** novo, `transcribe`. **Situação:** novo.
- **O aluno** ouve uma frase e a reproduz **no teclado**, no próprio tempo, quantas vezes precisar. É diferente do `echo`, que cobra a resposta no compasso seguinte.
- **Ferramentas:** repetir, meia velocidade, laço de duas notas, só o ritmo, só a primeira e a última nota.
- **Ordem do método:** ouvir inteiro duas vezes sem tocar → ritmo → primeira e última nota → o resto → tocar junto.
- **Material:** os doze ditados (`ee` a `ep`); depois `c12g`, `c12h`, `c17i`. O `el` pede fundamental e tipo, não melodia. Solos de disco não entram no app: têm direitos.
- **Acerto:** alturas e ritmo em separado. O próprio método diz que **três notas erradas num ditado novo é normal**: esse é o limite para passar **(c)**.
- **Retorno:** o número de escutas, e a frase com o grau de cada nota, como em `c30a`.

#### J40. Ache na música
- **Treina:** caps. 8, 10 e 13; Apêndice E. **Tipo:** novo, `chart-hunt`. **Situação:** novo.
- **Quatro jogos:**
  1. **Caçar ii–V–Is:** a grade aparece; o aluno marca cada ii–V, o tom dele e se resolve. A sequência de "Avenida" (`c10k`) tem **cinco ii–Vs em quatro tons**. Só depois a resposta. Grades: `c11g`, `c12b`, `c22b`, `c26f`.
  2. **Achar o baixo:** a base toca sem cifra; o aluno toca as fundamentais.
  3. **Contar a forma:** ouve um solo e marca "ponte", "último A", "topo", na hora.
  4. **Que estilo é?** Dez segundos de música: ragtime, stride, swing econômico, bebop, trio moderno ou modal. Exemplos: `c8a` a `c8f`, `c20f`, `c18j`, `c25f`. Seis gravações é pouco: o aluno decora. O app deve gerar trechos nos estilos, ou o método precisa de mais.
- **Provas (c):** 90% dos ii–Vs em três grades novas; estilo certo em 9 de 10, em até **10 s**.

## 5. Exemplos de bloco

O primeiro usa só o formato de hoje, e o validador do Zywny o aceita. Os outros têm chaves **propostas** (marcadas), que o leitor atual recusa.

````markdown
```zywny-exercise
id: jz-j06-setimas
type: play-chord
title: Cinco acordes, qualquer tom
chords: {qualities: [maj7, 7, m7, m7b5, dim7], roots: random, count: 24}
pass: {accuracy: 95, time-limit: 3}
```

```zywny-exercise
id: jz-j07-rootless-menor
type: play-chart
title: iiø–V–i sem fundamental
chart: "| Dm7b5 | G7alt | Cm6 | Cm6 |"
key: Cm
pattern: {grid: 4, left: "C . . .", right: ". . . ."}
cycle: 5ths
voicing: rootless-a
forms: alternate        # proposta: A e B se alternam
click: 2-4              # proposta: B3
bpm: 80
pass: {accuracy: 90}
```

```zywny-exercise
id: jz-j35-quatro-notas
type: improvise         # planejado no EX19
title: Dois minutos em Dm7
mode: scale
chart: "| Dm7 | Dm7 | Dm7 | Dm7 |"
source: {scale: by-chord}
rule: {max-stepwise-run: 4}   # proposta
backing: {style: swing, bass: walking}
bpm: 120
choruses: 15
pass: {rule: 95}
```
````

## 6. Os 85 critérios do método

**App**: o app mede tudo. **Parte**: mede o que se toca; o resto é autoavaliação. **Aluno**: só autoavaliação.

| Critério | O que o método pede | Exercício | Quem mede |
| --- | --- | --- | --- |
| 1.1 | Achar qualquer tecla em 1 s | J01 | App |
| 1.2 | `c1d` sem parar, som igual | J02 | App |
| 1.3 | 20 minutos sem tensão | J02 | Aluno |
| 2.1 | Nomear nota em 2 s | J03 | App |
| 2.2 | Bater `c2h` com o pé firme | J03 | Parte |
| 2.3 | Estudo nº 2 a 60 | J03 | App |
| 3.1 | Ciclo das quintas em 10 s | J04 | App |
| 3.2 | C G F B♭, mãos juntas, 60 | J05 | App |
| 3.3 | 3º, 5º e 7º graus | J04 | App |
| 4.1 | Tríade em 3 s | J06 | App |
| 4.2 | `c4d` sem olhar | J08 | Parte |
| 4.3 | ii e V de C F G B♭ | J04 | App |
| 5.1 | "Saints" de cor, dois padrões | J20, J27 | App |
| 5.2 | Padrão de esquerda enquanto fala | J20 | Parte |
| 5.3 | Oito compassos numa sessão | J28 | App |
| 6.1 | Clique no 2 e 4 por um minuto | J11 | App |
| 6.2 | Diferença entre fracas e fortes | J13 | Parte |
| 6.3 | "Saints" com duas antecipações | J16 | App |
| 7.1 | Cinco acordes em 3 s | J06 | App |
| 7.2 | Função de Dm7 em três tons | J04 | App |
| 7.3 | Ouvir maj7, 7 e m7 | J38 | App |
| 8.1 | Distinguir três estilos em 10 s | J40 | App |
| 8.2 | Seguir um chorus sem se perder | J24, J40 | App |
| 8.3 | Escolher o disco do mês | — | Aluno |
| 9.1 | Shells A e B em seis tons | J07 | App |
| 9.2 | Cantar as notas-guia | J38 | Parte |
| 9.3 | "Folhas no Bolso" a 80 | J27 | App |
| 10.1 | ii, V e I em 5 s | J04 | App |
| 10.2 | 12 tons com Charleston a 80 | J07 | App |
| 10.3 | Duas frases em seis tons | J34 | App |
| 11.1 | Explicar a ♭9 no tom menor | J04 | Parte |
| 11.2 | iiø–V–i em cinco tons | J07 | App |
| 11.3 | Cair no mi♭ na hora certa | J33 | App |
| 12.1 | Dez choruses na forma | J24 | App |
| 12.2 | Três notas "sem ficar chato" | J35 | Parte |
| 12.3 | Blues em F B♭ C sem ler | J27 | App |
| 13.1 | Tema de 32 compassos de cor | J27 | App |
| 13.2 | Versões 1 e 2 em meia hora | J29 | App |
| 13.3 | Transpor oito compassos por graus | J30 | App |
| 14.1 | Rootless nos 12 tons, sem pausa | J07 | App |
| 14.2 | Blues F e B♭ com "Pão na Chapa" | J27 | App |
| 14.3 | Qual é a 3ª e a 7ª do voicing | J04 | App |
| 15.1 | Escala dos onze casos | J04 | App |
| 15.2 | Dois minutos em Dm7, até 4 seguidas | J35, J37 | App |
| 15.3 | Alterada de sol como lá♭ melódica | J05 | Parte |
| 16.1 | Pentatônica menor, 12 tons | J05 | App |
| 16.2 | "5º do ii, sobe, sobe" em 4 tons | J36 | App |
| 16.3 | Sair e voltar na forma | J36, J24 | App |
| 17.1 | Motivo por um chorus | J35 | App |
| 17.2 | Linha das 3ªs de cor | J33 | App |
| 17.3 | A gravação tem silêncios | J35 | App |
| 18.1 | Bebop descendo, acorde nos tempos | J05 | App |
| 18.2 | Quatro frases nos 12 tons | J34 | App |
| 18.3 | "Rua 52" a 120 | J27 | App |
| 19.1 | Oito ritmos lendo e de cor | J15, J17 | App |
| 19.2 | Voz de cima por grau num blues | J18 | App |
| 19.3 | Comping sem pressa de encher | J19 | Parte |
| 20.1 | Walking em F e B♭, clique 2 e 4 | J21 | App |
| 20.2 | Stride a 90, 16 compassos sem olhar | J22 | Parte |
| 20.3 | Arranjo solo, três texturas | J27, J29 | Parte |
| 21.1 | Forma a 120, três choruses | J24 | App |
| 21.2 | Cinco turnarounds em três tons | J25 | App |
| 21.3 | Escrever um contrafact | J32 | Parte |
| 22.1 | Trítono em 2 s | J04 | App |
| 22.2 | Explicar C♯°7 → Dm7 | J04 | Parte |
| 22.3 | Rearmonizar oito compassos | J32 | Parte |
| 23.1 | Tríade para ♯11 e 13 em F7 | J04 | App |
| 23.2 | V7alt em seis tons | J07 | App |
| 23.3 | Ouvir ♭9 e ♯9 | J38 | App |
| 24.1 | Sexta diminuta, drop 2, 4 tons | J10 | App |
| 24.2 | Frase em blocos | J10 | App |
| 24.3 | Blocos por oito compassos | J10 | App |
| 25.1 | "Planalto" sem perder a ponte | J24 | App |
| 25.2 | Quartas em quatro dóricos | J09 | App |
| 25.3 | Motivo no solo modal | J35 | App |
| 26.1 | Baixo de bossa firme | J20, J23 | App |
| 26.2 | Swing e reto na mesma melodia | J14 | App |
| 26.3 | Oito compassos de Nazareth | J27 | App |
| 26.4 | Dois minutos em cinco | J26 | App |
| 27.1 | Pedal sem borrar nem buraco | J31 | App |
| 27.2 | Balada de cor a 60 | J27, J12 | App |
| 27.3 | Rearmonização própria | J32 | Parte |
| 28.1 | Duas introduções, dois finais, 3 tons | J25 | App |
| 28.2 | Contar o tema no andamento | J25 | Parte |
| 28.3 | Tocar com outra pessoa | — | Aluno |

**20.3, três texturas:** o app reconhece a textura da esquerda por trecho (two-feel, stride, walking, como em `c20i`) e confere se houve três. Se o arranjo é bom, quem diz é o aluno.

## 7. Ordem de implementação

A ordem dos **exercícios** segue o calendário do método e o que destrava mais critérios. A ordem das **adaptações** está em 8.11.

1. **B1, B2 e B3.** Sem elas, os exercícios com swing e com voicing alterado corrigem errado.
2. **Meses 1 a 6 (caps. 1 a 13):** J01, J03, J06, J08, J28 e J33, que já cabem; depois J02, J04, J05, J07, J11, J13, J24 e J27.
3. **J35 (improviso).** Destrava os caps. 12, 15, 17 e 25, e dele saem J36 e J37. Antes, decidir a D-EXE-IMPROVISO. Minha sugestão: aprovar só pela regra pedida, como o EX19 já propõe.
4. **Meses 7 a 13 (caps. 14 a 21):** J15 a J22, J25, J34.
5. **Meses 13 a 24 (caps. 22 a 28):** J09, J10, J14, J23, J26 (com B4), J31, J32.
6. **Quando houver tempo:** J12, J16, J29, J30, J38, J39, J40. J38 e J40 têm partes simples que podem ir antes.

## 8. Adaptações necessárias no Zywny

São **22 adaptações**, de A01 a A22. A seção 3 explica o problema musical; aqui está o que muda no código. Tamanho: **P** (uma função ou chave), **M** (um passo do tamanho de um EX), **G** (mais de um passo).

Caminhos: `apr/` é `zywny-aprendizado/lib/course/exercise/`; `mus/` e `fmt/` são `zywny-comum/packages/zywny_music/lib/` e `…/zywny_course_format/lib/`. Arquivo marcado com **+** ainda não existe.

### 8.1 Decisões que são suas

**Decidido em 29/12/2026 (D-EXE-SWING):** a melodia escrita é **cobrada no tempo do swing**.

- **O que vale:** quando o exercício tem swing, o app espera a colcheia de contratempo onde o swing a coloca. O som e o cursor seguem o mesmo tempo. O desenho da partitura continua reto. Sem swing, nada muda.
- **Por quê:** cobrada reta, a melodia bem tocada com swing sai como atrasada nos andamentos lentos e médios, e como nota perdida nos muito lentos (tabela em B1).
- **O que substitui:** a decisão de 28/10/2026, "só no que o app gera". O `EX00-exercicios-do-curso-completo.md` do Zywny ainda traz a antiga; atualizar junto com a A01.
- **Continua em aberto:** a curva exata do swing por andamento (A02), que é proposta a calibrar.

As outras três decisões do EX00 ainda precisam ser tomadas ou revistas antes do código que depende delas:

| Decisão | Hoje | O que o método pede | Afeta |
| --- | --- | --- | --- |
| D-EXE-SWING | **decidida em 29/12/2026** | cobrar a melodia no tempo do swing; desenho reto | A01, A02 |
| D-EXE-ACORDE | decidida: molde e inversão batem exatamente | conferir também a ordem das vozes, e a tensão da cifra | A03 |
| D-EXE-IMPROVISO | aberta | aprovar só pela regra pedida; o resto é retorno | A12 |
| D-EXE-LIMIARES | aberta | calibrar os números **(c)** deste documento | todas |

### 8.2 O que o formato aceita hoje

Testei blocos no validador de cursos, para não pedir o que já existe:

| Bloco | Resultado |
| --- | --- |
| Bossa em molde de dois compassos, com base | aceito |
| Charleston começando no "1 e", escrito como molde | aceito |
| Grade em 2/4 com semicolcheias, sem base | aceito |
| `theory-quiz` com `time-limit` | aceito |
| `evenness` e `accents` no `play-pattern` | aceito |
| `rootless-a` com `G7alt` e `G7(b9)` | aceito, mas corrige errado (A03) |
| Samba com base em 2/4 | recusado: o estilo é de 4/4 |
| Grade em 5/4 | recusado |
| `balance` no `play-chart` | recusado |
| `follow-form` com `break` ou `trading` | recusado: não roda |
| `listen-chord` com `7b9` e `7#9` | recusado |
| Escala `bebop-major` | recusado |
| `improvise` | tipo desconhecido |

"Aceito" quer dizer que o leitor não acusa erro. Não toquei nenhum deles.

### 8.3 Tempo e som

**A01. Swing na nota escrita (M).** Atende B1.
- **`play-lead-sheet`:** em `apr/lead_sheet_kind.dart`, `_targetsOf` usa `note.start` puro. Deve passar pela mesma conta dos acordes, `BeatClock.swung`.
- **Cuidado:** `BeatClock.swung` estica o tempo inteiro. A primeira nota de uma tercina (0,33) iria para 0,45. Aplicar **só** à nota que cai em x,5, num tempo sem tercina nem semicolcheia.
- **`play-score`:** chave nova `swing`. O deslocamento entra uma vez só, sobre os tempos que o Verovio deu, em `apr/score_round_runner.dart`, antes de montar a `PerformanceTrack`, a sessão e o som. Assim o cursor, o áudio e o juiz usam o mesmo tempo. Não reler o XML.
- **Conferir também** o executor irmão em `zywny-comum/lib/leitura/course/exercise/score_round_runner.dart`, que é diferente.
- **Aceite:** o pianista simulado toca `c13b` a 60, 116 e 160 com swing e tira 100% nas três; tocando reto a 60, as colcheias de contratempo saem erradas; `c2l`, que tem tercinas, não muda.

**A02. Swing pelo andamento (P).** Valor `swing: auto` onde hoje vai um número. Função pura `swingFor(bpm)` em `mus/` com a curva de B1. O medidor `swing` do `pass` aceita `auto` e cobra a faixa da curva.
- **Aceite:** 67 a 60 bpm, 58 a 200 bpm, sempre descendo.

**A06. Plano do clique (M).** Atende B3.
- `TimedRound.metronome` é sim ou não. Trocar por um `ClickPlan`: que tempos soam, em que compassos, onde vai o acento.
- **Mexe em:** `apr/exercise_round.dart`; `_eventsOf` e `resume` em `apr/timed_round_runner.dart`; no `play-score`, filtrar a lista que vai para `scheduler.beats` em `apr/score_round_runner.dart`.
- **Formato:** `click: all | 2-4 | farol | none` ou `click: {on: 4, off: 4}`. `metronome: true/false` continua valendo.
- **Juiz da virada (J11):** função pura que compara os ataques com a grade e com a grade deslocada em um tempo.
- **Aceite:** com `2-4` em 4/4, dois cliques por compasso e contagem completa; depois de uma pausa, o clique volta no tempo certo; um aluno simulado que toca um tempo adiantado gera "virou" em até quatro compassos.

**A07. Cinco, sete e samba em 2/4 (M).** Atende B4.
- A grade (`mus/chord_chart.dart`) já lê 5/4 e 7/4. Quem barra é `kTimeSignatures` em `fmt/vocabulary.dart`, mais as unidades de `mus/rhythm_grooves.dart` e a lista de `_timeOf` em `apr/lead_sheet_kind.dart`.
- Chave `groups: [3, 2]` ou `[2, 2, 3]`, para o acento e o farol.
- Estilos novos em `mus/backing_styles.dart`: `swing-5`, `swing-7` e `samba-2`. O baixo de `apr/backing_generator.dart` precisa saber onde entra o segundo acorde.
- **Aceite:** o `play-chart` com a grade de `c26l` valida, toca 5 tempos por compasso e acende o compasso certo.

**A15. Medidores que faltam (M).**
- **Acento por posição:** `accents` só compara notas com sinal de acento escrito. Criar `offbeat-accent`: força das colcheias fracas menos a das fortes.
- **Medidores na grade:** liberar `balance`, `evenness` e `accents` em `play-chart` e `play-lead-sheet`. A `kPassKeys` barra; o `ChartSession` precisa guardar a força, que hoje recebe e não usa para isso.
- **Só uma mão:** `steadiness: {hand: left}`, para J20.
- **Andamento flexível:** `rubato: 80-130`, para J31.
- **Regra de sempre:** sem força ou pedal no teclado, o medidor diz que não mediu e não reprova.
- **Aceite:** um teste por medidor com gravação montada, mais o caso sem dado.

### 8.4 Acordes, escalas e teoria

**A03. Tensões e ordem das vozes (M).** Atende B2.
- `_rootless` em `mus/chord_voicing.dart` deve ler `chord.tensions`. `readVoicing` hoje compara conjuntos de classes de altura; passar a comparar a sequência de baixo para cima.
- `VoicingShape.soWhat` monta a partir da fundamental. Manter, e criar `so-what-9`, que é o do método.
- **Risco:** `readVoicing` também serve ao `play-chord`, ao `play-chart`, ao `target-notes` e à trilha de acordes. Rodar os testes de todos. Se a trilha atual contar com a comparação frouxa, pôr a ordem atrás de `voice-order: true`.
- **Aceite:** passam `s_c14f_*`, `c14e`, `c25a` e `c24c`, e C6 fechado não passa por drop 2.

**A04. Moldes novos e voicing por graus (M).** `voicing: [b7, b9, 3, b13]`, e os nomes `two-hand-a`, `two-hand-b`, `rootless-3`, `so-what-9`, `sixth-dim` e `sixth-dim-drop-2`. Mexe em `mus/chord_voicing.dart`, `fmt/vocabulary.dart` (`kVoicingShapes`) e `apr/chord_check.dart`.
- **Aceite:** cada partitura de acorde das séries `s_c10c_*`, `s_c14c_*`, `s_c14d_*`, `s_c19e_*`, `s_c24e_*` e `s_c24j_*` é reconhecida pelo seu molde, nos 12 tons.

**A05. Formas alternadas (P).** `forms: alternate` no `play-chart`: guarda a forma do acorde anterior e exige a outra no próximo acorde do ciclo. Em `apr/chart_session.dart`. No último acorde de cada tom, a forma recomeça livre. Mostrar o próximo tom dois compassos antes, em `ui/chart_round_view.dart`.
- **Aceite:** A-B-A e B-A-B passam; A-A-B aponta o segundo acorde.

**A08. Frases e grades vindas de partitura (M).** Atende B5.
- `echo` ganha `source: {score: arquivo, bars: 1-2}` e aceita até quatro compassos (hoje, dois). Mexe em `apr/echo_phrases.dart` e `apr/echo_plan.dart`.
- `chart: {score: arquivo}` usa `leadSheetChords`, que já lê as cifras no `play-lead-sheet`.
- **Dívida conhecida:** essa leitura passa pelo `readMelodyXml`, que o próprio Zywny lista como pendência por não vir do Verovio. Melhor trocar a base agora do que espalhar o uso.
- **Minhas frases (J34):** guardar a frase gravada como graus e ritmo, para transpor.
- **Aceite:** `c10h` vira cinco frases; `c10k` vira uma grade de oito compassos com 13 acordes.

**A09. Escalas, progressões e perguntas (M).**
- **Escalas** em `mus/scale.dart`: blues maior, bebop maior, bebop dórica, lócria ♮2, sexta diminuta maior e menor.
- **`play-pattern`:** `start: chord-tone`, regra `chord-on-beats` e padrão `quartal-climb`.
- **Progressões** em `mus/progressions.dart`: turnaround com diminuto e à Tadd Dameron.
- **Escala do acorde:** em `apr/target_notes_rules.dart`, `chordScale` devolve só as notas do acorde para sus, m6, mMaj7 e °7. Completar pela tabela do cap. 15, e aceitar a menor harmônica do tom em V7(♭9) de tom menor.
- **`theory-quiz`:** nove tópicos novos em `apr/theory_topics.dart` e `theory_chord_topics.dart`: ciclo inteiro, nota do voicing, escala do acorde, atalho da melódica, trítono, dominante secundária, diminuto, tríade superior, pentatônica do acorde.
- **Aceite:** um teste por tópico, nos 12 tons, com a grafia certa (o substituto de G7 é D♭7, não C♯7).

### 8.5 Regras novas na grade

**A10. Acompanhamento (G).** Tudo em `apr/chart_session.dart` e `apr/comping_attacks.dart`:

| Chave proposta | O que faz | Exercício |
| --- | --- | --- |
| `shift: 0-7` ou `cycle` | desloca o molde em colcheias, sem escrever oito moldes | J17 |
| `top-voice: step` | mede a nota mais aguda entre um acorde e o seguinte | J18 |
| `approach: step` | tempo 4 só por tom ou meio tom | J21 |
| `walking-report: true` | porcentagem de acerto por tempo do compasso | J21 |
| `judge-hand: left` | só a esquerda aprova; a direita é livre | J20 |
| `right-tasks: [...]` | muda a tarefa da direita a cada quatro compassos | J20 |
| `leap: silent` | baixo no tempo, acorde só ao sinal | J22 |

- `_approachProblem` aceita hoje 4ª e 5ª justas; a chave nova as desliga, sem mudar o padrão.
- **Ritmo de cor (J15):** no `rhythm`, `swing` e `show: name`, que esconde o ritmo e mostra só o nome.
- **Aceite:** o molde deslocado em 7 atravessa a barra com o acorde do compasso seguinte; em J20, um erro da direita não reprova.

**A19. Acompanhar um solista (M).** Tipo novo, `comp-listen`.
- Entradas: a partitura do solo e a grade. O app toca o solo com a base.
- **+** `apr/comp_listen_judge.dart`, puro. Do solo saem os **buracos** (silêncio de um tempo ou mais) e a faixa de altura; do aluno, ataques, densidade e repetição de ritmo.
- Os acordes são conferidos pelo `ChartSession` com `pattern: any`.
- **Aceite:** um aluno simulado que toca só nos buracos passa; um que toca as oito colcheias de cada compasso não passa, e lê por quê.

### 8.6 Forma, peça e improviso

**A11. Os modos que o `follow-form` recusa (G).**
- Ligar `break`, `trading` e `intro-outro`, já previstos no EX20 e listados em `FollowMode`. Mexe em `apr/follow_form_plan.dart`, `follow_form_kind.dart` e `follow_form_judges.dart`.
- `break-bars` já é uma faixa de compassos, então uma pausa de 8 cabe. Falta a pausa que atravessa a volta, como 16 compassos num blues de 12.
- **Detector de quem se perdeu:** **+** `apr/form_tracker.dart`, puro. Compara as notas de cada compasso com todos os compassos da grade e procura um deslocamento que explique melhor dois compassos seguidos. Em trechos de um acorde só ("Planalto"), não há como saber: nesse caso, não afirmar nada.
- **Base que pula (J24, parte 3):** a base salta para outro ponto da forma, sorteado pelo `SeedSource`.
- **Aceite:** um aluno simulado dois compassos atrasado no blues é apontado; um que só erra um acorde, não.

**A12. O tipo `improvise` (G).** Fazer o EX19 como está planejado (**+** `apr/improv_analysis.dart` e o juiz), com três acréscimos:
1. **Regras** como funções puras, uma por linha da tabela do J35: `rule: {max-stepwise-run: 4}`, `{notes: 3}`, `{rest-bars: even}`, `{phrase-end: 3}`, `{motif: 70}`…
2. **Motivo mais esperto:** o plano procura intervalos iguais. O método tem oito transformações; faltam invertido, esticado, encurtado, com final diferente e com enfeite.
3. **Modo `in-out`** (J36): coleções por trecho, e o desenho de fora igual ao de dentro, meio tom acima.
- **Aceite:** `c17a` tocada inteira é reconhecida como um motivo com oito aparições; `c15a` (escala corrida) reprova em `max-stepwise-run: 4`; `c16g` passa no `in-out`.

**A13. Estilos do `play-lead-sheet` (G).**
- Ligar `locked-hands` e `drop-2-melody`, listados em `LeadStyle` mas fora de `implemented`. Dependem de A03 e A04.
- Aceitar `backing`, `keys` e `cycle`.
- **Melodia deslocada** (J16 e versão 3 do J29): `melody: ordered`. Casa as alturas em ordem, com folga de dois tempos, em vez da janela de 150 ms. Marca as antecipações.
- **Aceite:** `c24h` passa em `drop-2-melody`; `c13d` passa em `melody: ordered` contra a melodia de `c13a`.

**A14. Rearmonizar (M).** Ligar `mode: reharmonize` do `harmonize`, previsto no EX16.
- O formato lista `diatonic-sub`, `add-ii-v`, `passing-dim`, `tritone-sub` e `line-cliche`. Acrescentar `secondary-dominant`, `backdoor` e `minor-iv`. O ii do trítono é `tritone-sub` seguido de `add-ii-v`.
- Editor de cifras na tela, com a lista de trocas por acorde, e o choque com a melodia conferido na hora.
- Guardar a versão do aluno para reabrir no dia seguinte.
- **Aceite:** `c27h` e `c22i` passam contra as melodias de `c27e` e `c10k`; trocar o alvo é recusado.

**A16. Concerto (M).** Tipo novo, `performance`: uma lista de `play-score`, `play-chart` ou `play-lead-sheet`, sem retorno durante a execução.
- **O difícil é o tropeço.** Em tempo real, o juiz atual segue o relógio: quem para dois tempos erra tudo dali em diante. É preciso reencontrar o aluno na partitura e abrir a janela a partir dali. O `shift_detector.dart` não serve de base: ele acha teclado transposto, não aluno atrasado.
- Partitura escondida desde o início, com `hide: always | after-count-in`. A cortina de hoje só cobre os compassos já tocados.
- **Aceite:** um aluno simulado que para três tempos no compasso 12 e volta tem **uma** parada, e as notas seguintes contam certo.

**A20. Contraste e transposição por graus (M).** Dois tipos pequenos que reaproveitam juízes:
- `contrast` (J14): duas execuções da mesma melodia, com `swing` e estilo de base diferentes. Compara o medidor `swing` das duas.
- `transpose-by-degree` (J30): mostra a melodia no tom original e os graus. Cobra a versão transposta, que o app já sabe gerar em `apr/play_score_keys.dart`.
- **Aceite:** as notas do tom antigo reprovam, e o retorno diz o grau.

### 8.7 Ouvido

**A17. Tensões e estilos por escuta (M).**
- `listen-chord`: aceitar cifras com tensão (`7b9`, `7#9`, `7#11`, `7b13`, `13`), e `answer: play`, em que a resposta é tocar o acorde.
- **Estilos (J40.4):** o `listen-groove` toca só o ritmo da base. Falta a mão do piano: trechos gerados com os moldes `stride`, `walking-bass`, shells e quartas, ou recortes das partituras do método.
- **Aceite:** ♭9 e ♯9 tocam a mesma 3ª e 7ª, na mesma região; só a tensão muda.

**A18. Transcrever e caçar (M).** Dois tipos novos:
- `transcribe` (J39): áudio por trechos, meia velocidade e laço. O aluno toca sem relógio; o juiz casa primeiro a sequência de alturas, depois o ritmo em proporção, sem cobrar o andamento.
- `chart-hunt` (J40): a grade com compassos selecionáveis. O gabarito sai de um analisador puro de ii–V (**+** `mus/progression_finder.dart`): m7 ou m7♭5 seguido de dominante uma quarta acima.
- **Aceite:** o analisador acha cinco ii–Vs em `c10k`; em `transcribe`, tocar tudo na metade do andamento não é erro de ritmo.

### 8.8 Prova, trilhas e conteúdo

**A21. Ficha de prova (M).** Atende B6.
- O `ExerciseRecord` (`lib/course/course_progress.dart`) guarda aprovação, sequência, melhor porcentagem e data da última tentativa. Falta saber se foi **a primeira do dia** e quando a prova a frio passou.
- Dois campos opcionais novos. O `fromJson` ignora chave que não conhece, então o progresso antigo segue legível.
- **Formato:** `criterion: "10.2"` no exercício. Uma lista por capítulo mostra os quatro estados.
- **Autoavaliação:** marca nova, `zywny-check`, com uma pergunta, a gravação ao lado e "sim / ainda não". Nunca vira nota.
- "O dia" sai do `AppClock`, não de `DateTime.now()`.
- **Aceite:** passar na segunda tentativa do dia deixa o critério em "treinando".

**A22. Trilhas e curso (G).**
- **Curso:** um gerador que lê `lista.json` e os MusicXML e monta a pasta do curso, uma lição por capítulo, com os blocos dos exercícios. Fica no repositório do método, para a troca de um exemplo não quebrar o app. A saída passa no validador do Zywny.
- **Trilhas:** "Grade de acordes" e "Improviso" já estão no catálogo como "em breve" (`lib/training/training_catalog.dart`). J07 e J35 são os candidatos naturais. Cada trilha precisa de `SightTrack`, prévia dos passos à frente e botão "Use este exercício".
- **Direitos:** o curso só leva as peças originais e as de domínio público que o método já imprime.
- **Aceite:** o validador não acusa erro, com `--render`; todo `id` citado existe.

### 8.9 O que todo tipo novo precisa tocar

Vale para `improvise`, `comp-listen`, `performance`, `contrast`, `transpose-by-degree`, `transcribe` e `chart-hunt`. A lista saiu dos arquivos que o `target-notes` mudou.

1. **`fmt/`:** o tipo em `course_model.dart`, as chaves em `vocabulary.dart`, a leitura em `mark_parser.dart`, e um teste do leitor com os erros.
2. **`apr/`:** a classe do tipo, registrada em `exercise_kind.dart`, e o juiz puro (`TimedJudge` nos que têm tempo).
3. **Tela:** o cartão em `lib/course/ui/exercise_card.dart` e a tela da rodada, com BLoC e o design system.
4. **Validador:** `lib/course/course_render_check.dart`.
5. **Testes:** o juiz com gravações montadas, o aluno simulado, um curso em `test/fixtures/cursos/` e `course_coverage_test.dart`.
6. **Docs:** a seção em `docs/licoes/formato-v1.md` e a nota do assunto em `docs/contexto/`.

Conferir com `just tudo`, porque quase tudo mexe no `zywny-comum`, que outros apps usam.

### 8.10 Que adaptação cada exercício espera

| Exercício | Adaptações |
| --- | --- |
| J01, J03, J06, J08, J28 | nenhuma |
| J33 | nenhuma para começar; A09 para o V7 do menor |
| J02 | A15 |
| J04 | A09 |
| J05 | A06, A09 |
| J07 | A03, A04, A05, A06 |
| J09 | A04, A09 |
| J10 | A03, A04, A09, A13, A15 |
| J11, J12 | A06 |
| J13 | A01, A02, A15 |
| J14 | A01, A02, A20 |
| J15 | A02, A06, A10 |
| J16 | A01, A13 |
| J17 | A06, A10 |
| J18, J21, J22 | A06, A10 |
| J19 | A19 |
| J20 | A10, A15 |
| J23 | A07 (só o samba com base) |
| J24, J25 | A11 |
| J26 | A06, A07 |
| J27 | A01, A16 |
| J29 | A01, A13 |
| J30 | A20 |
| J31 | A15 |
| J32 | A14 |
| J34 | A08 |
| J35, J37 | A09, A12 |
| J36 | A12 |
| J38 | A17 |
| J39 | A18 |
| J40 | A08, A17, A18 |

A21 e A22 servem a todos.

### 8.11 Ordem das adaptações

Cada etapa já deixa exercícios utilizáveis.

1. **Corrigir o que mede errado:** A01, A02, A03. A D-EXE-SWING já está decidida (8.1); a A03 ainda depende da D-EXE-ACORDE.
2. **Base barata, muito uso:** A04, A05, A06, A09, A15. Libera J02, J04, J05, J07, J09, J11, J12 e J13.
3. **Curso e prova:** A21 e a primeira versão de A22, com os capítulos 1 a 13.
4. **Improviso e forma:** A11, A12. Libera J24, J25, J35, J36 e J37.
5. **Acompanhar e repertório:** A08, A10, A13, A16, A19.
6. **Estilos e harmonia avançada:** A07, A14, A20.
7. **Ouvido:** A17, A18.

## 9. O que fica fora do app

- **Cantar** o que se toca, falar enquanto toca, contar em voz alta.
- **Corpo:** postura, tensão, dedo usado, para onde se olha.
- **Gosto:** se o solo é bom, se a rearmonização emociona.
- **Tocar com gente.** A base do app não reage. O J19 treina ouvir um solista gravado, mas não substitui o critério 28.3.

Nesses casos o app pode gravar, tocar de volta, fazer **uma** pergunta concreta e registrar a data. Não deve dar nota.

## 10. Limites deste documento

- **Conferido rodando o código:** os moldes de voicing da B2 e a tabela 8.2, no validador. **Conferido só lendo o código:** a falta de swing na melodia (B1), o metrônomo, os compassos e os modos que não rodam.
- **Não testado:** nenhum exercício foi montado nem tocado no Zywny. Os números com **(c)** precisam de teste com alunos de níveis diferentes.
- **As adaptações da seção 8 são proposta.** Não mudei o Zywny nem testei as soluções. O tamanho P, M ou G é estimativa pela leitura do código.
- **O método ainda não traz** em dados, por partitura, a mão, o andamento-alvo nem os pré-requisitos. Hoje eles teriam de ser copiados deste documento à mão.
