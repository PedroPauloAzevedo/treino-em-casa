import re, json, html, sys
s = open(sys.argv[1], encoding="utf-8").read()
D = json.loads(re.search(r'id="dados-app">(.*?)</script>', s, re.S).group(1))
txt = lambda h: html.unescape(re.sub(r"<[^>]+>", "", h)).strip()
FASES = ["Semanas 1–2", "Semanas 3–4", "Semanas 5–8", "Semanas 9–12"]
DIAS = {d["id"]: d for d in D["dias"]}
NOMES_DIA = {"segunda": "Segunda", "terca": "Terça", "quarta": "Quarta", "quinta": "Quinta", "sexta": "Sexta", "sabado": "Sábado", "domingo": "Domingo"}

def card(ex):
    m = re.search(r'<details class="item" id="[a-z]+-%s" data-ex="%s">(.*?)\n</details>\n' % (ex, ex), s, re.S)
    c = m.group(1)
    g = lambda p: (re.search(p, c, re.S) or [None, ""])[1]
    return dict(
        passos=[txt(x) for x in re.findall(r"<li>(.*?)</li>", g(r'<ol class="passos">(.*?)</ol>'))],
        atencao=txt(g(r"<p><strong>Atenção:</strong>(.*?)</p>")),
        resp=txt(g(r"<dt>Respiração</dt><dd>(.*?)</dd>")), evite=txt(g(r"<dt>Evite</dt><dd>(.*?)</dd>")),
        musc=[(txt(n), r) for n, r in re.findall(r'<li style="--c:#[0-9A-F]+">(.*?) <span class="sr">\((\w+)\)</span></li>', c)],
        regiao=txt(g(r"<strong>Região principal:</strong>(.*?)<br>")), aux=txt(g(r"<strong>Auxiliares / controle:</strong>(.*?)<br>")),
        praque=txt(g(r"<strong>Para quê:</strong>(.*?)</p>")), padrao=txt(g(r"<strong>Padrão de movimento:</strong>(.*?)<br>")),
        conf=txt(g(r"<strong>Confiança:</strong>(.*?)</p>")), anim="anim pendente" not in c)

ordem = []
for d in D["dias"]:
    for ex in d["exercicios"]:
        if ex not in ordem: ordem.append(ex)
out = []
for ex in ordem:
    b, c = D["base"][ex], card(ex)
    dias = ", ".join(NOMES_DIA[d] for d in DIAS if ex in DIAS[d]["exercicios"])
    out.append(f"### {b['nome']}\n")
    out.append(f"- **ID:** `{ex}` · **Tipo:** {b['tipo']} · **Padrão:** {c['padrao']} · **Dias:** {dias} · **Animação 3D:** {('miniaturas das estações' if ex == 'circuito' else 'sim') if c['anim'] else 'pendente'}")
    out.append(f"- **Objetivo:** {c['praque']} Região principal: {c['regiao']}. Auxiliares/controle: {c['aux']}.")
    out.append("- **Músculos:** " + "; ".join(f"{n} ({r})" for n, r in c["musc"]))
    out.append("- **Execução:**\n" + "\n".join(f"  {i}. {p}" for i, p in enumerate(c["passos"], 1)))
    out.append(f"- **Respiração:** {c['resp']}")
    out.append(f"- **Evite:** {c['evite']}")
    if c["atencao"]: out.append(f"- **Atenção:** {c['atencao']}")
    out.append("- **Dose por fase:** " + " · ".join(f"{FASES[i]}: {x}" for i, x in enumerate(D["exercicios"][ex]["doses"])))
    out.append(f"- **Confiança:** {c['conf']}")
    nv = D["exercicios"][ex]["niveis"]
    if nv:
        out.append("- **Níveis e variações:**")
        for v in nv:
            tag = "variação" if v.get("variedade") else "progressão"
            out.append(f"  - Nível {v['nivel']} ({tag}, a partir da fase {v['fase_min'] + 1}) — **{v['nome']}**. {v['diferenca']} Material: {v['equipamento']}."
                       + (f" ⚠️ {v['alerta']}" if v.get("alerta") else ""))
    out.append("")
print("\n".join(out))
