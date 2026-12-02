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
cuidados, músculos e 3 a 5 níveis de progressão, mas **ainda não têm animação 3D** (aparece uma caixa listrada).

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
| Sáb | caminhada + 5 itens | **circuito de resistência** (6 a 8 estações de 30s, esforço 5–6/10) + gato-vaca, quadril, borboleta, panturrilha, respiração | 6 |
| Dom | — | sem mudança | 2 |

- A força pesada continua em dias não seguidos (segunda e quinta). A quarta usa só carga baixa (dead bug,
  panturrilha, equilíbrio), para não atrapalhar a Força B.
- Os novos itens de mobilidade são **dinâmicos**, como o relatório pede na seção 4. O alongamento parado fica no fim
  dos dias de mobilidade e resistência.
- O circuito segue a seção 5. As doses sobem por fase: de 1 volta opcional até 2 a 3 voltas. Da fase 4 em diante, há
  "intervalos vigorosos" opcionais, só para quem já se adaptou.
- Novos níveis: apoio sem a mão, caminhada calcanhar-ponta, alcance em uma perna, flexão plus na parede e rotação
  externa com elástico (sem ancoragem).
- Nova caixa **Equilíbrio da semana**, logo após as regras do dia.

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

- Intro: aviso de que o material não é prescrição e não libera exercício.
- Nova seção **Antes de começar**: triagem rápida (um "sim" não proíbe, mas pede conversa com um profissional) e
  checklist de equipamento e ambiente (elástico, ancoragem, degrau, carga).
- Regras do dia: aquecimento de 5 a 10min, 1 a 3 repetições em reserva, falha desnecessária, alongamento longo no fim,
  teste da fala moderado e vigoroso.
- Segurança: sinais de emergência (SAMU 192), sinais musculoesqueléticos e lombares para avaliação, dor muscular tardia.
- Cada exercício mostra o **padrão de movimento** e a **confiança** da evidência.
- Fontes: escala de evidência, limites do conhecimento e as referências novas do relatório.

## Técnico

- O progresso fica em `manual-anatomico-v2:dados`. Na primeira abertura, ele copia o do original, só lendo.
  Depois disso, os dois não se misturam, e o original nunca é alterado.
- Os dados do app (JSON) ganharam `split`, `press`, `hinge`, `lateral`, `calfraise`, `tornozelo`, `equilibrio`, `toracica`, `ombro`, `circuito`, `padroes`,
  `sessoes_topo_para_sugerir` e `caminhada_por_fase.sabado`.
- Atenção: no site publicado, o service worker (`sw.js`) responde toda navegação com `index.html`. Por isso, para
  comparar, abra o arquivo direto, sem passar pelo app instalado.
