# Gera manual-atualizado.html a partir de index.html, aplicando a base de conhecimento do relatório científico.
import json, re, sys, html

ORIG, DEST = sys.argv[1], sys.argv[2]
s = open(ORIG, encoding="utf-8").read()


def troca(antigo, novo, n=1):
    global s
    c = s.count(antigo)
    assert c == n, f"esperado {n}, achei {c}: {antigo[:80]!r}"
    s = s.replace(antigo, novo)


P, A, E, L = "#C64940", "#DB873B", "#E3B23C", "#397DBA"
ROT = {P: "principal", A: "auxiliar", E: "estabilizador", L: "alongado"}
NOME_COR = {P: "Principal", A: "Auxiliar", E: "Estabilizador", L: "Alongado"}

# ---------------------------------------------------------------- padrões e confiança (explicabilidade, seção 11)
FORCA_CONF = ("Benefício do treino de força: moderada-alta (sínteses amplas em adultos saudáveis). "
              "Escolha desta variação, cadência e técnica: orientação prática.")
MOB_CONF = ("Alongamento/mobilidade: útil para amplitude e bem-estar; sem promessa de prevenir lesão. "
            "Dose (tempo por posição): orientação prática, não protocolo.")
PADRAO = {
    "squat": ("Agachar", FORCA_CONF),
    "push": ("Empurrar horizontal", FORCA_CONF + " EMG mostra peitoral e tríceps ativos, mas não prova hipertrofia superior."),
    "bridge": ("Extensão de quadril", FORCA_CONF),
    "bird": ("Anti-rotação (tronco)", "Sequência de core: inferência prática; não há prova de superioridade sobre outras estratégias."),
    "row": ("Puxar horizontal", FORCA_CONF),
    "dead": ("Anti-extensão (tronco)", "Sequência de core: inferência prática; dor irradiada ou dormência não é “falta de força”."),
    "plank": ("Anti-extensão (tronco)", "Mais tempo não é automaticamente melhor: termine quando a forma piorar."),
    "hip": ("Mobilidade — alongamento estático", MOB_CONF),
    "butterfly": ("Mobilidade — alongamento estático", MOB_CONF),
    "child": ("Mobilidade — alongamento estático", MOB_CONF),
    "calf": ("Mobilidade — alongamento estático", MOB_CONF),
    "cat": ("Mobilidade dinâmica — flexão e extensão controladas do tronco", MOB_CONF),
    "breath": ("Respiração e relaxamento (não é padrão de força)", "Orientação prática de relaxamento."),
}


def bloco_padrao(ex):
    p, c = PADRAO[ex]
    return (f'\n    <p class="regioes"><strong>Padrão de movimento:</strong> {p}<br>\n'
            f'    <strong>Confiança:</strong> {c}</p>')


# insere o bloco depois do parágrafo "Para quê" de cada cartão existente
partes = re.split(r'(<details class="item" id="[a-z]+-[a-z]+" data-ex="[a-z]+">)', s)
novo = [partes[0]]
for i in range(1, len(partes), 2):
    cab, corpo = partes[i], partes[i + 1]
    ex = re.search(r'data-ex="([a-z]+)"', cab).group(1)
    if ex != "caminhada":
        m = re.search(r'<strong>Para quê:</strong>[^<]*</p>', corpo)
        assert m, ex
        corpo = corpo[:m.end()] + bloco_padrao(ex) + corpo[m.end():]
    novo += [cab, corpo]
s = "".join(novo)

# ---------------------------------------------------------------- novos exercícios (Força B, modelo 7.3)
NOVOS = {
 "split": dict(
  nome="Agachamento dividido com apoio", tipo="forca", padrao="Unilateral de membros inferiores",
  dose=["1 a 2 séries de 6 a 8 repetições por lado", "2 séries de 6 a 8 repetições por lado",
        "2 séries de 8 a 10 repetições por lado", "2 a 3 séries de 8 a 10 repetições por lado"],
  passos=["Fique de lado para a parede ou um encosto firme e apoie uma mão; dê um passo longo à frente, pés na largura do quadril.",
          "Desça o joelho de trás em direção ao chão só até onde mantém o controle; tronco levemente inclinado à frente, pelve sem girar.",
          "Suba empurrando o chão com o pé da frente, sem impulso da perna de trás. Faça todas de um lado e troque."],
  resp="Inspire ao descer; expire ao subir.",
  evite="Joelho da frente caindo para dentro, impulso da perna de trás, pelve girando ou descer rápido.",
  atencao="Comece sempre perto do apoio e com espaço livre. Mais instabilidade não significa resultado melhor: o objetivo é força controlada.",
  musc=[("Quadríceps (reto femoral)", P), ("Quadríceps (vasto lateral)", P), ("Glúteo máximo", P),
        ("Adutores", A), ("Isquiotibiais (bíceps femoral)", A), ("Glúteo médio", E), ("Oblíquo externo", E)],
  regiao="Quadríceps e glúteo da perna da frente", aux="Adutores; glúteo médio no controle da pelve",
  praque="Força de uma perna por vez, equilíbrio e controle pélvico.", secao="3.3",
  niveis=[
   dict(id="split-sem-apoio", nome="Agachamento dividido sem apoio", nivel=2, fase_min=1, equipamento="Chão; parede por perto",
        diferenca="Sem a mão de apoio: equilíbrio e glúteo médio trabalham mais.",
        passos=["Mesma posição, mãos na cintura.", "Desça devagar até a amplitude que controla.", "Se perder o equilíbrio, volte a apoiar a mão."]),
   dict(id="split-degrau", nome="Subida no degrau baixo (step-up)", nivel=2, fase_min=1, variedade=True,
        equipamento="Degrau firme e baixo (escada da casa) e corrimão ou parede para a mão",
        diferenca="Variação: sobe com uma perna e desce devagar. Use degrau baixo; cadeira não serve.",
        passos=["Apoie o pé inteiro no degrau e segure o corrimão.", "Suba empurrando com a perna de cima, sem impulso da de baixo.",
                "Desça devagar com a mesma perna. Todas de um lado e troque."],
        alerta="Nunca use cadeira ou banquinho instável como degrau."),
   dict(id="split-carga", nome="Agachamento dividido com mochila ou halter", nivel=3, fase_min=2,
        equipamento="Mochila bem fechada ou halter leve; apoio por perto",
        diferenca="Carga extra: comece leve e só aumente se a técnica continuar igual.",
        passos=["Segure a carga junto ao peito ou ao lado do corpo.", "Desça com controle, pelve nivelada.", "Suba sem impulso."]),
   dict(id="split-reverso", nome="Passada para trás (avanço reverso)", nivel=3, fase_min=2, variedade=True, equipamento="Chão livre; parede por perto",
        diferenca="Variação: o passo para trás treina desaceleração e equilíbrio.",
        passos=["Em pé, dê um passo longo para trás.", "Desça o joelho de trás com controle.", "Volte empurrando com a perna da frente e alterne."]),
   dict(id="split-bulgaro", nome="Agachamento búlgaro (pé de trás na cadeira)", nivel=4, fase_min=3,
        equipamento="Cadeira firme encostada na parede; mochila opcional",
        diferenca="Bem mais difícil: quase todo o peso numa perna. Use uma mão na parede no começo.",
        passos=["De costas para a cadeira, apoie o peito do pé de trás no assento.", "Desça o joelho de trás com o tronco levemente inclinado.",
                "Suba com a perna da frente. Todas de um lado, depois troque."],
        doses=["1 série de 6 repetições por lado", "1 a 2 séries de 6 a 8 repetições por lado",
               "2 séries de 6 a 8 repetições por lado", "2 a 3 séries de 8 repetições por lado"]),
  ]),
 "press": dict(
  nome="Desenvolvimento unilateral leve", tipo="forca", padrao="Empurrar vertical",
  dose=["1 a 2 séries de 8 a 10 repetições por lado", "2 séries de 8 a 10 repetições por lado",
        "2 séries de 10 a 12 repetições por lado", "2 a 3 séries de 10 a 12 repetições por lado"],
  passos=["Sente numa cadeira firme, segurando a mochila pela alça (ou um halter leve) na altura do ombro, cotovelo um pouco à frente do corpo.",
          "Firme o abdômen e empurre o peso para cima até o braço quase estender, sem inclinar o tronco para o lado.",
          "Desça devagar até a altura do ombro. Todas de um lado e troque."],
  resp="Expire ao empurrar; inspire ao descer. Não prenda o ar.",
  evite="Arquear a lombar, inclinar o tronco, dobrar o punho para trás ou subir até onde o ombro dói.",
  atencao="Com dor no ombro, hipertensão importante ou doença cardiovascular, ajuste carga e amplitude com orientação profissional.",
  musc=[("Deltoide anterior", P), ("Deltoide lateral", P), ("Tríceps braquial", P),
        ("Trapézio superior", A), ("Serrátil anterior", A), ("Oblíquo externo", E), ("Reto abdominal", E)],
  regiao="Ombros (deltoides) e tríceps", aux="Trapézio e serrátil; tronco resiste à inclinação",
  praque="Empurrar acima da cabeça: completa o trabalho das flexões.", secao="3.12",
  niveis=[
   dict(id="press-pe", nome="Desenvolvimento unilateral em pé", nivel=2, fase_min=1, equipamento="Mochila ou halter leve",
        diferenca="Em pé, o tronco precisa resistir à rotação e à inclinação.",
        passos=["Pés na largura do quadril, costelas para baixo.", "Empurre o peso para cima sem inclinar o corpo.", "Desça devagar e troque de lado."]),
   dict(id="press-carga", nome="Desenvolvimento unilateral com mais carga", nivel=3, fase_min=2, equipamento="Mochila (acrescente 0,5 a 1 kg) ou halter",
        diferenca="O menor aumento possível de carga, mantendo a mesma técnica. Volte ao início da faixa de repetições.",
        passos=["Acrescente pouco peso.", "Mesma execução, sem arquear a lombar.", "Se perder a forma, volte à carga anterior."]),
   dict(id="press-pike", nome="Pike push-up com mãos elevadas", nivel=3, fase_min=2, variedade=True,
        equipamento="Sofá, bancada ou cadeira firme encostada na parede",
        diferenca="Variação sem carga: quadril alto deixa o empurrar mais vertical.",
        passos=["Mãos no apoio firme, quadril alto, corpo em V invertido.", "Dobre os cotovelos levando a cabeça à frente das mãos, com controle.",
                "Empurre de volta. Pare antes de sentir punho ou ombro."],
        alerta="Não faça com dor no punho ou no ombro, nem com sintomas neurológicos.",
        doses=["1 série de 4 a 6 repetições", "1 a 2 séries de 5 a 8 repetições", "2 séries de 6 a 8 repetições", "2 a 3 séries de 8 a 10 repetições"]),
  ]),
 "hinge": dict(
  nome="Dobradiça de quadril com mochila (terra romeno)", tipo="forca", padrao="Dobradiça de quadril (hinge)",
  dose=["1 a 2 séries de 8 a 10 repetições", "2 séries de 8 a 10 repetições",
        "2 séries de 10 a 12 repetições", "2 a 3 séries de 10 a 12 repetições"],
  passos=["Em pé, pés na largura do quadril, segure a mochila bem fechada (ou um halter) à frente das coxas, joelhos levemente dobrados.",
          "Leve o quadril para trás, inclinando o tronco com as costas controladas e a carga perto das pernas.",
          "Desça só até onde coluna e pelve continuam controladas (em geral perto dos joelhos); sinta a parte de trás das coxas.",
          "Volte empurrando o quadril à frente, sem jogar o tronco para trás no topo."],
  resp="Inspire e firme o abdômen antes de descer; expire ao subir.",
  evite="Transformar em agachamento, arredondar as costas no cansaço, afastar a carga do corpo ou hiperestender a lombar no topo.",
  atencao="Aprenda primeiro sem carga, com um cabo de vassoura encostado na cabeça, entre as escápulas e no sacro. Dor que irradia para a perna, formigamento ou fraqueza: pare e procure avaliação.",
  musc=[("Glúteo máximo", P), ("Isquiotibiais (bíceps femoral)", P), ("Isquiotibiais (semitendíneo/semimembranáceo)", P),
        ("Adutor magno", A), ("Eretores da espinha", E), ("Reto abdominal", E)],
  regiao="Glúteo máximo e posteriores da coxa", aux="Adutor magno; eretores da espinha seguram a coluna",
  praque="Cadeia posterior: levantar coisas do chão com o quadril, não com a lombar.", secao="3.4",
  niveis=[
   dict(id="hinge-pausa", nome="Dobradiça com descida em 3s e pausa", nivel=2, fase_min=1, equipamento="Mochila ou halter",
        diferenca="Mais tempo sob tensão sem aumentar a carga.",
        passos=["Desça contando 3 segundos.", "Pare 1 segundo no ponto mais baixo controlado.", "Suba estendendo o quadril."]),
   dict(id="hinge-carga", nome="Dobradiça com mais carga", nivel=3, fase_min=2, equipamento="Mochila (acrescente 1 a 2 kg) ou halter mais pesado",
        diferenca="Mais carga com a mesma amplitude e técnica; volte ao início da faixa de repetições.",
        passos=["Acrescente pouco peso.", "Mesma execução, carga perto das pernas.", "Pare se sentir a lombar e volte à carga anterior."]),
   dict(id="hinge-uma-perna", nome="Terra romeno em uma perna com apoio", nivel=4, fase_min=3, equipamento="Parede ou encosto firme; mochila ou halter",
        diferenca="Uma perna por vez: mais glúteo e equilíbrio. Use a mão livre no apoio.",
        passos=["Apoie uma mão na parede; carga na mão oposta.", "Leve o quadril para trás enquanto a perna livre vai para trás, pelve nivelada.",
                "Volte com controle. Todas de um lado e troque."],
        doses=["1 série de 6 repetições por lado", "1 a 2 séries de 6 a 8 repetições por lado",
               "2 séries de 8 repetições por lado", "2 a 3 séries de 8 a 10 repetições por lado"]),
  ]),
 "lateral": dict(
  nome="Prancha lateral com joelhos", tipo="sustentacao", padrao="Anti-flexão lateral (tronco)",
  dose=["1 a 2 séries de 10 a 15s por lado", "2 séries de 15 a 20s por lado",
        "2 séries de 20s por lado", "2 a 3 séries de 20 a 30s por lado"],
  passos=["Deite de lado, antebraço no chão com o cotovelo abaixo do ombro, joelhos dobrados.",
          "Eleve o quadril até formar uma linha da cabeça aos joelhos.",
          "Segure respirando; desça antes de a pelve cair. Troque de lado."],
  resp="Respire normalmente durante toda a sustentação.",
  evite="Pelve caindo ou rodando para trás, ombro encolhido ou prender o ar.",
  atencao="Termine a série quando a forma piorar: mais tempo não é automaticamente melhor.",
  musc=[("Oblíquo externo", P), ("Quadrado lombar", P), ("Glúteo médio", A), ("Reto abdominal", E), ("Deltoide lateral", E)],
  regiao="Oblíquos e quadrado lombar", aux="Glúteo médio; ombro de apoio estabiliza",
  praque="Resistir à inclinação para o lado: completa o trabalho do bird dog e do dead bug.", secao="3.17",
  niveis=[
   dict(id="lateral-suitcase", nome="Caminhada com peso em uma mão (suitcase carry)", nivel=2, fase_min=1, variedade=True,
        equipamento="Mochila bem fechada ou halter; corredor livre",
        diferenca="Variação: andar com carga de um lado só, sem deixar o tronco inclinar.",
        passos=["Segure a carga ao lado do corpo, ombros nivelados.", "Caminhe devagar, tronco reto, sem inclinar para o lado da carga.",
                "Troque de mão e volte."],
        doses=["2 séries de 10 a 15 passos por lado", "2 séries de 15 a 20 passos por lado", "2 séries de 20 a 30 passos por lado", "2 a 3 séries de 30 passos por lado"]),
   dict(id="lateral-pernas", nome="Prancha lateral com pernas estendidas", nivel=3, fase_min=2, equipamento="Colchonete",
        diferenca="Apoio nos pés em vez dos joelhos: alavanca maior.",
        passos=["Pernas estendidas, pés um sobre o outro (ou um à frente do outro).", "Eleve o quadril em linha reta.", "Segure respirando e troque de lado."],
        doses=["1 série de 10s por lado", "1 a 2 séries de 10 a 15s por lado", "2 séries de 15 a 20s por lado", "2 a 3 séries de 20 a 30s por lado"]),
   dict(id="lateral-abducao", nome="Prancha lateral com elevação da perna de cima", nivel=4, fase_min=3, equipamento="Colchonete",
        diferenca="Levantar a perna de cima exige mais do glúteo médio e do tronco.",
        passos=["Na prancha lateral, eleve a perna de cima alguns centímetros.", "Desça devagar sem a pelve cair.", "Troque de lado."],
        doses=["1 série de 5 repetições por lado", "1 a 2 séries de 5 a 6 repetições por lado", "2 séries de 6 a 8 repetições por lado", "2 a 3 séries de 8 repetições por lado"]),
  ]),
 "calfraise": dict(
  nome="Elevação de panturrilha em pé", tipo="forca", padrao="Flexão plantar",
  dose=["1 a 2 séries de 10 a 15 repetições", "2 séries de 12 a 15 repetições",
        "2 séries de 15 a 20 repetições", "2 a 3 séries de 15 a 20 repetições"],
  passos=["De frente para a parede ou um encosto firme, segure com as mãos.",
          "Suba na ponta dos pés e pare 1 segundo no alto.",
          "Desça devagar até o calcanhar tocar o chão, mantendo o tornozelo alinhado."],
  resp="Respire normalmente; subida controlada e descida lenta.",
  evite="Quicar, encurtar a amplitude ou deixar o tornozelo virar para dentro ou para fora.",
  atencao="Dor aguda no tendão (atrás do tornozelo), inchaço súbito ou perda de força: pare e procure avaliação.",
  musc=[("Gastrocnêmio", P), ("Sóleo", A), ("Fibulares", E)],
  regiao="Panturrilha (gastrocnêmio)", aux="Sóleo; fibulares estabilizam o tornozelo",
  praque="Força da panturrilha para caminhar, subir escadas e equilíbrio.", secao="3.6",
  niveis=[
   dict(id="calfraise-degrau", nome="Panturrilha na borda do degrau", nivel=2, fase_min=1, equipamento="Degrau firme e corrimão ou parede",
        diferenca="Maior amplitude: o calcanhar desce um pouco abaixo do degrau, só até onde é confortável.",
        passos=["Apoie a frente dos pés na borda do degrau, segurando o corrimão.", "Suba na ponta e pause.", "Desça devagar até um alongamento confortável."]),
   dict(id="calfraise-sentada", nome="Panturrilha sentada com mochila nos joelhos", nivel=2, fase_min=1, variedade=True,
        equipamento="Cadeira firme e mochila com carga",
        diferenca="Variação: joelho dobrado dá mais ênfase ao sóleo.",
        passos=["Sente com os pés apoiados e a mochila sobre os joelhos.", "Eleve os calcanhares e pause.", "Desça devagar."]),
   dict(id="calfraise-uma", nome="Panturrilha em uma perna com apoio", nivel=3, fase_min=2, equipamento="Parede ou corrimão",
        diferenca="Todo o peso numa perna: bem mais difícil.",
        passos=["Segure o apoio e tire um pé do chão.", "Suba e desça devagar com a outra perna.", "Todas de um lado e troque."],
        doses=["1 série de 6 a 8 repetições por lado", "1 a 2 séries de 8 a 10 repetições por lado",
               "2 séries de 10 a 12 repetições por lado", "2 a 3 séries de 12 a 15 repetições por lado"]),
  ]),
 # ---- reequilíbrio da semana: mobilidade dinâmica, equilíbrio e resistência (relatório, seções 2, 4 e 5)
 "tornozelo": dict(
  nome="Mobilidade de tornozelo (joelho em direção à parede)", tipo="mobilidade", padrao="Mobilidade dinâmica — tornozelo",
  conf="A dorsiflexão do tornozelo se associa à mecânica do agachamento, mas não está provado que aumentá-la isoladamente previna lesão. Dose: orientação prática.",
  dose=["2 séries de 8 repetições por lado", "2 séries de 8 a 10 repetições por lado",
        "2 a 3 séries de 10 repetições por lado", "3 séries de 10 a 12 repetições por lado"],
  passos=["De frente para a parede, com as mãos apoiadas, coloque um pé à frente, a um palmo da parede.",
          "Leve o joelho da frente em direção à parede, na linha do segundo dedo, sem tirar o calcanhar do chão.",
          "Volte devagar. Se o joelho encosta fácil, afaste o pé um pouco. Todas de um lado e troque."],
  resp="Respire normalmente; movimento lento e ritmado.",
  evite="Levantar o calcanhar, deixar o joelho cair para dentro ou forçar no fim da amplitude.",
  atencao="Movimento ativo, sem dor; não é alongamento forçado. Dor na frente do tornozelo pede amplitude menor.",
  musc=[("Sóleo", L), ("Gastrocnêmio", L), ("Tibial anterior", A), ("Quadríceps (reto femoral)", E)],
  regiao="Panturrilha e tornozelo (amplitude ativa)", aux="Tibial anterior puxa o joelho à frente",
  praque="Tornozelo mais livre para agachar, subir escadas e caminhar.", secao="4",
  niveis=[]),
 "equilibrio": dict(
  nome="Apoio em uma perna com a mão na parede", tipo="equilibrio", padrao="Equilíbrio e transferência",
  conf="Equilíbrio melhora com treino em casa em idosos saudáveis (efeito pequeno a moderado); em adultos jovens a evidência é menos direta. Progressão: orientação prática.",
  dose=["2 vezes de 10 a 20s por lado", "2 a 3 vezes de 20s por lado", "3 vezes de 20 a 30s por lado", "3 vezes de 30s por lado"],
  passos=["Fique ao lado de uma parede ou bancada firme, com a ponta dos dedos apoiada.",
          "Tire um pé do chão alguns centímetros, quadril nivelado, olhar à frente.",
          "Sustente respirando; apoie o pé quando precisar. Troque de lado."],
  resp="Respire normalmente; não prenda o ar para se equilibrar.",
  evite="Quadril caindo para o lado da perna livre, joelho de apoio travado ou apoiar todo o peso na mão.",
  atencao="Sempre com apoio firme ao alcance e espaço livre. Com histórico de quedas, faça com alguém por perto.",
  musc=[("Glúteo médio", P), ("Fibulares", A), ("Sóleo", A), ("Oblíquo externo", E)],
  regiao="Glúteo médio e músculos do tornozelo", aux="Fibulares e sóleo; tronco estabiliza",
  praque="Equilíbrio e controle do quadril para caminhar e trocar de direção.", secao="2 (padrão 17)",
  niveis=[
   dict(id="equilibrio-sem-mao", nome="Apoio em uma perna sem a mão", nivel=2, fase_min=1, equipamento="Parede ou bancada ao alcance",
        diferenca="Sem a mão, o tornozelo e o quadril fazem todo o controle.",
        passos=["Mesma posição, mão perto da parede sem tocar.", "Sustente o tempo da dose.", "Toque a parede se desequilibrar."]),
   dict(id="equilibrio-tandem", nome="Caminhada calcanhar-ponta", nivel=2, fase_min=1, variedade=True, equipamento="Corredor livre com parede ao lado",
        diferenca="Variação: base estreita em movimento, como andar numa linha.",
        passos=["Ao lado da parede, ponha o calcanhar encostado na ponta do outro pé.", "Ande 10 a 15 passos devagar, olhar à frente.", "Volte da mesma forma."],
        doses=["2 vezes de 10 passos", "2 vezes de 15 passos", "3 vezes de 15 passos", "3 vezes de 20 passos"]),
   dict(id="equilibrio-alcance", nome="Apoio em uma perna alcançando à frente", nivel=3, fase_min=2, equipamento="Parede ou bancada ao alcance",
        diferenca="Inclinar e alcançar tira o centro de massa da base: mais controle do quadril.",
        passos=["Em uma perna, leve as mãos à frente inclinando o tronco devagar.", "Volte à posição em pé sem apoiar o outro pé.", "Faça 5 a 8 por lado."],
        doses=["2 séries de 5 por lado", "2 séries de 6 por lado", "2 séries de 8 por lado", "3 séries de 8 por lado"]),
  ]),
 "toracica": dict(
  nome="Rotação torácica deitado de lado (livro aberto)", tipo="mobilidade", padrao="Mobilidade dinâmica — coluna torácica",
  conf="Orientação prática de mobilidade; não há prova de que corrija postura ou previna lesão.",
  dose=["6 movimentos por lado", "6 a 8 movimentos por lado", "8 movimentos por lado", "8 a 10 movimentos por lado"],
  passos=["Deite de lado com quadril e joelhos dobrados à frente (almofada entre os joelhos) e os braços estendidos à frente, juntos.",
          "Abra o braço de cima em arco, girando o peito para o teto e acompanhando a mão com o olhar.",
          "Pare onde for confortável, sem os joelhos se separarem; volte devagar. Todas de um lado e troque."],
  resp="Expire ao abrir; inspire ao voltar.",
  evite="Girar a pelve junto, forçar o ombro até o chão ou prender o ar.",
  atencao="Amplitude sem dor. Formigamento no braço: diminua a abertura e, se persistir, procure avaliação.",
  musc=[("Peitoral maior", L), ("Oblíquo externo", L), ("Romboides e trapézio médio", A)],
  regiao="Coluna torácica e peitoral (amplitude ativa)", aux="Romboides e trapézio médio aproximam a escápula",
  praque="Rodar o tronco com conforto; contrapõe muitas horas sentado.", secao="2 (padrão 14) e 4",
  niveis=[]),
 "ombro": dict(
  nome="Deslizamento na parede (ombros e escápulas)", tipo="controle", padrao="Controle de ombro e escápula",
  conf="Um estudo não randomizado mostrou melhora de dor e função com controle motor em jovens com dor no ombro; não permite generalizar a sequência nem prometer prevenção.",
  dose=["1 a 2 séries de 8 repetições", "2 séries de 8 a 10 repetições", "2 séries de 10 a 12 repetições", "2 a 3 séries de 10 a 12 repetições"],
  passos=["De frente para a parede, apoie os antebraços na altura dos ombros, mãos na largura dos ombros, um pé à frente.",
          "Deslize os antebraços para cima, em leve “V”, afastando suavemente as escápulas e sem encolher os ombros.",
          "Suba só até onde não dói e desça devagar."],
  resp="Expire ao subir; inspire ao descer.",
  evite="Encolher os ombros, arquear a lombar ou subir até sentir pinçar.",
  atencao="Amplitude sem dor. Dor no ombro que persiste ou piora pede avaliação.",
  musc=[("Serrátil anterior", P), ("Trapézio inferior", P), ("Deltoide anterior", A), ("Reto abdominal", E)],
  regiao="Serrátil anterior e trapézio inferior", aux="Deltoide; abdômen evita arquear a lombar",
  praque="Controle das escápulas para empurrar e elevar os braços.", secao="4",
  niveis=[
   dict(id="ombro-plus", nome="Flexão plus na parede", nivel=2, fase_min=1, variedade=True, equipamento="Parede",
        diferenca="Variação: no fim da flexão na parede, afaste mais as escápulas (protração), sem encolher os ombros.",
        passos=["Faça a flexão na parede.", "Com os braços estendidos, empurre a parede mais um pouco, afastando as escápulas.", "Volte devagar."]),
   dict(id="ombro-elastico", nome="Rotação externa com elástico", nivel=3, fase_min=2, equipamento="Elástico leve (sem ancoragem)",
        diferenca="Resistência leve para os rotadores do ombro, com os cotovelos junto ao corpo.",
        passos=["Segure o elástico com as duas mãos, cotovelos dobrados a 90° e colados ao corpo.", "Gire os antebraços para fora, abrindo o elástico, sem afastar os cotovelos.",
                "Volte devagar. Tensão baixa ou moderada."],
        doses=["1 a 2 séries de 10 repetições", "2 séries de 10 a 12 repetições", "2 séries de 12 a 15 repetições", "2 a 3 séries de 12 a 15 repetições"]),
  ]),
 "circuito": dict(
  nome="Circuito de resistência (30s por estação)", tipo="condicionamento", padrao="Condicionamento — circuito e locomoção",
  conf="Exercício em casa por intervalos melhora o condicionamento (VO2pico) frente a não treinar em estudos pequenos e muito diferentes entre si; o protocolo ideal não é conhecido. Estações: orientação prática.",
  dose=["1 volta de 6 estações (opcional)", "1 a 2 voltas de 6 estações", "2 voltas de 6 a 8 estações", "2 a 3 voltas de 6 a 8 estações"],
  passos=["30s em cada estação, com 15 a 30s de transição leve: marcha rápida no lugar → sentar e levantar → flexão na parede.",
          "Continue: subida no degrau baixo (ou marcha com joelho alto) → remada com mochila → passo lateral com braços (polichinelo sem salto).",
          "Da fase 3 em diante, pode somar: avanço com apoio e escalador lento com as mãos na bancada.",
          "Entre voltas, 2 a 3min andando devagar. Esforço 5 a 6 de 10: você ainda fala frases curtas."],
  resp="Respire o tempo todo, sem prender; a fala curta é o seu medidor.",
  evite="Correr contra o relógio, perder a técnica para fazer mais repetições ou ir até o esforço máximo.",
  atencao="Faça depois da caminhada (já aquecido). Pare com dor no peito, falta de ar desproporcional ou tontura. Com doença do coração, pressão alta não controlada ou sintomas ao esforço, combine a intensidade com um profissional.",
  musc=[("Quadríceps (reto femoral)", P), ("Glúteo máximo", P), ("Peitoral maior", A), ("Grande dorsal", A), ("Reto abdominal", E)],
  regiao="Corpo inteiro, com ênfase em pernas", aux="Peito, costas e braços; tronco estabiliza",
  praque="Resistência cardiorrespiratória e muscular sem equipamento caro.", secao="5",
  niveis=[
   dict(id="circuito-vigoroso", nome="Intervalos vigorosos (só se já adaptado)", nivel=2, fase_min=3, equipamento="Degrau baixo ou espaço para marcha",
        diferenca="4 blocos de 2 a 4min em esforço 7 a 8 de 10 (poucas palavras), com 2 a 3min leves entre eles. Não é necessário esforço máximo.",
        passos=["Aqueça 8 a 10min.", "Faça 4 blocos de 2 a 4min de marcha rápida ou subida no degrau, em esforço 7 a 8.", "Entre os blocos, 2 a 3min leves."],
        alerta="Só para quem já tolera bem o circuito moderado e não tem sintomas ao esforço.",
        doses=["4 blocos de 2min", "4 blocos de 2min", "4 blocos de 2min", "4 blocos de 2 a 4min"]),
  ]),
}


def cartao(dia, n, ex):
    d = NOVOS[ex]
    e = html.escape
    cores = []
    for _, c in d["musc"]:
        if c not in cores:
            cores.append(c)
    legenda = "".join(f'<span style="--c:{c}">{NOME_COR[c]}</span>' for c in cores)
    musc = "".join(f'<li style="--c:{c}">{e(m)} <span class="sr">({ROT[c]})</span></li>' for m, c in d["musc"])
    passos = "".join(f"<li>{e(p)}</li>" for p in d["passos"])
    conf = d.get("conf") or (FORCA_CONF if d["tipo"] in ("forca",) else "Sequência de core: inferência prática; mais tempo não é automaticamente melhor.")
    return f'''<details class="item" id="{dia}-{ex}" data-ex="{ex}">
  <summary class="cab">
    <h3><span class="num">{n}.</span> <span data-nome>{e(d["nome"])}</span> <span class="dose" data-dose>{e(d["dose"][0])}</span>
      <span class="selo so-js" data-selo hidden>Novo nível</span></h3>
    <label class="feito"><input type="checkbox" data-chave="{dia}:{ex}" aria-label="Feito"></label>
  </summary>
  <div class="so-js" data-retorno hidden></div>
  <div class="so-js" data-sugestao hidden></div>
  <div class="so-js variacao" data-variacao hidden></div>
  <div class="ex-corpo">
    <div><div class="anim pendente" role="img" aria-label="Sem animação para {e(d["nome"].lower())}">Exercício novo desta versão: ainda sem animação 3D. Siga os passos.</div></div>
    <div>
      <ol class="passos">{passos}</ol>
      <p><strong>Atenção:</strong> {e(d["atencao"])}</p>
      <dl class="tecnica">
        <dt>Respiração</dt><dd>{e(d["resp"])}</dd>
        <dt>Evite</dt><dd>{e(d["evite"])}</dd>
      </dl>
    </div>
  </div>
  <details>
    <summary>Músculos e objetivo</summary>
    <div class="legenda" aria-hidden="true">{legenda}</div>
    <ul class="musculos" aria-label="Músculos envolvidos">{musc}</ul>
    <p class="regioes"><strong>Região principal:</strong> {e(d["regiao"])}<br>
    <strong>Auxiliares / controle:</strong> {e(d["aux"])}<br>
    <strong>Para quê:</strong> {e(d["praque"])}</p>
    <p class="regioes"><strong>Padrão de movimento:</strong> {e(d["padrao"])}<br>
    <strong>Confiança:</strong> {e(conf)}</p>
    <p class="regioes">Base: relatório científico, seção {d["secao"]}. Participação muscular esperada, não medição.</p>
  </details>
  <div class="so-js" data-trocar hidden></div>
</details>
'''


# ---------------------------------------------------------------- caixa "Como foi?" em todos os cartões de força existentes
troca('  </summary>\n  <div class="so-js" data-sugestao hidden></div>',
      '  </summary>\n  <div class="so-js" data-retorno hidden></div>\n  <div class="so-js" data-sugestao hidden></div>',
      n=s.count('  </summary>\n  <div class="so-js" data-sugestao hidden></div>'))

# ---------------------------------------------------------------- semana reequilibrada (dias reconstruídos)
def cartao_existente(dia, n, ex):
    m = re.search(r'<details class="item" id="([a-z]+)-%s" data-ex="%s">.*?\n</details>\n' % (ex, ex), s, re.S)
    txt = m.group(0)
    origem = m.group(1)
    txt = txt.replace(f'id="{origem}-{ex}"', f'id="{dia}-{ex}"', 1).replace(f'data-chave="{origem}:{ex}"', f'data-chave="{dia}:{ex}"', 1)
    return re.sub(r'<span class="num">\d+\.</span>', f'<span class="num">{n}.</span>', txt, count=1)


SEMANA = {
    # dia: (etiqueta antiga, etiqueta nova, duração, foco, exercícios)
    "terca": ("Caminhada + mobilidade", "Mobilidade: quadril e tornozelo", "30 a 40min",
              "Foco: mobilidade dinâmica do tornozelo e alongamento de quadril e panturrilha.",
              ["cat", "tornozelo", "hip", "butterfly", "calf", "breath"]),
    "quarta": ("Recuperação ativa", "Controle e equilíbrio (leve)", "25 a 35min",
               "Foco: equilíbrio, controle do tronco e panturrilha, com carga baixa — não cansa para a Força B de quinta.",
               ["cat", "tornozelo", "equilibrio", "dead", "calfraise", "breath"]),
    "quinta": ("Força B", "Força B", "30 a 45min",
               "Padrões: unilateral de pernas, empurrar vertical, dobradiça de quadril, puxar e anti-flexão lateral.",
               ["split", "press", "hinge", "row", "lateral", "breath"]),
    "sexta": ("Caminhada + mobilidade", "Mobilidade: coluna e ombros", "30 a 40min",
              "Foco: rotação da coluna torácica, controle das escápulas e frente do quadril.",
              ["cat", "toracica", "ombro", "hip", "child", "breath"]),
    "sabado": ("Resistência + mobilidade", "Resistência + mobilidade", "35 a 50min",
               "Foco: circuito moderado depois da caminhada e alongamento no fim.",
               ["circuito", "cat", "hip", "butterfly", "calf", "breath"]),
}
cartoes_base = {}  # congela os cartões existentes antes de reconstruir
for dia, (et_old, et_new, dur, foco, ordem) in SEMANA.items():
    novo_dia = ""
    for i, ex in enumerate(ordem, 1):
        novo_dia += cartao(dia, i, ex) if ex in NOVOS else cartao_existente(dia, i, ex)
    cartoes_base[dia] = novo_dia
for dia, (et_old, et_new, dur, foco, ordem) in SEMANA.items():
    ini = s.index(f'<details class="item" id="{dia}-caminhada"')
    ini = s.index('</details>\n', ini) + len('</details>\n')
    fim = s.index('  <p class="so-js"><button type="button" class="botao" data-reiniciar>', ini)
    s = s[:ini] + cartoes_base[dia] + s[fim:]
    m = re.search(r'(<section class="dia secao" id="dia-%s".*?<span class="etiqueta">)[^<]*(</span>\s*</header>\s*<p class="resumo-dia">)Duração aproximada: [^.]*\. \d+ exercícios\.' % dia, s, re.S)
    assert m, dia
    s = s[:m.start()] + m.group(1) + et_new + m.group(2) + \
        f"Duração aproximada: {dur} (teto flexível). {len(ordem)} exercícios.\n    {foco}" + s[m.end():]

troca('''    <span class="etiqueta">Força A</span>
  </header>
  <p class="resumo-dia">Duração aproximada: 30 a 45min (teto flexível). 7 exercícios.''',
      '''    <span class="etiqueta">Força A</span>
  </header>
  <p class="resumo-dia">Duração aproximada: 30 a 45min (teto flexível). 7 exercícios.
    Padrões: agachar, empurrar horizontal, extensão de quadril, anti-rotação e puxar.''')
ordem_dias = {d: v[4] for d, v in SEMANA.items()}

# visão da semana (explica o equilíbrio)
troca('''<section class="secao" id="cores">''',
      '''<div class="cartao"><h2>Equilíbrio da semana</h2>
  <table class="tabela"><thead><tr><th scope="col">Dia</th><th scope="col">Foco</th><th scope="col">Itens</th></tr></thead><tbody>
  <tr><th scope="row">Seg</th><td data-rotulo="Foco">Força A — agachar, empurrar, quadril, puxar, anti-rotação</td><td data-rotulo="Itens">7</td></tr>
  <tr><th scope="row">Ter</th><td data-rotulo="Foco">Mobilidade de quadril e tornozelo</td><td data-rotulo="Itens">6</td></tr>
  <tr><th scope="row">Qua</th><td data-rotulo="Foco">Equilíbrio, controle do tronco e panturrilha (carga baixa)</td><td data-rotulo="Itens">6</td></tr>
  <tr><th scope="row">Qui</th><td data-rotulo="Foco">Força B — uma perna, empurrar vertical, dobradiça, puxar, prancha lateral</td><td data-rotulo="Itens">6</td></tr>
  <tr><th scope="row">Sex</th><td data-rotulo="Foco">Mobilidade de coluna torácica e ombros</td><td data-rotulo="Itens">6</td></tr>
  <tr><th scope="row">Sáb</th><td data-rotulo="Foco">Resistência: caminhada + circuito moderado</td><td data-rotulo="Itens">6</td></tr>
  <tr><th scope="row">Dom</th><td data-rotulo="Foco">Descanso ativo</td><td data-rotulo="Itens">2</td></tr>
  </tbody></table>
  <p class="nota">Força pesada fica em dias não seguidos (seg e qui). Quarta usa carga baixa para não atrapalhar a
  recuperação. Alongamento parado aparece no fim dos dias de mobilidade e de resistência; antes da força, só movimentos ativos.</p>
</div>

<section class="secao" id="cores">''')

# ---------------------------------------------------------------- sábado: intervalos moderados opcionais
troca('''<label class="feito"><input type="checkbox" data-chave="sabado:caminhada" aria-label="Feito"></label>
  </summary>
  <p>Intensidade leve: você consegue conversar (teste da fala). Em dia de força, pode dividir: parte antes como aquecimento, o restante depois.</p>''',
      '''<label class="feito"><input type="checkbox" data-chave="sabado:caminhada" aria-label="Feito"></label>
  </summary>
  <p>Intensidade leve: você consegue conversar (teste da fala).</p>
  <p><strong>A partir da fase 3, opcional (no lugar do circuito, se preferir):</strong> intervalos moderados — 6 a 10 vezes, 20 a 30s de marcha rápida
  (esforço 5 a 6 de 10: ainda fala frases curtas) e 60 a 90s leves. Só se a caminhada contínua já for confortável.
  Não é preciso esforço máximo; com doença cardíaca, pressão alta não controlada ou sintomas ao esforço, combine a
  intensidade com um profissional.</p>''')

# ---------------------------------------------------------------- textos gerais
troca('<title>Manual de condicionamento em casa</title>',
      '<title>Manual de condicionamento em casa — base atualizada</title>')
troca('''    <a href="#progresso">Progresso</a>''',
      '''    <a href="#antes">Antes</a>
    <a href="#progresso">Progresso</a>''')

troca('''<header class="intro" id="inicio">
  <h1>Condicionamento em casa</h1>''',
      '''<div class="cartao comparacao">
  <p><strong>Versão para comparação.</strong> Esta cópia aplica a nova base de conhecimento (relatório científico de
  dez/2026). O manual original continua em <a href="index.html">index.html</a>. O progresso desta cópia é guardado à
  parte: na primeira abertura ela copia o seu progresso do original, e depois os dois não se misturam.</p>
</div>
<header class="intro" id="inicio">
  <h1>Condicionamento em casa</h1>''')

troca('''  <p><button type="button" class="botao" id="tela-ligada" aria-pressed="false" hidden>Manter tela ligada</button></p>
</header>''',
      '''  <p>Material educativo para adultos em geral, com peso corporal, elástico e um peso (mochila, halter ou
  kettlebell). Não substitui médico, fisioterapeuta ou profissional de educação física, não diagnostica e não libera
  exercício. Com dor persistente, sintoma novo, lesão, cirurgia recente ou doença conhecida, procure avaliação antes de
  intensificar — trocar por uma variação mais fácil não resolve esses casos.</p>
  <p><button type="button" class="botao" id="tela-ligada" aria-pressed="false" hidden>Manter tela ligada</button></p>
</header>

<section class="secao" id="antes">
  <h2>Antes de começar</h2>
  <div class="cartao">
    <details>
      <summary>Triagem rápida (vale reler a cada mudança de saúde)</summary>
      <p>Responda só para você; nada sai do aparelho. Um “sim” <strong>não proíbe</strong> treinar: indica conversar
      com um profissional antes de aumentar a intensidade. O risco depende da condição, do exercício e da supervisão.</p>
      <ul>
        <li>Faz tempo que você não pratica atividade física, ou pretende começar em intensidade alta?</li>
        <li>Sente dor ou pressão no peito, falta de ar incomum, tontura, desmaio, palpitações, inchaço nas pernas ou dor
        nas panturrilhas ao caminhar?</li>
        <li>Tem doença do coração, metabólica (como diabetes), dos rins, neurológica ou respiratória?</li>
        <li>Está em gestação ou pós-parto, ou teve cirurgia, fratura ou lesão recente?</li>
        <li>Usa remédio que muda a resposta ao esforço (por exemplo, para pressão ou coração)?</li>
        <li>Já caiu ou tem medo de cair?</li>
      </ul>
    </details>
    <details>
      <summary>Equipamento e ambiente</summary>
      <ul>
        <li>Elástico sem cortes, ressecamento ou deformação; troque se estiver gasto.</li>
        <li>Ancoragem do elástico só em ponto comprovadamente firme e fora da linha do rosto. Maçaneta, porta, móvel ou
        mesa não servem sem capacidade verificada — sem ancoragem segura, prefira a remada sem ancoragem.</li>
        <li>Cadeira, bancada e degrau firmes e encostados; nunca suba em cadeira.</li>
        <li>Espaço livre, piso que não escorrega e boa luz; apoio firme por perto nos exercícios de equilíbrio.</li>
        <li>Mochila bem fechada, com carga que não vaza nem se desloca.</li>
      </ul>
    </details>
  </div>
</section>''')

# Como a progressão funciona
troca('''      variação. Com dor ou cansaço fora do normal, segure a fase.</p>''',
      '''      variação. Com dor ou cansaço fora do normal, segure a fase.</p>
      <p><strong>Nesta versão, a sugestão de nível depende de como foi.</strong> Ao marcar “Feito” num exercício de
      força, o app pergunta como foi. Ele sugere evoluir quando você chega ao <strong>topo da faixa de repetições com
      técnica válida em 2 sessões seguidas</strong>; se marcar dor, sugere reduzir a dificuldade.</p>
      <ol>
        <li>Sem sinal de alerta e com ambiente seguro.</li>
        <li>Escolha a variação em que você completa a amplitude planejada com respiração e controle.</li>
        <li>Mantenha a variação até o topo da faixa sair bem em 2 sessões.</li>
        <li>Mude <strong>uma coisa por vez</strong>: amplitude, repetições, séries, tempo, alavanca, elástico, carga ou
        complexidade. Depois de mudar, volte ao início da faixa de repetições.</li>
        <li>Reduza a dificuldade com dor crescente, perda de controle ou queda clara de desempenho.</li>
        <li>Sono ruim, cansaço ou sintomas: faça uma sessão mais leve ou descanse.</li>
      </ol>
      <p><strong>Repetição válida:</strong> amplitude combinada, trajetória controlada, sem impulso, respirando e sem dor.
      Se não for válida, não conta para o topo da faixa. Com mochila ou halter, aumente o menor passo possível
      (0,5 a 1 kg); não existe uma regra fixa de “+10% por semana” que sirva para todos.</p>''')

troca('''<li>Não prender a respiração nem forçar alongamentos. Não treinar até a falha. Cadeiras e apoios firmes e antiderrapantes.</li></ul>''',
      '''<li>Não prender a respiração nem forçar alongamentos. Não treinar até a falha. Cadeiras e apoios firmes e antiderrapantes.</li><li>“150 minutos” é uma meta populacional, não um mínimo rígido: qualquer aumento a partir de onde você está já conta. Pausas ativas ao longo do dia ajudam, mas não substituem a sessão de força.</li><li>Iniciantes: 1 série por exercício e esforço moderado já são um ponto de partida válido. Mais volume só quando técnica, recuperação e adesão estiverem boas.</li></ul>''')

troca('''<div class="cartao"><h2>Regras de todos os dias</h2><ul><li>Todos os dias começam com caminhada leve (ou descanso no domingo).</li><li>Nos dias de força, a caminhada pode ser dividida: aquecimento antes e o restante depois.</li><li>Pausas de 60 a 90s entre séries; termine cada série com 2 a 3 repetições em reserva.</li><li>Alongar sem dor.</li><li>Teste da fala na caminhada: você deve conseguir conversar.</li><li>A duração é um teto flexível; não precisa ser preenchida.</li></ul></div>''',
      '''<div class="cartao"><h2>Regras de todos os dias</h2><ul><li>Todos os dias começam com caminhada leve (ou descanso no domingo).</li><li>Nos dias de força, aqueça 5 a 10min (a caminhada leve serve) e faça a primeira série de cada exercício mais fácil. O restante da caminhada pode ficar para depois.</li><li>Pausas de 60 a 90s entre séries (até 2 a 3min nos mais difíceis). Termine cada série com 1 a 3 repetições em reserva — 2 a 3 no começo. Chegar à falha não é necessário.</li><li>Alongamento parado e longo fica para o fim do treino ou para os dias de mobilidade; antes da força, prefira movimentos ativos. Alongar sem dor.</li><li>Teste da fala: moderado = você fala frases; vigoroso = só poucas palavras. Na escala de 0 a 10, moderado é 5 a 6.</li><li>Ao marcar “Feito” num exercício de força, diga como foi: isso decide quando evoluir.</li><li>A duração é um teto flexível; não precisa ser preenchida.</li></ul></div>''')

# Segurança
troca('''  <div class="cartao aviso">
    <p><strong>Pare imediatamente</strong> se sentir dor aguda, tontura, dor no peito, desmaio, falta de ar fora do esperado.</p>''',
      '''  <div class="cartao aviso">
    <p><strong>Pare e procure atendimento urgente (SAMU 192)</strong> com pressão ou dor no peito, falta de ar
    desproporcional, desmaio, tontura forte, suor frio, náusea junto com esses sintomas, palpitações que não passam ou
    sinais de AVC (boca torta, fraqueza ou dormência de um lado, fala enrolada). Isso vale mais que qualquer meta do dia.</p>
    <p><strong>Pare e procure avaliação</strong> com trauma, deformidade, inchaço súbito, não conseguir apoiar ou mover,
    dor forte ou que piora a cada sessão, perda de força, dormência, formigamento, febre ou dor noturna persistente. Na
    lombar: perda de controle da urina ou das fezes, dormência na região da sela (entre as pernas) ou fraqueza que
    progride pedem atendimento rápido.</p>
    <p>Dor muscular difusa 1 a 2 dias depois de um estímulo novo é comum e não é lesão. Não existe um limite de dor
    “aceitável” que sirva para todos; na dúvida, reduza e observe.</p>
    <p><strong>Pare imediatamente</strong> se sentir dor aguda, tontura, dor no peito, desmaio, falta de ar fora do esperado.</p>''')

# Fontes
troca('''    <details><summary>Modelo 3D</summary>''',
      '''    <details><summary>Base de conhecimento desta versão (dez/2026)</summary>
      <p>Cada orientação tem um tipo: recomendação de saúde pública, resultado de estudo, instrução técnica, inferência
      biomecânica, regra do app, alerta clínico ou lacuna de evidência. A confiança vale para a afirmação, não para o
      exercício inteiro.</p>
      <ul>
        <li><strong>Alta:</strong> metas populacionais de atividade (OMS, CDC) e sinais cardiovasculares de emergência.</li>
        <li><strong>Moderada-alta:</strong> treino resistido em geral para força e função em adultos saudáveis.</li>
        <li><strong>Moderada:</strong> elásticos com ganho de força semelhante a pesos; exercício domiciliar em idosos saudáveis.</li>
        <li><strong>Baixa-moderada:</strong> estudos pequenos, eletromiografia (EMG), preprints e extrapolações de idade ou equipamento.</li>
        <li><strong>Baixa:</strong> sequências de progressão de calistenia, cadências e dicas de técnica (orientação prática).</li>
      </ul>
      <p><strong>Limites:</strong> as metas são populacionais; estudos com elástico e peso corporal são pequenos e curtos;
      há pouca evidência de longo prazo com um único halter; EMG mede ativação, não ganho; nenhuma regra de dor, cadência,
      amplitude ou aumento semanal vale para todos; prevenção de lesão tem muitas causas e não depende de um exercício só.</p>
      <ul>
        <li><a href="https://www.who.int/publications/i/item/9789240015128" rel="noopener noreferrer" target="_blank">OMS — Diretrizes de atividade física e comportamento sedentário</a></li>
        <li><a href="https://health.gov/sites/default/files/2019-09/Physical_Activity_Guidelines_2nd_edition.pdf" rel="noopener noreferrer" target="_blank">Physical Activity Guidelines for Americans, 2ª ed.</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC12965823/" rel="noopener noreferrer" target="_blank">ACSM (2026) — síntese sobre prescrição de treino resistido</a> — 2+ sessões, 2 a 3 séries para força; ~10+ séries/semana por grupo para hipertrofia (otimização, não mínimo)</li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7927075/" rel="noopener noreferrer" target="_blank">Relação carga–adaptação no treino resistido</a> — ampla faixa de cargas funciona perto da falha</li>
        <li><a href="https://www.sciencedirect.com/science/article/pii/S156816372100012X" rel="noopener noreferrer" target="_blank">Revisão de dose mínima de treino resistido</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC6383082/" rel="noopener noreferrer" target="_blank">Elásticos versus treino convencional</a> — força semelhante; cor do elástico não é unidade de carga</li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/37133323/" rel="noopener noreferrer" target="_blank">Peso corporal versus pesos e hipertrofia do quadríceps</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5812864/" rel="noopener noreferrer" target="_blank">Flexão versus supino</a></li>
        <li><a href="https://link.springer.com/article/10.1007/s40279-021-01605-8" rel="noopener noreferrer" target="_blank">Exercício domiciliar em idosos (metanálise)</a></li>
        <li><a href="https://ijspt.scholasticahq.com/article/94600-a-biomechanical-review-of-the-squat-exercise-implications-for-clinical-practice" rel="noopener noreferrer" target="_blank">Revisão biomecânica do agachamento</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC9121296/" rel="noopener noreferrer" target="_blank">Variações de flexão e ativação muscular (scoping review)</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10463540/" rel="noopener noreferrer" target="_blank">Alongamento e desempenho agudo</a></li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/" rel="noopener noreferrer" target="_blank">HIIT domiciliar (revisão e metanálise)</a></li>
        <li><a href="https://acsm.org/wp-content/uploads/2025/01/acsm-ep-crosswalk.pdf" rel="noopener noreferrer" target="_blank">ACSM — triagem pré-participação</a> e <a href="http://eparmedx.com/wp-content/uploads/2013/03/January2017PARQPlusUpdated.pdf" rel="noopener noreferrer" target="_blank">PAR-Q+</a></li>
        <li><a href="https://www.heart.org/en/about-us/heart-attack-and-stroke-symptoms" rel="noopener noreferrer" target="_blank">American Heart Association — sinais de infarto e AVC</a></li>
        <li><a href="https://www.jospt.org/doi/10.2519/jospt.2021.0304" rel="noopener noreferrer" target="_blank">Diretriz clínica de dor lombar (JOSPT)</a> e <a href="https://www.jospt.org/doi/10.2519/jospt.2020.9971" rel="noopener noreferrer" target="_blank">sinais de patologia grave</a></li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/19204579/" rel="noopener noreferrer" target="_blank">ACSM — modelos de progressão no treino resistido</a> — “+2 a 10%” vale para pesos convencionais; aqui é adaptado</li>
      </ul>
    </details>
    <details><summary>Modelo 3D</summary>''')
troca('''nas animações ainda não foi revisada por profissional de educação física ou fisioterapia.</p>''',
      '''nas animações ainda não foi revisada por profissional de educação física ou fisioterapia. Os exercícios novos desta
    versão ainda não têm animação.</p>''')
troca('''Versão do manual: <span data-versao>c495675861</span>''',
      '''Versão do manual: <span data-versao>c495675861</span> + base científica 2026-12 (cópia para comparação)''')

# CSS extra
troca('.sr{position:absolute;', '''.comparacao { border-color: var(--g1); }
.retorno { background: var(--cartao-2); border: 1px solid var(--linha); border-radius: 10px; padding: 10px 12px; margin-top: 12px; }
.retorno .opcoes { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 6px; }
.retorno .botao { padding: 6px 10px; min-height: 48px; text-align: left; }
.retorno .botao[aria-pressed="true"] { background: var(--grad); color: var(--sobre-grad); border-color: transparent; }
.sugestao.reduzir { background: var(--alerta-fundo); border-color: var(--aviso-borda); }
.sr{position:absolute;''')

# ---------------------------------------------------------------- dados do app (JSON)
m = re.search(r'(<script type="application/json" id="dados-app">)(.*?)(</script>)', s, re.S)
D = json.loads(m.group(2))
D["fases"][0]["forca"] = "1 a 2 séries, segunda (A) e quinta (B); 1 série já é um começo válido"
D["fases"][2]["forca"] = ("2 séries; passar para 10 a 12 repetições quando o topo da faixa sair com técnica válida em 2 sessões; "
                          "core 6 a 8 por lado ou 15 a 25s; terceira sessão opcional (seg/qua/sex alternando A/B) só se recuperado")
D["fases"][2]["caminhada"] = "25 a 30min em 5 dias; no sábado, intervalos moderados opcionais"
D["fases"][3]["forca"] = "2 a 3 séries quando toleradas, A/B em dias não consecutivos; mudar uma variável por vez"
D["automatica"]["sessoes_topo_para_sugerir"] = 2
D["caminhada_por_fase"]["sabado"] = [None, "20 a 25min", "25 a 30min (intervalos opcionais)", "30min (intervalos opcionais)"]
for ex, d in NOVOS.items():
    D["base"][ex] = {"nome": d["nome"], "dose": d["dose"][0], "tipo": d["tipo"]}
    D["exercicios"][ex] = {"doses": d["dose"], "niveis": d["niveis"]}
for dia in D["dias"]:
    if dia["id"] in ordem_dias:
        dia["exercicios"] = ordem_dias[dia["id"]]
D["padroes"] = {k: v[0] for k, v in PADRAO.items()} | {k: v["padrao"] for k, v in NOVOS.items()}
s = s[:m.start(2)] + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]

# ---------------------------------------------------------------- JavaScript
troca('''  var PREFIXO = "manual-anatomico:";
  var CHAVE = PREFIXO + "dados";''',
      '''  // Cópia de comparação: progresso guardado à parte; na 1ª abertura, copia (só lê) o do manual original.
  var PREFIXO = "manual-anatomico-v2:";
  var CHAVE = PREFIXO + "dados";
  if (!memoria.ler(CHAVE)) { var doOriginal = memoria.ler("manual-anatomico:dados"); if (doOriginal) memoria.gravar(CHAVE, doOriginal); }''')

# remove a migração antiga (ela apagaria chaves do manual original)
ini = s.index('  // Versão antiga guardava "manual-anatomico:<dia>:<exercício>"')
fim = s.index('  function guardar() {')
s = s[:ini] + s[fim:]

troca('''  var estado = { marcas: {}, nivel: {}, adiado: {}, fase_fixa: null, ultima_fase: 0 };''',
      '''  var estado = { marcas: {}, nivel: {}, adiado: {}, fase_fixa: null, ultima_fase: 0, retorno: {} };''')
troca('''    if (salvo && salvo.marcas) estado = Object.assign(estado, salvo);
  } catch (e) { /* começa vazio */ }''',
      '''    if (salvo && salvo.marcas) estado = Object.assign(estado, salvo);
  } catch (e) { /* começa vazio */ }
  estado.retorno = estado.retorno || {};''')

# nova lógica de sugestão (algoritmo 7.1)
troca('''  function sugestoes(ex, fase) {
    var p = D.exercicios[ex], a = D.automatica;
    if (!p || !p.niveis.length) return [];
    var atual = nivelAtual(ex), n = sessoes(ex, atual);
    var limite = Math.max(a.sessoes_para_sugerir, (estado.adiado[ex] || 0));
    if (n < limite) return [];
    var L = numeroNivel(ex, atual);''',
      '''  // Respostas "Como foi?" das sessões feitas no nível atual, da mais antiga para a mais recente.
  function historico(ex, id) {
    return Object.keys(estado.marcas).sort().filter(function (dt) { return estado.marcas[dt][ex] === id; })
      .map(function (dt) { return (estado.retorno[dt] || {})[ex] || null; });
  }
  // Decide a orientação (seção 7.1 do relatório): reduzir com dor ou 2 sessões difíceis; evoluir com 2 topos seguidos.
  function decisao(ex) {
    var atual = nivelAtual(ex), h = historico(ex, atual), a = D.automatica;
    var ult = h[h.length - 1], pen = h[h.length - 2];
    if (ult === "dor") return "reduzir-dor";
    if (ult === "dificil" && pen === "dificil") return "reduzir";
    var k = a.sessoes_topo_para_sugerir, topos = h.slice(-k);
    if (topos.length === k && topos.every(function (r) { return r === "topo"; })) return "evoluir";
    var respondidas = h.filter(function (r) { return r; }).length;
    if (!respondidas && h.length >= a.sessoes_para_sugerir) return "evoluir-sem-dados";
    return null;
  }
  function sugestoes(ex, fase) {
    var p = D.exercicios[ex], a = D.automatica;
    if (!p || !p.niveis.length) return [];
    var atual = nivelAtual(ex), n = sessoes(ex, atual);
    var dec = decisao(ex);
    if (dec !== "evoluir" && dec !== "evoluir-sem-dados") return [];
    if (n < (estado.adiado[ex] || 0)) return [];
    var L = numeroNivel(ex, atual);''')

troca('''  function painelSugestao(caixa, selo, ex, fase) {
    var lista = sugestoes(ex, fase);
    limpar(caixa);
    caixa.hidden = !lista.length;
    if (selo) selo.hidden = !lista.length;
    if (!lista.length) return;
    var n = sessoes(ex, nivelAtual(ex));
    caixa.className = "sugestao";
    caixa.appendChild(el("p", {}, [el("strong", { texto: "Hora de evoluir? " }),
      "Você já fez " + n + " sessões deste jeito. Se a última série terminou com 2 a 3 repetições sobrando e sem dor, experimente:"]));''',
      '''  function nivelAnterior(ex) {  // um nível abaixo do atual (ou o nível 1)
    var p = D.exercicios[ex], L = numeroNivel(ex, nivelAtual(ex));
    if (L <= 1) return null;
    var antes = p.niveis.filter(function (v) { return v.nivel === L - 1 && !v.variedade; });
    return antes.length ? antes[antes.length - 1] : { id: "base", nome: D.base[ex].nome };
  }
  function painelReduzir(caixa, ex, dec) {
    var ant = nivelAnterior(ex);
    caixa.className = "sugestao reduzir";
    caixa.appendChild(el("p", {}, [el("strong", { texto: dec === "reduzir-dor" ? "Você marcou dor na última sessão. " : "Duas sessões difíceis seguidas. " }),
      "Na próxima, reduza a dificuldade: menos amplitude, menos repetições, menos carga" + (ant ? " ou volte um nível" : "") +
      ". Se a dor for forte, persistir ou piorar de uma sessão para outra, pare e procure avaliação (veja Segurança)."]));
    if (ant) {
      var b = el("button", { type: "button", "class": "botao", texto: "Voltar para: " + ant.nome });
      b.addEventListener("click", function () { escolherNivel(ex, ant.id); });
      caixa.appendChild(el("div", { "class": "opcao" }, [b]));
    }
  }

  function painelSugestao(caixa, selo, ex, fase) {
    var dec = decisao(ex);
    var lista = sugestoes(ex, fase);
    limpar(caixa);
    if (dec === "reduzir" || dec === "reduzir-dor") {
      caixa.hidden = false; if (selo) selo.hidden = true;
      painelReduzir(caixa, ex, dec);
      return;
    }
    caixa.hidden = !lista.length;
    if (selo) selo.hidden = !lista.length;
    if (!lista.length) return;
    var n = sessoes(ex, nivelAtual(ex));
    caixa.className = "sugestao";
    caixa.appendChild(el("p", {}, [el("strong", { texto: "Hora de evoluir? " }),
      dec === "evoluir"
        ? "Você chegou ao topo da faixa com técnica válida em " + D.automatica.sessoes_topo_para_sugerir + " sessões seguidas. Mude só uma coisa e recomece no início da faixa de repetições. Experimente:"
        : ehForca(ex)
          ? "Você já fez " + n + " sessões deste jeito, sem dizer como foram. Se a última série terminou com 2 a 3 repetições sobrando e sem dor, experimente:"
          : "Você já fez " + n + " sessões deste jeito. Se ficou confortável e sem dor, experimente:"]));''')

# painel "Como foi?"
troca('''  function escolherNivel(ex, id) {''',
      '''  var RESPOSTAS = [
    ["topo", "Topo da faixa, técnica boa"], ["ok", "Dentro da faixa"],
    ["dificil", "Difícil / perdi a forma"], ["dor", "Senti dor"]
  ];
  function ehForca(ex) { var b = D.base[ex]; return !!b && (b.tipo === "forca" || b.tipo === "sustentacao"); }
  function painelRetorno(caixa, dia, ex) {
    if (!caixa) return;
    limpar(caixa);
    var dt = dataDoDia(dia);
    if (!ehForca(ex) || !marcado(dia, ex)) { caixa.hidden = true; return; }
    var atual = (estado.retorno[dt] || {})[ex];
    caixa.hidden = false;
    caixa.className = "retorno";
    caixa.appendChild(el("p", {}, [el("strong", { texto: "Como foi? " }), "Conte a última série com repetições válidas."]));
    var grade = el("div", { "class": "opcoes" });
    RESPOSTAS.forEach(function (r) {
      var b = el("button", { type: "button", "class": "botao", "aria-pressed": String(atual === r[0]), texto: r[1] });
      b.addEventListener("click", function () {
        var reg = estado.retorno[dt] = estado.retorno[dt] || {};
        if (reg[ex] === r[0]) delete reg[ex]; else reg[ex] = r[0];
        if (!Object.keys(reg).length) delete estado.retorno[dt];
        guardar(); atualizarTudo();
        var item = caixa.closest("details.item");
        if (item && reg[ex]) item.open = false;
      });
      grade.appendChild(b);
    });
    caixa.appendChild(grade);
  }

  function escolherNivel(ex, id) {''')

troca('''        painelVariacao(item.querySelector("[data-variacao]"), ex);''',
      '''        painelRetorno(item.querySelector("[data-retorno]"), dia, ex);
        painelVariacao(item.querySelector("[data-variacao]"), ex);''')

# ao marcar: força abre a pergunta; demais fecham como antes. Ao desmarcar/reiniciar: apaga a resposta.
troca('''        if (c.checked) marc[ex] = ex === "caminhada" ? "base" : nivelAtual(ex);
        else delete marc[ex];''',
      '''        if (c.checked) marc[ex] = ex === "caminhada" ? "base" : nivelAtual(ex);
        else { delete marc[ex]; if (estado.retorno[dt]) { delete estado.retorno[dt][ex]; if (!Object.keys(estado.retorno[dt]).length) delete estado.retorno[dt]; } }''')
troca('''          var item = c.closest("details.item"); if (item) item.open = false;''',
      '''          var item = c.closest("details.item");
          if (item) item.open = ehForca(ex);  // força: abre para perguntar "Como foi?"; o resto fecha''')
troca('''      delete estado.marcas[dataDoDia(dia)];
      guardar();''',
      '''      delete estado.marcas[dataDoDia(dia)];
      delete estado.retorno[dataDoDia(dia)];
      guardar();''')

# ---------------------------------------------------------------- limpeza pedida (rodada 3) e base de conhecimento unificada
def corta(padrao, flags=re.S):
    global s
    m = list(re.finditer(padrao, s, flags))
    assert len(m) == 1, (padrao[:60], len(m))
    s = s[:m[0].start()] + s[m[0].end():]

# 4. texto inicial de "Condicionamento em casa": mantém só o título e o botão de tela ligada
corta(r'\n  <p>Manual anatômico de 7 dias.*?</p>')
corta(r'\n  <p>Material educativo para adultos em geral.*?</p>')
# 5. "Antes de começar" (seção e atalho na barra)
corta(r'\n<section class="secao" id="antes">.*?</section>')
corta(r'\n    <a href="#antes">Antes</a>')
# 6. "Regras de todos os dias"
corta(r'<div class="cartao"><h2>Regras de todos os dias</h2>.*?</ul></div>\n')
# 7. "Equilíbrio da semana"
corta(r'<div class="cartao"><h2>Equilíbrio da semana</h2>.*?</div>\n\n')


def a(url, txt):
    return f'<a href="{url}" rel="noopener noreferrer" target="_blank">{txt}</a>'


GRUPOS = [
 ("Diretrizes de atividade física", [
  (a("https://www.who.int/publications/i/item/9789240015128", "OMS — Diretrizes de atividade física e comportamento sedentário"), "150 a 300min moderados ou 75 a 150min vigorosos por semana; força 2+ dias"),
  (a("https://www.cdc.gov/physical-activity-basics/guidelines/adults.html", "CDC — Adult Activity"), "Força envolvendo os grandes grupos musculares em 2+ dias"),
  (a("https://health.gov/sites/default/files/2019-09/Physical_Activity_Guidelines_2nd_edition.pdf", "Physical Activity Guidelines for Americans, 2ª ed."), "Começar pouco e aumentar aos poucos"),
  (a("https://www.nhs.uk/live-well/exercise/physical-activity-guidelines-for-adults-aged-19-to-64/", "NHS — atividade física 19–64 anos"), "Atividade regular e fortalecimento"),
 ]),
 ("Treino de força e progressão", [
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC12965823/", "ACSM (2026) — síntese sobre prescrição de treino resistido"), "2+ sessões e 2 a 3 séries otimizam força; ~10+ séries/semana por grupo para hipertrofia (otimização, não mínimo)"),
  (a("https://pubmed.ncbi.nlm.nih.gov/19204579/", "ACSM — modelos de progressão"), "“+2 a 10%” vale para pesos convencionais; aqui foi adaptado"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7927075/", "Relação carga–adaptação"), "Ampla faixa de cargas funciona com séries difíceis"),
  (a("https://www.sciencedirect.com/science/article/pii/S156816372100012X", "Dose mínima de treino resistido"), "Falha muscular não é necessária"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6383082/", "Elásticos versus treino convencional"), "Ganho de força semelhante; cor do elástico não é unidade de carga"),
  (a("https://pubmed.ncbi.nlm.nih.gov/37133323/", "Peso corporal versus pesos (quadríceps)"), "Hipertrofia semelhante em não treinados, ensaio pequeno"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5812864/", "Flexão versus supino"), "Hipertrofia semelhante de peitoral e tríceps"),
  (a("https://link.springer.com/article/10.1007/s40279-021-01605-8", "Exercício domiciliar em idosos (metanálise)"), "Efeitos pequenos a moderados em força, potência e equilíbrio"),
 ]),
 ("Biomecânica, mobilidade e condicionamento", [
  (a("https://ijspt.scholasticahq.com/article/94600-a-biomechanical-review-of-the-squat-exercise-implications-for-clinical-practice", "Revisão biomecânica do agachamento"), "Profundidade e inclinação redistribuem esforço entre joelho e quadril"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9121296/", "Variações de flexão e ativação muscular"), "EMG não prova superioridade para hipertrofia"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10463540/", "Alongamento e desempenho agudo"), "Alongamento parado longo antes de força pode reduzir desempenho"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6895680/", "Dorsiflexão do tornozelo e agachamento"), "Associação com a mecânica; sem prova de prevenção"),
  (a("https://pubmed.ncbi.nlm.nih.gov/37644585/", "Controle motor e dor no ombro"), "Estudo não randomizado; não generalizar"),
  (a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/", "HIIT domiciliar (revisão e metanálise)"), "Melhora do VO2pico; protocolos muito diferentes"),
 ]),
 ("Segurança e triagem", [
  (a("https://acsm.org/wp-content/uploads/2025/01/acsm-ep-crosswalk.pdf", "ACSM — triagem pré-participação"), "Encaminhar com sintomas ou condição conhecida"),
  (a("http://eparmedx.com/wp-content/uploads/2013/03/January2017PARQPlusUpdated.pdf", "PAR-Q+"), "Questionário de prontidão"),
  (a("https://www.heart.org/en/about-us/heart-attack-and-stroke-symptoms", "American Heart Association — sinais de infarto e AVC"), "Prioridade sobre qualquer meta da sessão"),
  (a("https://www.jospt.org/doi/10.2519/jospt.2021.0304", "Diretriz clínica de dor lombar (JOSPT)"), "Sinais de alerta lombares"),
  (a("https://www.jospt.org/doi/10.2519/jospt.2020.9971", "Patologia grave e dor lombar (JOSPT)"), "Quando encaminhar"),
 ]),
 ("Saúde sexual, pélvica, sono e nutrição", [
  (a("https://pubmed.ncbi.nlm.nih.gov/37814532/", "Khera et al., J Sex Med (2023) — metanálise de 11 ECR"), "Aeróbico e função erétil: +2,8 pontos no IIEF-EF (IC 95% 1,7–3,9); não garante resultado individual"),
  (a("https://pubmed.ncbi.nlm.nih.gov/38937909/", "Chen et al. (2024) — revisão e metanálise"), "Benefício do exercício, sobretudo aeróbico, em homens com disfunção erétil"),
  (a("https://pubmed.ncbi.nlm.nih.gov/30979506/", "Myers &amp; Smith (2019), Physiotherapy"), "Assoalho pélvico: resultados promissores, protocolo ideal indefinido"),
  (a("https://www.gloshospitals.nhs.uk/your-visit/patient-information-leaflets/pelvic-floor-exercises-men/", "Gloucestershire Hospitals NHS — assoalho pélvico masculino"), "Informação complementar; Kegel não obrigatório"),
  (a("https://pubmed.ncbi.nlm.nih.gov/30374942/", "Stutz et al., Sports Med (2019)"), "Horário do exercício e sono"),
  (a("https://www.nhs.uk/live-well/healthy-weight/managing-your-weight/healthy-ways-to-gain-weight/", "NHS — ganho de peso saudável"), "Evitar déficit calórico quando o objetivo é ganhar peso"),
 ]),
 ("Execução dos exercícios", [
  (a("https://www.nhs.uk/live-well/exercise/strength-exercises/", "NHS — Strength exercises"), ""),
  (a("https://www.nhs.uk/live-well/exercise/flexibility-exercises/", "NHS — Flexibility exercises"), ""),
  (a("https://www.mayoclinic.org/healthy-lifestyle/fitness/in-depth/core-strength/art-20546851", "Mayo Clinic — Core strength"), ""),
  (a("https://www.hss.edu/health-library/move-better/hip-flexor-stretch", "HSS — Hip flexor stretch"), ""),
  (a("https://www.nasm.org/resource-center/exercise-library", "NASM — Exercise library"), ""),
  (a("https://www.nasm.org/resource-center/exercise-library/static-butterfly-stretch", "NASM — Static butterfly stretch"), ""),
  (a("https://www.nhs.uk/mental-health/self-help/guides-tools-and-activities/breathing-exercises-for-stress/", "NHS — Breathing exercises for stress"), ""),
 ]),
 ("Modelo 3D", [
  ("MakeHuman / MPFB2 — malha, esqueleto e pesos", "CC0 1.0 (dados)"),
  ("MakeHuman 1.x — alvos de forma (macrodetails)", "CC0 1.0 (dados)"),
  ("de Leva P. (1996), J Biomech 29(9):1223–1230", "massa dos segmentos corporais, usada na checagem de equilíbrio das animações"),
 ]),
]
grupos_html = "".join(
    f'\n      <h3>{t}</h3><ul>' + "".join(f"<li>{x}{(' — ' + d) if d else ''}</li>" for x, d in itens) + "</ul>"
    for t, itens in GRUPOS)
BASE = f'''<details><summary>Base de conhecimento</summary>
      <h3>Como ler a evidência</h3>
      <p>Cada orientação tem um tipo: recomendação de saúde pública, resultado de estudo, instrução técnica, inferência
      biomecânica, regra do app, alerta clínico ou lacuna de evidência. A confiança vale para a afirmação, não para o
      exercício inteiro.</p>
      <ul>
        <li><strong>Alta:</strong> metas populacionais de atividade (OMS, CDC) e sinais cardiovasculares de emergência.</li>
        <li><strong>Moderada-alta:</strong> treino resistido em geral para força e função em adultos saudáveis.</li>
        <li><strong>Moderada:</strong> elásticos com ganho de força semelhante a pesos; exercício domiciliar em idosos saudáveis; aeróbico e função erétil.</li>
        <li><strong>Baixa-moderada:</strong> estudos pequenos, eletromiografia (EMG), preprints e extrapolações de idade ou equipamento.</li>
        <li><strong>Baixa:</strong> sequências de progressão, cadências e dicas de técnica (orientação prática).</li>
      </ul>
      <h3>Limites</h3>
      <p>As metas são populacionais; estudos com elástico e peso corporal são pequenos e curtos; há pouca evidência de
      longo prazo com um único halter; EMG mede ativação, não ganho; nenhuma regra de dor, cadência, amplitude ou aumento
      semanal vale para todos; prevenção de lesão tem muitas causas e não depende de um exercício só. Fortalecimento e
      mobilidade servem à função física geral, não como tratamento sexual comprovado; glúteo e assoalho pélvico são
      estruturas distintas.</p>{grupos_html}
    </details>
'''
ini = s.index('<h2>Fontes e limites</h2>\n  <div class="cartao">\n') + len('<h2>Fontes e limites</h2>\n  <div class="cartao">\n')
fim = s.index('    <p class="rodape">Material educativo, de uso pessoal.')
s = s[:ini] + "    " + BASE + s[fim:]

open(DEST, "w", encoding="utf-8").write(s)
print("ok", len(s))
