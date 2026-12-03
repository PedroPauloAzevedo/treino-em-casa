# Manual atualizado: o que mudou

`manual-atualizado.html` é uma cópia de `index.html` com a nova base de conhecimento (relatório científico de dez/2026).
O `index.html` original não foi alterado.

## Treino

| | Original | Atualizado |
|---|---|---|
| Força A (segunda) | agachar, flexão, elevação pélvica, bird dog, remada, alongamento, respiração | igual (agora mostra os padrões cobertos) |
| Força B (quinta) | repetia agachar, flexão e elevação pélvica + dead bug, prancha, remada | **agachamento dividido**, **desenvolvimento unilateral**, **dobradiça de quadril (terra romeno)**, remada, **prancha lateral**, respiração (dead bug e **panturrilha em pé** foram para a quarta) |
| Sábado | caminhada leve | + intervalos moderados opcionais a partir da fase 3 (20–30s rápido / 60–90s leve, esforço 5–6/10) |

A Força B passa a cobrir padrões que faltavam: unilateral de pernas, dobradiça de quadril, empurrar vertical,
anti-flexão lateral e panturrilha (relatório, seções 2 e 7.3). Os exercícios novos têm passos, respiração, erros,
cuidados, músculos e 3 a 5 níveis de progressão, e **animação 3D** no mesmo padrão das antigas (veja "Animações").

## Semana reequilibrada (resistência e mobilidade)

Antes, a quinta tinha 8 exercícios e a quarta tinha 3. Terça e sexta eram iguais. Os mesmos alongamentos parados se
repetiam: quadril 4×, borboleta e panturrilha 3×. Não havia mobilidade de tornozelo, ombro ou coluna, nem treino de
equilíbrio, e o sábado "Resistência" era só caminhada e alongamento.

| Dia | Antes | Agora | Itens |
|---|---|---|---|
| Seg — Força A | — | sem mudança | 7 |
| Ter | gato-vaca, quadril, borboleta, criança, panturrilha, respiração | **Mobilidade: quadril e tornozelo** — gato-vaca, **tornozelo na parede**, quadril, borboleta, panturrilha, respiração | 6 |
| Qua | gato-vaca, criança, respiração (3) | **Controle e equilíbrio (leve)** — gato-vaca, tornozelo, **apoio em uma perna**, dead bug (vindo da quinta), elevação de panturrilha (vinda da quinta), respiração | 6 |
| Qui — Força B | 8 itens | dividido, desenvolvimento, dobradiça, remada, prancha lateral, respiração (igual ao modelo B do relatório) | 6 |
| Sex | igual à terça | **Mobilidade: coluna e ombros** — gato-vaca, **rotação torácica (livro aberto)**, **deslizamento na parede**, quadril, criança, respiração | 6 |
| Sáb | caminhada + 5 itens | **Força C (corpo inteiro)** — gato-vaca, **sentar e levantar**, **flexão na parede**, **elevação pélvica**, **prancha lateral**, quadril, respiração | 7 |
| Dom | — | sem mudança | 2 |

- A força fica em dias não seguidos: segunda (A), quinta (B) e sábado (C), com pelo menos 48h entre eles. A quarta
  usa só carga baixa (dead bug, panturrilha, equilíbrio), para não atrapalhar a Força B.
- O sábado mistura exercícios isolados mais pesados (os básicos da Força A e a prancha lateral da B) com o gato-vaca
  no início e o alongamento no fim. Assim, agachar, empurrar, extensão de quadril, puxar e prancha lateral aparecem
  2 vezes por semana. Nas semanas 1 a 4, 1 série de cada basta. O sábado conta como dia de força: a semana está
  cumprida com 2 dos 3 dias de força.
- O circuito de resistência (várias estações seguidas) foi retirado: era muita coisa de uma vez e fugia do padrão
  dos outros dias. A caminhada de sábado mantém os intervalos moderados opcionais a partir da fase 3.
- Os novos itens de mobilidade são **dinâmicos**, como o relatório pede na seção 4. O alongamento parado fica no fim
  dos dias de mobilidade e do sábado.
- Novos níveis: apoio sem a mão, caminhada calcanhar-ponta, alcance em uma perna, flexão plus na parede e rotação
  externa com elástico (sem ancoragem).
- A tabela da semana fica na `BASE_CONHECIMENTO.md` (a caixa no manual foi retirada).

## Progressão (seção 7.1)

- Ao marcar "Feito" num exercício de força, o cartão pergunta **"Como foi?"**: topo da faixa, dentro da faixa,
  difícil ou dor.
- Sugere evoluir quando o topo da faixa sai com técnica válida em **2 sessões seguidas** (antes: 6 sessões
  em qualquer condição). Se você não responder, continua a regra antiga das 6 sessões.
- **Dor** na última sessão, ou **2 sessões difíceis seguidas**, gera um aviso para reduzir, com um botão para voltar
  um nível.
- O texto explica: mudar uma variável por vez, voltar ao início da faixa depois de evoluir, critérios de repetição
  válida, nenhuma regra fixa de "+10% por semana".

## Textos

- **Retirados do manual** (o conteúdo foi preservado na `BASE_CONHECIMENTO.md`):
  - os textos de abertura de "Condicionamento em casa" (ficou só o título e o botão de tela ligada);
  - "Antes de começar";
  - "Regras de todos os dias";
  - "Equilíbrio da semana";
  - o parágrafo inicial de "Fontes e limites".
- **Segurança:** sinais de emergência (SAMU 192), sinais musculoesqueléticos e lombares para avaliação, dor muscular
  tardia.
- **Padrão e confiança:** cada exercício mostra o padrão de movimento e a confiança da evidência.
- **Fontes e limites:** agora é **uma única "Base de conhecimento"**, com como ler a evidência, limites e as
  referências antigas e novas juntas, por tema (diretrizes, força, biomecânica e condicionamento, segurança, saúde
  sexual/pélvica/sono/nutrição, execução, modelo 3D).

## Documentos

- `BASE_CONHECIMENTO.md` — base consolidada, pronta para o Notion. Reúne:
  - princípios;
  - semana e fases;
  - regras de progressão;
  - segurança e triagem;
  - escala de evidência e limites;
  - catálogo completo dos 21 exercícios (execução, músculos, doses por fase, níveis, confiança);
  - referências.
- `ANIMACOES_PENDENTES.md` — briefing usado para criar as animações dos exercícios novos (concluído).
- `ferramentas/` — os geradores. `gerar_copia.py index.html manual-atualizado.html` recria a cópia.
  `gerar_base_md.py manual-atualizado.html` gera o catálogo, que se junta a `base_cabecalho.md`.
  Para recriar a cópia, rode `gerar_copia.py` e depois `aplicar_animacoes.py manual-atualizado.html`. O script das
  animações está no branch `claude/animacoes-entrega`, na pasta `entrega/treino-em-casa/`. Se rodar só o
  `gerar_copia.py`, as animações novas somem.

## Animações

As animações dos exercícios novos foram feitas no repositório do manual anatômico, a partir de
`ANIMACOES_PENDENTES.md`, e aplicadas com `aplicar_animacoes.py` (entrega no branch `claude/animacoes-entrega`,
commit `38c5683`).

- **9 animações novas:** dobradiça de quadril, agachamento dividido, desenvolvimento, prancha lateral, elevação de
  panturrilha, apoio em uma perna, tornozelo na parede (terça e quarta), deslizamento na parede e rotação torácica.
  Seguem o padrão das antigas: animação de 72 quadros, quadro parado "Início / Ponto final" ao tocar, e versão parada
  para quem pede menos movimento.
- Cada cartão novo ganhou a legenda de cores e a lista "Músculos destacados na animação", iguais ao que a animação
  pinta.
- **Diferenças em relação ao briefing:** o desenvolvimento usa um halter leve. O apoio em uma perna usa a ponta dos
  dedos numa bancada (o título do cartão ainda diz "mão na parede"; os passos dizem "parede ou bancada"). A prancha
  lateral é vista mais de cima, para mostrar o oblíquo.
- O arquivo passou de 4,2 para 6,9 MB.

## Técnico

- O progresso fica em `manual-anatomico-v2:dados`. Na primeira abertura, ele copia o do original, só lendo.
  Depois disso, os dois não se misturam, e o original nunca é alterado.
- Os dados do app (JSON) ganharam `split`, `press`, `hinge`, `lateral`, `calfraise`, `tornozelo`, `equilibrio`, `toracica`, `ombro`, `padroes`,
  `sessoes_topo_para_sugerir` e `caminhada_por_fase.sabado`.
- Atenção: no site publicado, o service worker (`sw.js`) responde toda navegação com `index.html`. Por isso, para
  comparar, abra o arquivo direto, sem passar pelo app instalado.
