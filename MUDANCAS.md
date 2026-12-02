# Manual atualizado: o que mudou

`manual-atualizado.html` é uma cópia de `index.html` com a nova base de conhecimento (relatório científico de dez/2026).
O `index.html` original não foi alterado.

## Treino

| | Original | Atualizado |
|---|---|---|
| Força A (segunda) | agachar, flexão, elevação pélvica, bird dog, remada, alongamento, respiração | igual (agora mostra os padrões cobertos) |
| Força B (quinta) | repetia agachar, flexão e elevação pélvica + dead bug, prancha, remada | **agachamento dividido**, **desenvolvimento unilateral**, **dobradiça de quadril (terra romeno)**, remada, dead bug, **prancha lateral**, **panturrilha em pé**, respiração |
| Sábado | caminhada leve | + intervalos moderados opcionais a partir da fase 3 (20–30s rápido / 60–90s leve, esforço 5–6/10) |

A Força B passa a cobrir padrões que faltavam: unilateral de pernas, dobradiça de quadril, empurrar vertical,
anti-flexão lateral e panturrilha (relatório, seções 2 e 7.3). Os 5 exercícios novos têm passos, respiração, erros,
cuidados, músculos e 3 a 5 níveis de progressão, mas **ainda não têm animação 3D** (aparece uma caixa listrada).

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
- Os dados do app (JSON) ganharam `split`, `press`, `hinge`, `lateral`, `calfraise`, `padroes`,
  `sessoes_topo_para_sugerir` e `caminhada_por_fase.sabado`.
- Atenção: no site publicado, o service worker (`sw.js`) responde toda navegação com `index.html`. Por isso, para
  comparar, abra o arquivo direto, sem passar pelo app instalado.
