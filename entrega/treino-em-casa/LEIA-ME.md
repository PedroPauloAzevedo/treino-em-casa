# Animações dos exercícios novos (para o manual do treino-em-casa)

Feitas a partir de `ANIMACOES_PENDENTES.md`, no mesmo pipeline e padrão das 13 animações existentes (Blender +
MakeHuman CC0, cinemática validada). Padrão técnico conferido nos 9: WebP 480 × 404, 72 quadros × 80 ms, repetição
infinita; quadro parado PNG 480 × 210 com "Início" e "Ponto final"; cores fixas da legenda.

## Arquivos

| Arquivo | O que é |
|---|---|
| `animacoes_novas.css` | 27 regras (3 por exercício: animação, `.parado`, movimento reduzido), imagens em base64 (2,6 MB) |
| `textos.json` | texto alternativo, legenda de cores e lista "Músculos destacados na animação" de cada exercício |
| `aplicar_animacoes.py` | encaixa tudo no HTML (só biblioteca padrão do Python; rodar de novo não duplica nada) |
| (imagens soltas WebP/PNG) | ficam no repositório do manual anatômico, em `assets/webp/` e `assets/posters/` |

## Como aplicar

```bash
python3 aplicar_animacoes.py caminho/para/manual-atualizado.html
```

Resultado esperado: 9 exercícios com animação (tornozelo em 2 cartões), circuito com miniaturas das estações,
frase "Os exercícios novos desta versão ainda não têm animação." removida do rodapé, "Caixas listradas restantes: 0".
Testado numa cópia do `manual-atualizado.html` do branch `claude/cool-brown-lmyq94`: abre sem erros no Chromium, o
arquivo vai de 4,2 MB para 6,9 MB.

## Diferenças em relação ao briefing (todas coerentes com os passos já escritos nos cartões)

| Exercício | Briefing | Feito | Por quê |
|---|---|---|---|
| `press` | mochila pela alça de cima | **halter leve** | a mochila ficaria pendurada sobre o antebraço; o cartão já diz "ou um halter leve". Texto alternativo: "carga na altura do ombro direito" |
| `equilibrio` | parede à direita, vista de frente | **ponta dos dedos numa bancada** um pouco atrás; vista de frente, **levemente pela direita** | de frente, a parede de lado vira uma faixa fina e escondia o glúteo médio da perna de apoio; o cartão diz "parede ou bancada" |
| `lateral` | de frente, levemente de cima | de frente e **de cima (~40°)** | o oblíquo do lado de cima só aparece com a câmera mais alta; quadrado lombar e glúteo médio pintados dos dois lados |
| `circuito` | opção 1 recomendada | opção 1 | miniaturas reaproveitam as imagens já embutidas (sentar e levantar, flexão, remada e o agachamento dividido para "avanço com apoio"): zero bytes a mais |

Limites que continuam: os músculos são regiões desenhadas na pele (os profundos, como sóleo e quadrado lombar,
aparecem como região, não por transparência); a escápula não desliza visivelmente sob a pele no deslizamento na
parede (o ombro gira para cima, sem encolher); as animações mostram o nível 1. A técnica ainda precisa da revisão de
um profissional (o rodapé do manual já avisa).
