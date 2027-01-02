import json,datetime
from pathlib import Path
D=Path('pautas/2027-01-03/v1');U='https://eleandrogr.github.io/mentor-midias/';B=U+str(D)+'/'
CLT='https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
ex=lambda d,f:{"dado":d,"fonte":"exemplo (conta)","frase":f,"url":None}
A=dict(st="87a56881c478014a77f2f5d128c4d11e",capa="d7b589cbdb1eb256c5256f802db35d16",s2="392ba07482930789e478d87c0716e11c",s3="1fb81b73076bd84de4035a7bd2e165bb",s4="8776e18c1ab0564496189dded0a29e30",s5="630a70174f5ae148a83d472145647e4a",ps2="0acb76230732c5b231c5e4ae2cf75436",ps3="c52cf75930091efa4296226961388a3a",reel="a3a293aa7fae8e66cc9a74d3370c499b",pr="f30e52afdad0679350f800a5d5cd9ae6")
conf=json.load(open(D/'conferencia.json'))
# ---- p1 story
c1="Responda este story com SEGURO e eu te mando o checklist da apólice"
p1={"id":"p1","ordem":1,"formato":"story","linkedin":False,"teste":False,"modulo":"Contratos","fundo":"blue","titulo":"Domingo, 3/1. Quando vence o seguro da minha loja?","angulo":"pergunta do dia",
"brief":{"angulo":"pergunta do dia / mini-dica","tema":"Contratos: ler a apólice do seguro da loja no começo do ano — fim da vigência, valor segurado comparado com o estoque e os equipamentos de hoje, franquia e exclusões","cliente_ideal":"Dono de loja, oficina ou clínica que contratou o seguro há anos, renova sem ler e não sabe se o valor segurado ainda cobre o estoque e os equipamentos","objetivo":"lead (resposta SEGURO)","cta":c1,"teste_do_envio":"Mandaria para o sócio ou para o corretor, para revisarem a apólice juntos na segunda"},
"arte":"Domingo, 3/1. Quando vence o seguro da minha loja? / Olho a apólice hoje (5 minutos): 1 A data de fim da vigência · 2 Valor segurado × estoque e equipamentos de hoje · 3 O que não cobre: franquia e exclusões / Dúvida? Ligo para o corretor na segunda. / Responda este story com SEGURO e eu te mando o checklist da apólice. / Hoje, 12h15, no feed: fornecedor de férias e o meu estoque.",
"material":{"nome":"Checklist da apólice do seguro da loja (PDF: vigência e renovação, valor segurado × estoque e equipamentos, coberturas, franquia, exclusões e mensagem pronta para o corretor)","url":U+"materiais/checklist-apolice-do-seguro.pdf"},
"fontes":[ex("Sem número de fonte externa","a arte não tem dado; '5 minutos' é a proposta de leitura, não estatística")],
"capa":B+"p1/story.png","previa_asset":A['st'],"midias_asset":[A['st']],"posters_asset":[None],
"arquivos":{"instagram":[B+"p1/story.png"],"facebook":B+"p1/story.png","linkedin":None},
"redes":{"instagram":{"horario":"08:40","legenda":"","hashtags":[],"tipo":"story"},"facebook":{"horario":"08:45","legenda":"","hashtags":[],"tipo":"story"},"linkedin":None},
"conferencia":conf['p1']}
# ---- p2 carrossel
c2="Comente FORNECEDOR que eu te mando a planilha do estoque até a volta do fornecedor."
conta=("Exemplo: vendo 4 peças por dia e o fornecedor só volta a entregar em 20 dias. Até a próxima entrega preciso de 4 × 20 = 80 peças. Tenho 40: o estoque acaba no 10º dia e a prateleira fica 10 dias vazia.\n\n"
"A conta que eu faço antes de ele fechar: venda por dia × dias até a próxima entrega − estoque de hoje = quanto pedir antes. No exemplo, 80 − 40 = 40 peças. Dias até a entrega = dias fechado + prazo de entrega.")
ps="1. Pergunto aos 5 principais fornecedores quando fecham e quando volta a entrega.\n2. Listo os 20 produtos que mais vendo, com a venda média por dia.\n3. Faço a conta de cada um.\n4. Faço o pedido antes de ele fechar, com o prazo de entrega confirmado.\n5. Marco a volta na agenda e confiro o estoque toda segunda.\n\nValores de exemplo."
p2={"id":"p2","ordem":2,"formato":"carrossel","linkedin":True,"teste":False,"modulo":"Estoque","fundo":"cloud","titulo":"Meu fornecedor vai dar férias coletivas. Meu estoque aguenta?","angulo":"educativo",
"brief":{"angulo":"educativo","tema":"Estoque: fornecedor que para em janeiro (férias coletivas, inventário) — venda por dia × dias até a próxima entrega − estoque de hoje = quanto pedir antes de ele fechar; exemplo 4/dia × 20 dias = 80, tenho 40, peço 40 (o estoque acaba no 10º dia)","cliente_ideal":"Dono de loja, distribuidora ou pequena indústria que repõe com poucos fornecedores e descobre em janeiro, com o pedido já feito, que a entrega só volta no fim do mês","objetivo":"salvamento","cta":c2,"teste_do_envio":"Mandaria para quem faz as compras e para o gerente da loja, para fazerem a conta dos 20 produtos antes de segunda"},
"material":{"nome":"Planilha do estoque até a volta do fornecedor (xlsx: uma linha por produto com venda por dia, estoque, data da volta e prazo de entrega; calcula dias até a entrega, quanto preciso, quanto pedir, quantos dias o estoque aguenta, data em que acaba e situação)","url":U+"materiais/planilha-estoque-ate-a-volta-do-fornecedor.xlsx"},
"fontes":[ex("4 por dia × 20 dias = 80 peças; tenho 40; peço 40; acaba no 10º dia","valores de exemplo, marcados em todos os slides ('Valores de exemplo'); contas conferidas em código (assert) e na planilha (LibreOffice)")],
"capa":B+"p2/capa.png","previa_asset":A['capa'],"midias_asset":[A['capa'],A['s2'],A['s3'],A['s4'],A['s5']],"posters_asset":[None,A['ps2'],A['ps3'],None,None],
"arquivos":{"instagram":[B+"p2/"+x for x in ("capa.png","ig_s2.mp4","ig_s3.mp4","s4.png","s5.png")],"facebook":B+"p2/facebook.mp4","linkedin":B+"p2/linkedin.mp4"},
"redes":{"instagram":{"horario":"12:15","legenda":f"Meu fornecedor vai dar férias coletivas. Meu estoque aguenta?\n\n{conta}\n\nNa prática, esta semana:\n{ps}\n\n{c2}","hashtags":["#estoque","#gestaodeestoque","#compras","#pequenasempresas","#varejo"],"tipo":"post"},
"facebook":{"horario":"12:30","legenda":f"Seu fornecedor vai parar em janeiro. O seu estoque aguenta até ele voltar?\n\n{conta}\n\nNa prática: pergunte a data de volta aos 5 principais fornecedores e faça a conta dos produtos que mais vendem antes de eles fecharem.\n\n{c2}","hashtags":["#estoque"],"tipo":"reel"},
"linkedin":{"horario":"12:45","legenda":f"Janeiro é mês de férias coletivas em muito fornecedor. O seu estoque aguenta até a próxima entrega?\n\n{conta}\n\nO que eu faria esta semana:\n{ps}\n\n{c2}","hashtags":["#gestaodeestoque","#pequenasempresas","#gestao"]}},
"conferencia":conf['p2']}
# ---- p3 reel
c3="Comente PRAZO que eu te mando a planilha dos prazos de experiência."
p3={"id":"p3","ordem":3,"formato":"reel","linkedin":False,"teste":False,"modulo":"Pessoas","fundo":"night","titulo":"Contratei em 1º/12 com 45 dias de experiência. E agora?","angulo":"dor",
"brief":{"angulo":"dor","tema":"Pessoas: contrato de experiência de quem entrou em dezembro — no máximo 90 dias (CLT, art. 445, parágrafo único) e uma só prorrogação (art. 451); exemplo: início em 1º/12 com 45 dias vence em 14/01, +45 dias vai até 28/02","cliente_ideal":"Dono de loja ou serviço que contratou para o fim de ano em experiência e não anotou quando vence cada prazo","objetivo":"lead (comentário PRAZO)","cta":c3,"teste_do_envio":"Mandaria para o contador ou para quem cuida da folha, para conferirem os vencimentos de janeiro"},
"material":{"nome":"Planilha dos prazos de experiência (xlsx: uma linha por pessoa com início, 1º prazo e prorrogação; calcula vencimentos, limite de 90 dias, dias que faltam e situação)","url":U+"materiais/planilha-prazos-de-experiencia.xlsx"},
"fontes":[{"dado":"contrato de experiência de no máximo 90 dias; prorrogado mais de uma vez passa a valer sem prazo","fonte":"CLT (Decreto-Lei 5.452/1943), art. 445, parágrafo único, e art. 451 (Planalto)","frase":"art. 445, parágrafo único: \"O contrato de experiência não poderá exceder de 90 (noventa) dias.\" art. 451: \"O contrato de trabalho por prazo determinado que, tácita ou expressamente, for prorrogado mais de uma vez passará a vigorar sem determinação de prazo.\"","url":CLT},
ex("Início em 1º/12/2026, 45 + 45 dias: 1º prazo vence em 14/01/2027, limite em 28/02/2027","datas de exemplo, marcadas no vídeo ('exemplo'); contadas em dias corridos incluindo o dia do início, conferidas em código (assert) e na planilha (LibreOffice)")],
"capa":B+"p3/poster_reel.jpg","previa_asset":A['pr'],"midias_asset":[A['reel']],"posters_asset":[A['pr']],
"arquivos":{"instagram":[B+"p3/reel.mp4"],"facebook":B+"p3/reel.mp4","linkedin":None},
"redes":{"instagram":{"horario":"18:30","legenda":f"Contratei em 1º/12 com 45 dias de experiência. O que acontece em janeiro?\n\nO contrato de experiência não pode passar de 90 dias (CLT, art. 445, parágrafo único) e só pode ser prorrogado uma vez: na segunda prorrogação, passa a valer sem prazo (CLT, art. 451). No exemplo, o 1º prazo vence em 14/01 e o limite é 28/02.\n\nFonte: {CLT}\n\nNa prática, esta semana:\n1. Anoto quando vence cada contrato.\n2. Decido antes se prorrogo, por escrito.\n3. Passou de 90 dias, vira contrato sem prazo.\n\nDatas de exemplo. Na dúvida, confirme com o contador.\n\n"+c3,"hashtags":["#contratodeexperiencia","#clt","#departamentopessoal","#pequenasempresas","#gestao"],"tipo":"reel"},
"facebook":{"horario":"18:45","legenda":f"Quem você contratou em dezembro em experiência: você sabe quando vence?\n\nNo máximo 90 dias e uma só prorrogação (CLT, arts. 445 e 451). Quem entrou em 1º/12 com 45 dias tem o 1º prazo vencendo em 14/01 (exemplo).\n\nFonte: {CLT}\n\n"+c3,"hashtags":["#departamentopessoal"],"tipo":"reel"},"linkedin":None},
"conferencia":conf['p3']}
obs=("As 3 peças foram produzidas. BUFFER: list_posts na organização da Mentor (6aefab98f8cdcb8bed5e3fe8) devolveu de novo 'GraphQL error: Account is not allowed to perform this action' (HTTP 403), com saldo de créditos da API em 0. Segui, como nas pautas desde 13/12, porque aqui o conector só serve para ler métricas; sem reconectar a conta no Buffer, esta pauta também não será agendada. "
"Sem métricas novas: usados os aprendizados de 10/12 (config/aprendizados não foi regravado); os testes de 19/12 a 2/1 seguem sem leitura. Sem prints do Mentor (marca/telas e marca/telas-site não existem) e sem vídeo de gente real novo: nenhuma peça mostra a tela do sistema. "
"Carrossel (Estoque) e reel (Pessoas) não repetem Financeiro e Contratos de 2/1. Dia sem teste (3/5 foi em 2/1; o 4/5 do CTA no quadro 0 fica para 4/1). Ponto de pedido geral já saiu em 21/11; aqui o ângulo é o fornecedor que para em janeiro. "
"Reel: conteúdo trabalhista geral (CLT, arts. 445 e 451); 'passou de 90 dias vira contrato sem prazo' é a leitura corrente desses artigos: vale o contador de vocês olhar antes de aprovar.")
P={"data":"2027-01-03","versao":1,"status":"pendente","regras":"v2","volume":"v3","modulo":"Estoque","pilar":"Estoque","tema":"Domingo, 3 de janeiro de 2027: quando vence o seguro da loja (story), o estoque até a volta do fornecedor em férias coletivas (carrossel) e o prazo do contrato de experiência de quem entrou em dezembro (reel)","comentario":"","criado_em":now,"atualizado_em":now,"prazo_texto":"Aprove até as 21h de hoje",
"teste":None,
"confirme":["Story: 'Quando vence o seguro da minha loja?', 'Olho a apólice hoje' e 'Ligo para o corretor na segunda' na sua voz. Você revisa o seguro assim? Se não, troque por 'Você sabe quando vence o seguro da sua loja?'.",
"Story: a peça sai no domingo, 3/1, às 08:40. Você ou a equipe respondem SEGURO no domingo?",
"Carrossel: 'A conta que eu faço antes de ele fechar', 'Pergunto aos 5 principais fornecedores' na sua voz; 4 por dia, 20 dias e 40 peças são exemplo. Se preferir, troque por 'A conta para fazer antes de ele fechar'.",
"Reel: 'Contratei em 1º/12 com 45 dias de experiência' na sua voz; datas de exemplo. Se não for o seu caso, troque por 'Contratou em 1º/12 com 45 dias de experiência?'.",
"Reel (trabalhista): 'Passou de 90 dias, vira contrato sem prazo' e 'prorrogo por escrito' (recomendação, não exigência da lei). Quer que o contador revise antes de publicar?",
"Produto: o Mentor mostra a venda média por dia de cada produto e o estoque de hoje? E avisa o vencimento do contrato de experiência no módulo Pessoas? Se sim, posso pôr a tela no slide 3 do carrossel ou no passo 1 do reel, se você mandar o print."],
"observacoes":obs,
"aprendizados_usados":["Story acima do carrossel em todos os dias comparáveis (confiança média): story PNG com CTA de resposta e chamada para o carrossel.","Story em PNG (story em vídeo descartado em 07/12).","Problema de gancho: conteúdo já visível no quadro 0 do reel e duração curta (12,6 s).","Teste de 1 post a cada 2 dias: 3/1 sem teste (3/5 em 2/1).","Aprendizados de 10/12 (sem leitura nova: Buffer 403)."],
"brief":{"contexto":"Domingo, 3/1/2027. Último 1º quadro previsto: reel de 2/1 em night, então 3/1 abre em blue, cloud, night. 2/1: story Pessoas, carrossel Financeiro e reel Contratos; 3/1: story Contratos, carrossel Estoque e reel Pessoas. Sem teste (3/5 do CTA no quadro 0 em 2/1)."},"pecas":[p1,p2,p3],"buffer":{}}
W=lambda n,o:(D/n).write_text(json.dumps(o,ensure_ascii=False,indent=1))
W('pauta.json',P)
W('brief.json',{"contexto":P["brief"]["contexto"],"teste":P["teste"],**{p["id"]:{"formato":p["formato"],"fundo":p["fundo"],"modulo":p["modulo"],**p["brief"]} for p in P["pecas"]}})
W('copy.json',{**{p["id"]:{"titulo":p["titulo"],"arte":p.get("arte"),"redes":p["redes"]} for p in P["pecas"]},"confirme":P["confirme"]})
W('fontes.json',{p["id"]:p["fontes"] for p in P["pecas"]})
W('conceito.json',[{"peca":"p1","big_ideas":{"segura":"pergunta + 3 itens","ousada":"cartão 'Olho a apólice hoje' com os 3 pontos","estranha":"escudo rachado","escolhida":"ousada","por_que":"o cartão já é o checklist; o contorno de escudo entra só como decoração"},"quebra_de_padrao":"contorno de escudo sangrando pela direita","formato":"story","fundo_inicial":"blue"},
{"peca":"p2","big_ideas":{"segura":"lista de passos","ousada":"barras 'preciso 80 × tenho 40' e 20 quadradinhos de dias, com 10 vazios, e '20 dias' gigante no fundo do s2","estranha":"prateleira esvaziando","escolhida":"ousada","por_que":"os dias vazios mostram de cara o buraco na prateleira"},"quebra_de_padrao":"'20 dias' gigante sangrando na base do s2","formato":"carrossel","fundo_inicial":"cloud","capa":json.load(open(D/'p2/capa.json')),"semente_trilha":32},
{"peca":"p3","big_ideas":{"segura":"texto da lei","ousada":"cartão do contrato no quadro 0 com 'Vence em: ?' pulsando e linha do tempo 45 + 45 dias na cena 2","estranha":"cronômetro de 90 dias","escolhida":"ousada","por_que":"o campo vazio do vencimento é o gancho e está na tela no quadro 0"},"quebra_de_padrao":"'90' gigante sangrando na cena 2","formato":"reel","fundo_inicial":"night","semente_trilha":33}])
for p in P["pecas"]:
    for f in [p["capa"],p["material"]["url"],*p["arquivos"]["instagram"],p["arquivos"]["facebook"],p["arquivos"]["linkedin"]]:
        if f: assert Path(f.replace(U,'')).exists(),f
    for r in p["redes"].values():
        if r and r["legenda"]: n=len(r["legenda"])+sum(len(h)+1 for h in r["hashtags"]); print(p['id'],n,len(r["legenda"].split('\n')[0])); assert n<2200 and '!' not in r["legenda"]
print('ok')
