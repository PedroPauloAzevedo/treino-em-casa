"""Encaixa as animações 3D dos exercícios novos no manual do app (treino-em-casa).

Usa só a biblioteca padrão do Python. Lê animacoes_novas.css e textos.json (na mesma pasta deste arquivo)
e altera o HTML do manual (por padrão, no próprio arquivo). Pode ser rodado de novo sem duplicar nada.

O que faz (passos 1 a 4 de ANIMACOES_PENDENTES.md):
1. Acrescenta as 3 regras CSS de cada animação logo depois das animações que já existem.
2. Troca a caixa listrada ("ainda sem animação 3D") pela animação, com texto alternativo e toque para pausar.
3. Em "Músculos e objetivo": legenda de cores e lista "Músculos destacados na animação" iguais às cores da animação.
4. Circuito de sábado: troca a caixa listrada por miniaturas das estações que já têm animação (opção 1 do briefing)
   e apaga do rodapé a frase "Os exercícios novos desta versão ainda não têm animação."

Uso: python3 aplicar_animacoes.py [manual-atualizado.html] [--saida outro.html]
"""
from __future__ import annotations

import json
import re
import sys
from html import escape
from pathlib import Path

AQUI = Path(__file__).resolve().parent

# Circuito: estações na ordem do cartão; (texto, classe da animação já embutida no manual ou None)
ESTACOES = [
    ("Marcha rápida no lugar", None),
    ("Sentar e levantar", "squat"),
    ("Flexão na parede", "push"),
    ("Subida no degrau baixo (ou marcha com joelho alto)", None),
    ("Remada com mochila", "row"),
    ("Passo lateral com braços (polichinelo sem salto)", None),
    ("Fase 3+: avanço com apoio", "split"),
    ("Fase 3+: escalador lento com as mãos na bancada", None),
]
CSS_ESTACOES = (".estacoes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:0;padding:0;"
                "list-style:none}.estacoes li{margin:0;font-size:.85rem;line-height:1.3}"
                ".estacoes .anim{aspect-ratio:480/210;margin-bottom:4px}"
                ".estacoes .sem-anim{display:flex;align-items:center;min-height:100%;padding:8px 10px;"
                "border:1px dashed var(--linha);border-radius:10px}")


def bloco_cartao(html: str, ident: str):
    """Devolve (início, fim) de cada cartão <details class="item" ... data-ex="ident"> (até o próximo cartão)."""
    for m in re.finditer(rf'<details class="item" id="[^"]*" data-ex="{re.escape(ident)}">', html):
        prox = html.find('<details class="item"', m.end())
        yield m.start(), (prox if prox != -1 else len(html))


def trocar_no_cartao(html: str, ident: str, funcao) -> tuple[str, int]:
    n = 0
    partes, ultimo = [], 0
    for ini, fim in list(bloco_cartao(html, ident)):
        novo = funcao(html[ini:fim])
        n += novo != html[ini:fim]
        partes += [html[ultimo:ini], novo]
        ultimo = fim
    partes.append(html[ultimo:])
    return "".join(partes), n


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    entrada = Path(args[0]) if args else Path("manual-atualizado.html")
    saida = Path(argv[argv.index("--saida") + 1]) if "--saida" in argv else entrada
    html = entrada.read_text(encoding="utf-8")
    css = (AQUI / "animacoes_novas.css").read_text(encoding="utf-8").strip()
    textos = json.loads((AQUI / "textos.json").read_text(encoding="utf-8"))
    relatorio = []

    # 1) CSS: depois da última regra de animação existente
    if ".anim-hinge{" not in html:
        ultima = html.rfind("@media (prefers-reduced-motion: reduce){.anim-")
        if ultima == -1:
            print("ERRO: não achei as regras CSS das animações existentes")
            return 1
        fim = html.index("}}", ultima) + 2
        html = html[:fim] + "\n" + css + "\n" + CSS_ESTACOES + html[fim:]
        relatorio.append("CSS: 9 animações acrescentadas")
    else:
        relatorio.append("CSS: já estava aplicado")

    # 2) e 3) cartões dos exercícios
    for ident, t in textos.items():
        anim = (f'<div class="anim anim-{ident}" data-anim role="img" aria-label="{escape(t["aria_label"])}"></div>')

        def trocar(bloco: str, anim=anim, t=t) -> str:
            bloco = re.sub(r'<div class="anim pendente"[^>]*>[^<]*</div>', lambda _: anim, bloco, count=1)
            bloco = re.sub(r'<div class="legenda" aria-hidden="true">.*?</div>', lambda _: t["legenda_html"],
                           bloco, count=1, flags=re.S)
            bloco = re.sub(r'<ul class="musculos" aria-label="[^"]*">.*?</ul>', lambda _: t["musculos_html"],
                           bloco, count=1, flags=re.S)
            return bloco
        html, n = trocar_no_cartao(html, ident, trocar)
        relatorio.append(f"{ident:11} {n} cartão(ões)")

    # 4) circuito: miniaturas das estações que já têm animação
    itens = []
    for texto, anim in ESTACOES:
        if anim:
            itens.append(f'<li><div class="anim anim-{anim} parado" role="img" aria-label="{escape(texto)}: '
                         f'início e ponto final"></div>{escape(texto)}</li>')
        else:
            itens.append(f'<li><div class="sem-anim">{escape(texto)}</div></li>')
    grade = f'<ul class="estacoes" aria-label="Estações do circuito">{"".join(itens)}</ul>'
    html, n = trocar_no_cartao(
        html, "circuito",
        lambda b: re.sub(r'<div class="anim pendente"[^>]*>[^<]*</div>', lambda _: grade, b, count=1))
    relatorio.append(f"circuito    {n} cartão(ões) com miniaturas das estações")
    html, n = re.subn(r"\s*Os exercícios novos desta\s+versão ainda não têm animação\.", "", html)
    relatorio.append(f"rodapé: frase removida ({n})")

    resto = html.count("anim pendente")
    saida.write_text(html, encoding="utf-8")
    print("\n".join(relatorio))
    print(f"Caixas listradas restantes: {resto}")
    return 0 if resto == 0 else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
