# Animações 3D pendentes

> **Concluído.** As animações foram criadas e aplicadas no `manual-atualizado.html` (veja a seção "Animações" de
> `MUDANCAS.md`). Este briefing fica como registro de como elas foram especificadas.

Briefing para uma sessão dedicada a criar as animações que faltam no `manual-atualizado.html`. São **10 movimentos**
que hoje aparecem com uma caixa listrada ("Exercício novo desta versão: ainda sem animação 3D").

A ordem sugerida segue o impacto: primeiro os exercícios de força, depois mobilidade e controle.

| # | ID (`data-ex`) | Exercício | Dia | Prioridade |
|---|---|---|---|---|
| 1 | `hinge` | Dobradiça de quadril com mochila (terra romeno) | Qui | Alta: técnica mais delicada |
| 2 | `split` | Agachamento dividido com apoio | Qui | Alta |
| 3 | `press` | Desenvolvimento unilateral leve (sentado) | Qui | Alta |
| 4 | `lateral` | Prancha lateral com joelhos | Qui | Alta |
| 5 | `calfraise` | Elevação de panturrilha em pé | Qua | Média |
| 6 | `equilibrio` | Apoio em uma perna com a mão na parede | Qua | Média |
| 7 | `tornozelo` | Mobilidade de tornozelo (joelho em direção à parede) | Ter, Qua | Média |
| 8 | `ombro` | Deslizamento na parede (ombros e escápulas) | Sex | Média |
| 9 | `toracica` | Rotação torácica deitado de lado (livro aberto) | Sex | Média |
| 10 | `circuito` | Circuito de resistência | Sáb | Baixa: ver nota |

---

## Padrão técnico (copiar das animações existentes)

Medido no `index.html` atual (animação `anim-squat`):

| Item | Valor |
|---|---|
| Animação | WebP animado, **480 × 404 px**, **72 quadros × 80 ms** (≈ 5,8 s), loop infinito |
| Quadro "parado" | PNG **480 × 210 px**, dois painéis lado a lado: **"Início"** e **"Ponto final"** (legendas embaixo) |
| Movimento reduzido | o mesmo PNG, usado em `@media (prefers-reduced-motion: reduce)` |
| Fundo | claro (`#f6f7f8`), sombra suave no chão, sem cenário além dos objetos de apoio |
| Boneco | MakeHuman / MPFB2 (CC0), cinza, sem roupa e sem detalhes íntimos; massa dos segmentos por de Leva (1996) para checar o equilíbrio da pose |
| Câmera | quase sempre **vista lateral esquerda**; ajustar (3/4, de frente, por trás e de cima) quando a lateral esconde o movimento |
| Embutido | base64 dentro do HTML (o app funciona offline), em três regras CSS por exercício |

### Cores dos músculos (não mudar: são a legenda do app)

| Papel | Cor | Uso |
|---|---|---|
| Principal | `#C64940` (vermelho) | produz o movimento |
| Auxiliar | `#DB873B` (laranja) | ajuda |
| Estabilizador | `#E3B23C` (amarelo) | segura a postura |
| Alongado | `#397DBA` (azul) | região alongada |

A cor é didática e fixa: não muda com o esforço e não representa EMG. Músculo profundo (por exemplo, sóleo sob o
gastrocnêmio, quadrado lombar, serrátil sob o braço) pode aparecer por transparência ou num quadro "esquema", como já
acontece com o diafragma na respiração.

### Como encaixar no manual

1. Gerar as 3 regras CSS no mesmo formato das existentes, no bloco `<style>`:
   ```css
   .anim-hinge{background-image:url(data:image/webp;base64,...)}
   .anim-hinge.parado{background-image:url(data:image/png;base64,...)}
   @media (prefers-reduced-motion: reduce){.anim-hinge{background-image:url(data:image/png;base64,...)}}
   ```
2. Em cada cartão do exercício (`<details class="item" id="<dia>-<id>" data-ex="<id>">`), trocar
   ```html
   <div class="anim pendente" role="img" aria-label="Sem animação para ...">Exercício novo desta versão: ...</div>
   ```
   por
   ```html
   <div class="anim anim-<id>" data-anim role="img" aria-label="Animação 3D, ..."></div>
   ```
   O `data-anim` liga o toque para pausar. Os textos de `aria-label` prontos estão em cada ficha abaixo.
   Atenção: `tornozelo` aparece em dois dias (terça e quarta).
3. Na lista "Músculos e objetivo", trocar `aria-label="Músculos envolvidos"` por
   `aria-label="Músculos destacados na animação"` e conferir se as cores batem com a animação.
4. Apagar a frase "Os exercícios novos desta versão ainda não têm animação." do rodapé de Fontes e limites, quando todas
   estiverem prontas.
5. Origem do manual: o README diz que os arquivos deste repositório são gerados por um **repositório privado**. Se as
   animações forem produzidas lá, o mais seguro é integrá-las no gerador privado e levar junto as mudanças descritas em
   `MUDANCAS.md`.

Toda animação mostra o **nível 1** do exercício. O app avisa isso quando a pessoa escolhe outro nível ("A animação
abaixo mostra o nível 1").

---

## 1. Dobradiça de quadril com mochila (terra romeno) — `hinge`

- **Câmera:** vista lateral esquerda, à altura do quadril. É a única vista em que dá para ver a coluna e a distância
  da carga às pernas.
- **Objetos:** mochila fechada segurada pelas alças com as duas mãos, à frente das coxas (≈ 4 a 6 kg visuais).
- **Pose inicial:** em pé, pés na largura do quadril, joelhos levemente dobrados (≈ 15°), braços estendidos e mochila
  encostada nas coxas, coluna neutra.
- **Fases (≈ 5,8 s):**
  1. 0–0,8 s — Em pé, inspira e firma o abdômen.
  2. 0,8–2,6 s — Desce: quadril vai **para trás** (deslocamento horizontal visível), tronco inclina até ≈ 45–60° em
     relação à vertical. Joelhos quase sem mudar (15° → 20–25°), mochila desliza rente às coxas até a altura dos
     joelhos ou pouco abaixo.
  3. 2,6–3,1 s — Pausa curta no ponto mais baixo, coluna ainda neutra.
  4. 3,1–4,9 s — Expira e volta estendendo o quadril (quadril vai à frente), mochila rente às pernas.
  5. 4,9–5,8 s — Em pé, **sem** inclinar o tronco para trás no topo.
- **Músculos:** principal: glúteo máximo, isquiotibiais (bíceps femoral), isquiotibiais (semitendíneo/semimembranáceo);
  auxiliar: adutor magno; estabilizador: eretores da espinha, reto abdominal.
- **Não mostrar:** costas arredondando, mochila longe do corpo, joelhos dobrando como num agachamento, hiperextensão no topo.
- **Quadro parado:** Início = em pé com a mochila nas coxas; Ponto final = tronco inclinado, mochila na altura dos joelhos.
- **aria-label:** `Animação 3D, vista lateral esquerda, de dobradiça de quadril com mochila. Fases: Em pé, joelhos levemente dobrados; Inspire: leve o quadril para trás com as costas retas; Mochila na altura dos joelhos; Expire: estenda o quadril e suba; Em pé, sem inclinar para trás. Em destaque como principal: Glúteo máximo, Isquiotibiais (bíceps femoral), Isquiotibiais (semitendíneo/semimembranáceo). Em destaque como auxiliar: Adutor magno. Em destaque como estabilizador: Eretores da espinha, Reto abdominal.`

## 2. Agachamento dividido com apoio — `split`

- **Câmera:** vista lateral esquerda, levemente de frente (≈ 20°), para ver o joelho da frente alinhado ao pé.
- **Objetos:** parede à direita do boneco (fundo da cena) ou encosto de cadeira, com a mão direita apoiada.
- **Pose inicial:** passo longo, **perna esquerda à frente**, pé de trás apoiado na ponta, pés na largura do quadril,
  tronco levemente inclinado à frente.
- **Fases:**
  1. 0–0,8 s — Posição dividida, mão na parede.
  2. 0,8–2,6 s — Inspira e desce **na vertical**: joelho de trás vai em direção ao chão (para a 5–10 cm do chão),
     joelho da frente a ≈ 90°, joelho sobre o meio do pé.
  3. 2,6–3,0 s — Pausa breve embaixo.
  4. 3,0–4,8 s — Expira e sobe empurrando com o pé da frente.
  5. 4,8–5,8 s — Topo, pelve nivelada (não termina com a perna da frente travada).
- **Músculos:** principal: quadríceps (reto femoral), quadríceps (vasto lateral), glúteo máximo (da perna da frente);
  auxiliar: adutores, isquiotibiais (bíceps femoral); estabilizador: glúteo médio, oblíquo externo.
- **Não mostrar:** joelho da frente caindo para dentro, tronco girando, impulso com a perna de trás, joelho de trás batendo no chão.
- **Quadro parado:** Início = posição dividida em cima; Ponto final = embaixo.
- **aria-label:** `Animação 3D, vista lateral esquerda, levemente de frente, de agachamento dividido com apoio. Fases: Passo longo, mão na parede; Inspire: desça o joelho de trás na vertical; Pausa breve embaixo; Expire: suba empurrando com o pé da frente; Topo, pelve nivelada. Em destaque como principal: Quadríceps (reto femoral), Quadríceps (vasto lateral), Glúteo máximo. Em destaque como auxiliar: Adutores, Isquiotibiais (bíceps femoral). Em destaque como estabilizador: Glúteo médio, Oblíquo externo.`

## 3. Desenvolvimento unilateral leve (sentado) — `press`

- **Câmera:** de frente, levemente pela esquerda (≈ 30°), para ver que o tronco **não inclina** para o lado. A lateral
  pura esconde isso.
- **Objetos:** cadeira firme sem braços; mochila pequena segurada pela alça de cima na **mão direita** (ou halter leve).
- **Pose inicial:** sentado, pés no chão, tronco ereto, mochila na altura do ombro direito, cotovelo um pouco à frente
  do corpo (plano da escápula, ≈ 30° à frente do plano lateral). Mão esquerda na coxa.
- **Fases:**
  1. 0–0,8 s — Sentado, carga no ombro.
  2. 0,8–2,4 s — Expira e empurra para cima até o braço quase estender (sem travar), sem inclinar o tronco.
  3. 2,4–2,8 s — Breve pausa em cima.
  4. 2,8–4,8 s — Inspira e desce devagar até a altura do ombro.
  5. 4,8–5,8 s — Pausa embaixo (a série faz todas de um lado; a animação mostra só o direito).
- **Músculos:** principal: deltoide anterior, deltoide lateral, tríceps braquial; auxiliar: trapézio superior,
  serrátil anterior; estabilizador: oblíquo externo, reto abdominal.
- **Não mostrar:** lombar arqueando, tronco inclinando para a esquerda, punho dobrado para trás, ombro encolhido.
- **Quadro parado:** Início = carga no ombro; Ponto final = braço estendido acima da cabeça.
- **aria-label:** `Animação 3D, vista de frente, levemente pela esquerda, de desenvolvimento unilateral leve. Fases: Sentado, mochila na altura do ombro direito; Expire: empurre para cima sem inclinar o tronco; Breve pausa em cima; Inspire: desça devagar; Carga de volta ao ombro. Em destaque como principal: Deltoide anterior, Deltoide lateral, Tríceps braquial. Em destaque como auxiliar: Trapézio superior, Serrátil anterior. Em destaque como estabilizador: Oblíquo externo, Reto abdominal.`

## 4. Prancha lateral com joelhos — `lateral`

- **Câmera:** de frente para o abdômen do boneco (o boneco deitado sobre o lado **direito**, de frente para a câmera),
  levemente de cima. Assim se vê a linha cabeça–quadril–joelhos e se a pelve cai.
- **Objetos:** colchonete.
- **Pose inicial:** deitado de lado, antebraço direito no chão com o cotovelo sob o ombro, joelhos dobrados ≈ 90°
  (pés para trás), quadril no chão, mão esquerda na cintura.
- **Fases:**
  1. 0–0,8 s — Deitado de lado, apoio no antebraço.
  2. 0,8–2,0 s — Eleva o quadril até alinhar cabeça, tronco e joelhos.
  3. 2,0–4,6 s — Sustenta respirando: a respiração pode aparecer como leve movimento do abdômen.
  4. 4,6–5,4 s — Desce devagar.
  5. 5,4–5,8 s — Relaxa.
- **Músculos:** principal: oblíquo externo, quadrado lombar; auxiliar: glúteo médio; estabilizador: reto abdominal,
  deltoide lateral (ombro de apoio). O quadrado lombar é profundo: mostrar por transparência.
- **Não mostrar:** pelve caindo ou rodando para trás, ombro de apoio encolhido.
- **Quadro parado:** Início = deitado de lado; Ponto final = quadril elevado e alinhado.
- **aria-label:** `Animação 3D, vista de frente, levemente de cima, de prancha lateral com joelhos. Fases: Deitado de lado, apoio no antebraço; Eleve o quadril até alinhar cabeça e joelhos; Sustente respirando; Desça devagar; Relaxe. Em destaque como principal: Oblíquo externo, Quadrado lombar. Em destaque como auxiliar: Glúteo médio. Em destaque como estabilizador: Reto abdominal, Deltoide lateral.`

## 5. Elevação de panturrilha em pé — `calfraise`

- **Câmera:** vista lateral esquerda, levemente por trás (como o alongamento de panturrilha existente), câmera baixa
  (altura do joelho) para o tornozelo aparecer bem.
- **Objetos:** parede à frente do boneco; mãos apoiadas na altura do peito.
- **Pose inicial:** em pé de frente para a parede, pés na largura do quadril, calcanhares no chão, joelhos estendidos sem travar.
- **Fases:**
  1. 0–0,8 s — Em pé, mãos na parede.
  2. 0,8–2,0 s — Sobe na ponta dos pés (flexão plantar ≈ 30–40°), tornozelo alinhado (sem virar para fora).
  3. 2,0–2,8 s — Pausa de 1 s no alto.
  4. 2,8–5,0 s — Desce **devagar** (≈ 2 s) até o calcanhar tocar o chão.
  5. 5,0–5,8 s — Pausa embaixo, sem quicar.
- **Músculos:** principal: gastrocnêmio; auxiliar: sóleo (por transparência); estabilizador: fibulares.
- **Não mostrar:** quicar, tornozelo virando para fora ou para dentro, corpo inclinando para a parede.
- **Quadro parado:** Início = calcanhares no chão; Ponto final = na ponta dos pés.
- **aria-label:** `Animação 3D, vista lateral esquerda, levemente por trás, de elevação de panturrilha em pé. Fases: Em pé, mãos na parede; Suba na ponta dos pés; Pausa de 1 segundo no alto; Desça devagar até o calcanhar tocar o chão; Pausa sem quicar. Em destaque como principal: Gastrocnêmio. Em destaque como auxiliar: Sóleo. Em destaque como estabilizador: Fibulares.`

## 6. Apoio em uma perna com a mão na parede — `equilibrio`

- **Câmera:** de frente (o boneco de frente para a câmera), parede à direita do boneco. A vista frontal mostra o que
  importa: **quadril nivelado**.
- **Objetos:** parede ou bancada à direita, com a ponta dos dedos da mão direita apoiada.
- **Pose inicial:** em pé, pés na largura do quadril, olhar à frente.
- **Fases:**
  1. 0–0,8 s — Em pé, dedos na parede.
  2. 0,8–1,6 s — Transfere o peso para a perna direita e tira o pé esquerdo alguns centímetros do chão (joelho
     esquerdo levemente dobrado).
  3. 1,6–4,6 s — Sustenta: pequenas oscilações muito sutis no tornozelo (realismo), quadril nivelado.
  4. 4,6–5,4 s — Apoia o pé de volta.
  5. 5,4–5,8 s — Em pé.
- **Músculos:** principal: glúteo médio (perna de apoio); auxiliar: fibulares, sóleo; estabilizador: oblíquo externo.
- **Não mostrar:** quadril caindo para o lado da perna livre (sinal de Trendelenburg), joelho de apoio travado, peso
  apoiado na mão.
- **Quadro parado:** Início = dois pés no chão; Ponto final = em uma perna.
- **aria-label:** `Animação 3D, vista de frente, de apoio em uma perna com a mão na parede. Fases: Em pé, ponta dos dedos na parede; Transfira o peso e tire um pé do chão; Sustente com o quadril nivelado; Apoie o pé de volta; Em pé. Em destaque como principal: Glúteo médio. Em destaque como auxiliar: Fibulares, Sóleo. Em destaque como estabilizador: Oblíquo externo.`

## 7. Mobilidade de tornozelo (joelho em direção à parede) — `tornozelo`

- **Câmera:** vista lateral esquerda, câmera baixa, para mostrar o calcanhar **parado no chão** e a canela avançando.
- **Objetos:** parede à frente, com as mãos apoiadas.
- **Pose inicial:** de frente para a parede, pé esquerdo à frente a ≈ 10–12 cm (um palmo) da parede, pé direito atrás
  como apoio, mãos na parede.
- **Fases:**
  1. 0–0,8 s — Posição inicial.
  2. 0,8–2,4 s — Leva o joelho esquerdo à frente em direção à parede, na linha do segundo dedo; a canela inclina
     (dorsiflexão ≈ 35–40°), o calcanhar **não sai do chão**.
  3. 2,4–2,9 s — Joelho perto ou encostando na parede.
  4. 2,9–4,6 s — Volta devagar.
  5. 4,6–5,8 s — Pausa e repete o ritmo (é um movimento contínuo, não sustentação).
- **Músculos:** alongado: sóleo, gastrocnêmio (azul); auxiliar: tibial anterior; estabilizador: quadríceps (reto femoral).
- **Não mostrar:** calcanhar levantando, joelho caindo para dentro.
- **Quadro parado:** Início = canela vertical; Ponto final = joelho à frente, perto da parede.
- **aria-label:** `Animação 3D, vista lateral esquerda, de mobilidade de tornozelo. Fases: De frente para a parede, pé a um palmo dela; Leve o joelho em direção à parede sem tirar o calcanhar do chão; Joelho perto da parede; Volte devagar; Repita em ritmo lento. Em destaque como alongado: Sóleo, Gastrocnêmio. Em destaque como auxiliar: Tibial anterior. Em destaque como estabilizador: Quadríceps (reto femoral).`

## 8. Deslizamento na parede (ombros e escápulas) — `ombro`

- **Câmera:** por trás e levemente de lado (3/4 posterior esquerda), para ver as **escápulas** deslizando e girando.
  De frente a parede esconderia tudo.
- **Objetos:** parede à frente.
- **Pose inicial:** de frente para a parede, um pé à frente, antebraços apoiados na parede na altura dos ombros, mãos
  na largura dos ombros, cotovelos dobrados ≈ 90°.
- **Fases:**
  1. 0–0,8 s — Antebraços na parede na altura dos ombros.
  2. 0,8–2,6 s — Expira e desliza os antebraços para cima em leve "V" (≈ 120–140° de elevação, no plano da escápula);
     as escápulas giram para cima e se afastam levemente (protração suave), **sem** os ombros subirem em direção às orelhas.
  3. 2,6–3,0 s — Breve pausa em cima.
  4. 3,0–4,8 s — Inspira e desce devagar.
  5. 4,8–5,8 s — Volta à posição inicial.
- **Músculos:** principal: serrátil anterior, trapézio inferior; auxiliar: deltoide anterior; estabilizador: reto abdominal.
- **Não mostrar:** ombros encolhidos, lombar arqueando, braços subindo além do conforto.
- **Quadro parado:** Início = antebraços na altura dos ombros; Ponto final = braços em "V" no alto.
- **aria-label:** `Animação 3D, vista por trás e de lado, de deslizamento na parede. Fases: Antebraços na parede na altura dos ombros; Expire: deslize os braços para cima em V, escápulas girando; Breve pausa em cima; Inspire: desça devagar; Posição inicial. Em destaque como principal: Serrátil anterior, Trapézio inferior. Em destaque como auxiliar: Deltoide anterior. Em destaque como estabilizador: Reto abdominal.`

## 9. Rotação torácica deitado de lado (livro aberto) — `toracica`

- **Câmera:** de cima e um pouco dos pés (vista superior oblíqua), para ver o peito girando para o teto e os joelhos
  **parados juntos**.
- **Objetos:** colchonete; pequena almofada entre os joelhos.
- **Pose inicial:** deitado sobre o lado **direito**, quadril e joelhos dobrados ≈ 90° à frente, braços estendidos à
  frente na altura do ombro, palmas juntas, cabeça apoiada.
- **Fases:**
  1. 0–0,8 s — Posição inicial, mãos juntas.
  2. 0,8–2,8 s — Expira e abre o braço esquerdo em arco por cima, girando o peito para o teto; a cabeça acompanha a mão.
     A rotação do tórax é de ≈ 60–90° (sem obrigar o ombro a tocar o chão).
  3. 2,8–3,4 s — Pausa aberto.
  4. 3,4–5,2 s — Inspira e volta o braço em arco até juntar as mãos.
  5. 5,2–5,8 s — Pausa.
- **Músculos:** alongado: peitoral maior, oblíquo externo (azul); auxiliar: romboides e trapézio médio.
- **Não mostrar:** pelve girando junto, joelhos se separando, braço forçado até o chão.
- **Quadro parado:** Início = mãos juntas; Ponto final = braço aberto e peito para o teto.
- **aria-label:** `Animação 3D, vista de cima, de rotação torácica deitado de lado. Fases: Deitado de lado, joelhos dobrados, mãos juntas; Expire: abra o braço de cima girando o peito para o teto; Pausa aberto; Inspire: volte o braço em arco; Mãos juntas. Em destaque como alongado: Peitoral maior, Oblíquo externo. Em destaque como auxiliar: Romboides e trapézio médio.`

## 10. Circuito de resistência — `circuito`

Não é um movimento único: são 6 a 8 estações de 30 s (marcha rápida, sentar e levantar, flexão na parede, subida no
degrau baixo, remada com mochila, passo lateral com braços; da fase 3 em diante, avanço com apoio e escalador lento
com as mãos na bancada). Uma animação de 5,8 s não ensina isso bem. Opções, da mais simples à mais trabalhosa:

1. **Recomendado:** não animar o circuito. Trocar a caixa listrada por uma **lista ilustrada de estações**, com
   miniaturas das animações já existentes (sentar e levantar, flexão na parede, remada) e das novas mais simples.
2. Criar só as estações sem animação no manual: **marcha rápida no lugar**, **passo lateral com braços**
   (polichinelo sem salto) e **escalador lento com mãos na bancada**, no mesmo padrão 480 × 404, e montar o cartão do
   circuito como sequência de miniaturas.
3. Uma animação longa encadeando as estações (fora do padrão de 72 quadros; pesa mais no HTML).

Se optar pela 2, especificações rápidas:

- **Marcha rápida no lugar:** vista lateral esquerda; joelhos sobem até ≈ 60–70° de flexão de quadril, braços
  alternados, tronco ereto. Principal: flexores do quadril (iliopsoas), quadríceps; estabilizador: reto abdominal.
- **Passo lateral com braços:** vista de frente; passo lateral com uma perna enquanto os braços sobem em arco até
  acima da cabeça, volta e alterna, **sem salto**. Principal: glúteo médio, deltoide lateral; auxiliar: quadríceps.
- **Escalador lento com mãos na bancada:** vista lateral esquerda; mãos numa bancada firme, corpo inclinado e
  alinhado; um joelho vem em direção ao peito e volta, alterna devagar. Principal: reto abdominal, flexores do quadril
  (iliopsoas); estabilizador: deltoide anterior, oblíquo externo.

---

## Checklist de revisão de cada animação

- [ ] A pose de cada fase bate com os passos escritos no cartão (texto em `manual-atualizado.html` e em `BASE_CONHECIMENTO.md`).
- [ ] O boneco não perde o equilíbrio: centro de massa sobre a base de apoio (checagem de de Leva).
- [ ] As cores dos músculos batem com a lista "Músculos e objetivo" do cartão.
- [ ] Nenhum dos erros da linha "Evite" aparece na animação.
- [ ] O PNG parado tem as legendas "Início" e "Ponto final".
- [ ] O tamanho do HTML continua razoável (cada animação existente tem cerca de 150–350 kB em base64).
- [ ] A técnica é revisada por profissional de educação física ou fisioterapia antes de virar a versão oficial. O
      rodapé do manual avisa que isso ainda não foi feito.
