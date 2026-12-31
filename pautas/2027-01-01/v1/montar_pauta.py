import json,datetime,sys
from pathlib import Path
D=Path('pautas/2027-01-01/v1');U='https://eleandrogr.github.io/mentor-midias/';B=U+str(D)+'/'
DOU='https://www.in.gov.br/web/dou/-/portaria-mgi-n-10.334-de-28-de-dezembro-de-2026-753080987'
ATL='https://atlaspublico.com.br/regulacao/dou/portaria-mgi-n-10-334-de-28-de-dezembro-de-2026-1076376'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
ex=lambda d,f:{"dado":d,"fonte":"exemplo (conta)","frase":f,"url":None}
A=dict(st="80b8fdf101f88fbb32871dc9351bcd80",capa="8db5da997afa9104fc582218c1a3e008",s2="f070c21eb66407d73a2def9bf74a79ef",s3="30aebd5dd9494e6b972d83a3a93c82e4",s4="b0f4a2d2708398cc3af4c039ac9e8a8b",s5="65cd1c9b557c56c23398fc7109178170",ps2="362adc31273744fef9f196368234869f",ps3="6951734ccdfc5d0dc314343f90cb18b9",reel="4f599985ab7431f30aa0aaf779f4ffdc",pr="bad93c71995ba63cc464306e120de330")
conf=json.load(open(D/'conferencia.json'))
# ---- p1 story
c1="Responda este story com SEGUNDA e eu te mando o painel de 5 números da semana"
p1={"id":"p1","ordem":1,"formato":"story","linkedin":False,"teste":False,"modulo":"Financeiro","fundo":"blue","titulo":"2027 começou. Que número eu olho toda segunda?","angulo":"pergunta do dia",
"brief":{"angulo":"pergunta do dia / mini-dica","tema":"Financeiro: começar 2027 com um painel de segunda-feira de 5 minutos (caixa hoje, vendas da semana, contas dos próximos 7 dias)","cliente_ideal":"Dono de comércio ou de prestadora de serviço que só olha o caixa quando falta dinheiro e quer começar o ano com uma rotina simples","objetivo":"lead (resposta SEGUNDA)","cta":c1,"teste_do_envio":"Mandaria para o sócio ou para quem cuida do financeiro, para combinarem o horário do painel toda segunda"},
"arte":"2027 começou. Que número eu olho toda segunda? / Meu painel de segunda (5 minutos): 1 Quanto tenho no caixa hoje · 2 Quanto vendi na semana · 3 O que vence nos próximos 7 dias / Mesmo dia, mesma hora, toda semana. / Responda este story com SEGUNDA e eu te mando o painel de 5 números da semana. / Hoje, 12h15, no feed: os feriados de 2027.",
"material":{"nome":"Painel de segunda-feira (xlsx com fórmulas: 26 semanas, saldo, vendas da semana, contas de 7 dias, a receber em atraso, itens sem estoque, variação das vendas e alerta 'caixa cobre as contas da semana?')","url":U+"materiais/planilha-painel-da-segunda.xlsx"},
"fontes":[ex("Sem número de fonte externa","a arte não tem dado; '5 minutos' e '7 dias' são a proposta do painel, não estatística")],
"capa":B+"p1/story.png","previa_asset":A['st'],"midias_asset":[A['st']],"posters_asset":[None],
"arquivos":{"instagram":[B+"p1/story.png"],"facebook":B+"p1/story.png","linkedin":None},
"redes":{"instagram":{"horario":"08:40","legenda":"","hashtags":[],"tipo":"story"},"facebook":{"horario":"08:45","legenda":"","hashtags":[],"tipo":"story"},"linkedin":None},
"conferencia":conf['p1']}
# ---- p2 carrossel
c2="Comente FERIADOS que eu te mando o calendário de 2027 para a escala."
conta=("O calendário oficial de 2027 (Portaria MGI nº 10.334/2026, publicada no Diário Oficial em 29/12) tem 10 feriados nacionais.\n\n"
"7 caem de segunda a sexta. 3 caem no sábado: 1/5, 20/11 e 25/12.\n\n"
"Três caem na terça: 7/9, 12/10 e 2/11. E o Carnaval (8 e 9/2) é ponto facultativo, não feriado nacional.")
ps="1. Anoto os 10 nacionais na escala, com o dia da semana.\n2. Somo os feriados do meu estado e da minha cidade.\n3. Decido agora as 3 pontes de terça e aviso a equipe.\n4. Defino quem trabalha em cada feriado e quando sai a folga.\n5. Confiro a convenção coletiva com o contador.\n\nFeriados estaduais e municipais não entram na conta dos 10."
p2={"id":"p2","ordem":2,"formato":"carrossel","linkedin":True,"teste":False,"modulo":"Pessoas","fundo":"cloud","titulo":"Vou montar a escala de 2027. Que feriado cai em dia útil?","angulo":"educativo",
"brief":{"angulo":"educativo","tema":"Pessoas: os 10 feriados nacionais de 2027 (Portaria MGI nº 10.334/2026), 7 em dia útil e 3 no sábado; 3 na terça (ponte); Carnaval é ponto facultativo; montar a escala do ano em janeiro","cliente_ideal":"Dono de loja, clínica ou prestadora de serviço com 3 a 20 funcionários que monta a escala mês a mês e descobre o feriado na véspera","objetivo":"salvamento","cta":c2,"teste_do_envio":"Mandaria para o gerente ou para quem faz a escala, e para o contador conferir a convenção coletiva"},
"material":{"nome":"Calendário de feriados de 2027 para a escala (xlsx: 10 feriados nacionais e pontos facultativos com dia da semana por fórmula, linhas para estaduais e municipais, quem trabalha, folga e ponte, contagens automáticas)","url":U+"materiais/planilha-feriados-2027.xlsx"},
"fontes":[{"dado":"10 feriados nacionais em 2027 (1/1, 26/3, 21/4, 1/5, 7/9, 12/10, 2/11, 15/11, 20/11, 25/12); Carnaval 8 e 9/2 e Corpus Christi 27/5 como ponto facultativo","fonte":"Ministério da Gestão e da Inovação em Serviços Públicos, Portaria MGI nº 10.334, de 28/12/2026, art. 1º (DOU de 29/12/2026)","frase":"\"Ficam divulgados os dias de feriados nacionais e estabelecidos os dias de ponto facultativo no ano de 2027\" (art. 1º, seguido da lista de datas)","url":DOU},
ex("7 em dia útil, 3 no sábado, 3 na terça, 3 na sexta ou segunda","dia da semana calculado em código (gerar.py, assert) e por fórmula na planilha (LibreOffice: 10, 7, 3, 3)")],
"capa":B+"p2/capa.png","previa_asset":A['capa'],"midias_asset":[A['capa'],A['s2'],A['s3'],A['s4'],A['s5']],"posters_asset":[None,A['ps2'],A['ps3'],None,None],
"arquivos":{"instagram":[B+"p2/"+x for x in ("capa.png","ig_s2.mp4","ig_s3.mp4","s4.png","s5.png")],"facebook":B+"p2/facebook.mp4","linkedin":B+"p2/linkedin.mp4"},
"redes":{"instagram":{"horario":"12:15","legenda":f"Vou montar a escala de 2027. Que feriado cai em dia útil?\n\n{conta}\n\nFonte: Portaria MGI nº 10.334/2026 (Diário Oficial da União): {DOU}\n\nNa prática, esta semana:\n{ps}\n\n{c2}","hashtags":["#feriados2027","#gestaodepessoas","#pequenasempresas","#escaladetrabalho","#gestao"],"tipo":"post"},
"facebook":{"horario":"12:30","legenda":f"Você já sabe quais feriados de 2027 caem em dia útil?\n\n{conta}\n\nFonte: {DOU}\n\nNa prática: monte a escala do ano agora, some os feriados do seu estado e da sua cidade e decida as pontes antes da véspera.\n\n{c2}","hashtags":["#feriados2027"],"tipo":"reel"},
"linkedin":{"horario":"12:45","legenda":f"Primeiro dia de 2027. Já sei quais feriados caem em dia útil?\n\n{conta}\n\nFonte: {DOU}\n\nO que eu faria esta semana:\n{ps}\n\n{c2}","hashtags":["#gestaodepessoas","#pequenasempresas","#gestao"]}},
"conferencia":conf['p2']}
# ---- p3 reel
c3="Comente HORA que eu te mando a planilha de vendas por hora."
p3={"id":"p3","ordem":3,"formato":"reel","linkedin":False,"teste":False,"modulo":"Vendas","fundo":"night","titulo":"Abro às 8h. Quem compra antes das 9h?","angulo":"dor",
"brief":{"angulo":"dor","tema":"Vendas: olhar as vendas por hora do dia para pôr a equipe onde a venda está; exemplo de um sábado: 8h às 9h R$ 180 com 3 pessoas (R$ 60 por pessoa) × 16h às 17h R$ 1.050 com 3 pessoas (R$ 350 por pessoa)","cliente_ideal":"Dono de loja de rua, padaria ou farmácia que abre cedo com a equipe toda e sente a loja vazia na primeira hora","objetivo":"alcance","cta":c3,"teste_do_envio":"Mandaria para o gerente da loja, para revisarem juntos a escala de entrada e de almoço de janeiro"},
"material":{"nome":"Planilha de vendas por hora (xlsx com fórmulas: vendas, nº de vendas e pessoas por hora; venda por pessoa, ticket médio, % do dia e a hora que menos vende)","url":U+"materiais/planilha-vendas-por-hora.xlsx"},
"fontes":[ex("8h às 9h R$ 180, 11h às 12h R$ 820, 16h às 17h R$ 1.050; 3 pessoas → R$ 60 e R$ 350 por pessoa","valores de exemplo, marcados no vídeo ('exemplo' e 'Exemplo: vendas de um sábado'); conta conferida em código (assert) e na planilha (LibreOffice: R$ 60 e R$ 350)")],
"capa":B+"p3/poster_reel.jpg","previa_asset":A['pr'],"midias_asset":[A['reel']],"posters_asset":[A['pr']],
"arquivos":{"instagram":[B+"p3/reel.mp4"],"facebook":B+"p3/reel.mp4","linkedin":None},
"redes":{"instagram":{"horario":"18:30","legenda":"Abro às 8h com a equipe toda. Quem compra antes das 9h?\n\nExemplo de um sábado: das 8h às 9h, R$ 180 vendidos com 3 pessoas na loja. R$ 60 por pessoa. Das 16h às 17h, R$ 1.050 com as mesmas 3 pessoas. R$ 350 por pessoa.\n\nA hora fraca usa a mesma equipe da hora forte.\n\nNa prática, esta semana:\n1. Tiro as vendas por hora de dezembro.\n2. Marco a hora que menos vende.\n3. Mudo a escala (entrada, almoço, folga), não o atendimento.\n\nValores de exemplo.\n\n"+c3,"hashtags":["#varejo","#vendas","#gestaodeequipe","#pequenasempresas","#gestao"],"tipo":"reel"},
"facebook":{"horario":"18:45","legenda":"Você sabe quanto vende em cada hora do dia?\n\nExemplo: das 8h às 9h, R$ 180 com 3 pessoas atendendo. Das 16h às 17h, R$ 1.050 com as mesmas 3. Ponha gente onde a venda está: mude a escala, não o atendimento.\n\n"+c3,"hashtags":["#varejo"],"tipo":"reel"},"linkedin":None},
"conferencia":conf['p3']}
obs=("As 3 peças foram produzidas. BUFFER: get_aggregated_post_metrics na organização da Mentor (6aefab98f8cdcb8bed5e3fe8) devolveu de novo 'GraphQL error: Account is not allowed to perform this action' (HTTP 403), com saldo de créditos da API em 0. Segui, como nas pautas desde 13/12, porque aqui o conector só serve para ler métricas; sem reconectar a conta no Buffer, esta pauta também não será agendada. "
"Sem métricas novas: usados os aprendizados de 10/12 (config/aprendizados não foi regravado); os testes de 19 a 31/12 seguem sem leitura. Sem prints do Mentor (marca/telas e marca/telas-site não existem): nenhuma peça mostra a tela do sistema. "
"Carrossel (Pessoas) e reel (Vendas) não repetem Financeiro e Contratos de 31/12. Sem teste hoje (31/12 teve o 2/5; o 3/5 do CTA no quadro 0 fica para 02/01). "
"Feriados de 2027: a página do Diário Oficial (in.gov.br) não abriu daqui; conferi o texto da portaria na reprodução do DOU no Atlas Público ("+ATL+") e as datas batem com a matéria do SBT News. Vale abrir o link do DOU antes de aprovar. "
"A Paixão de Cristo (26/3) está na lista de feriados nacionais da portaria; o Carnaval e Corpus Christi são ponto facultativo. "
"Hoje é 1º de janeiro (feriado): se preferir não publicar no feriado, rejeite e eu refaço para outra data.")
P={"data":"2027-01-01","versao":1,"status":"pendente","regras":"v2","volume":"v3","modulo":"Pessoas","pilar":"Pessoas","tema":"Sexta, 1º de janeiro de 2027: o painel de segunda-feira (story), os feriados nacionais de 2027 na escala (carrossel) e as vendas por hora do dia (reel)","comentario":"","criado_em":now,"atualizado_em":now,"prazo_texto":"Aprove até as 21h de hoje","teste":None,
"confirme":["Story: '2027 começou. Que número eu olho toda segunda?' e 'Meu painel de segunda' na sua voz. Você faz mesmo esse painel? Se não, troque por 'Que número você olha toda segunda?'.",
"Story: a peça sai em 1º/1 (feriado) às 08:40. Você ou a equipe respondem SEGUNDA no feriado?",
"Carrossel: 'Vou montar a escala de 2027', 'Anoto', 'Decido as 3 pontes' na sua voz. Se preferir, troque por 'Monte a escala de 2027'.",
"Carrossel: o slide 4 diz 'Confiro a convenção coletiva com o contador'. Quer manter essa orientação geral (sem citar lei de trabalho em feriado)?",
"Reel: 'Abro às 8h' e 'Ponho gente onde a venda está' na sua voz; R$ 180, R$ 820, R$ 1.050 e 3 pessoas são exemplo. Se não for o seu caso, troque por 'A loja abre às 8h. Quem compra antes das 9h?'.",
"Reel (produto): o Mentor tira relatório de vendas por hora? Se sim, posso trocar o passo 1 por 'Tiro as vendas por hora no Mentor' e mostrar a tela, se você mandar o print."],
"observacoes":obs,
"aprendizados_usados":["Story acima do carrossel em todos os dias comparáveis (confiança média): story PNG com CTA de resposta e chamada para o carrossel.","Story em PNG (story em vídeo descartado em 07/12).","Problema de gancho: conteúdo já visível no quadro 0 do reel e duração curta (12,8 s).","Aprendizados de 10/12 (sem leitura nova: Buffer 403)."],
"brief":{"contexto":"Sexta, 1º/1/2027 (feriado). Último 1º quadro previsto: reel de 31/12 em night, então 1º/1 abre em blue, cloud, night. 31/12: story Vendas, carrossel Financeiro e reel Contratos; 1º/1: story Financeiro, carrossel Pessoas e reel Vendas. Sem teste (31/12 teve o 2/5)."},"pecas":[p1,p2,p3],"buffer":{}}
W=lambda n,o:(D/n).write_text(json.dumps(o,ensure_ascii=False,indent=1))
W('pauta.json',P)
W('brief.json',{"contexto":P["brief"]["contexto"],"teste":None,**{p["id"]:{"formato":p["formato"],"fundo":p["fundo"],"modulo":p["modulo"],**p["brief"]} for p in P["pecas"]}})
W('copy.json',{**{p["id"]:{"titulo":p["titulo"],"arte":p.get("arte"),"redes":p["redes"]} for p in P["pecas"]},"confirme":P["confirme"]})
W('fontes.json',{p["id"]:p["fontes"] for p in P["pecas"]})
W('conceito.json',[{"peca":"p1","big_ideas":{"segura":"pergunta + 3 itens","ousada":"cartão 'Meu painel de segunda' com os 3 números","estranha":"relógio gigante","escolhida":"ousada","por_que":"o cartão já é a dica; o contorno de relógio entra só como decoração"},"quebra_de_padrao":"contorno de relógio sangrando pela direita","formato":"story","fundo_inicial":"blue"},
{"peca":"p2","big_ideas":{"segura":"lista de datas","ousada":"barras 7 dia útil × 3 sábado e '2027' gigante sangrando no s2","estranha":"calendário rasgado","escolhida":"ousada","por_que":"as barras mostram de cara quantos feriados mexem na escala"},"quebra_de_padrao":"'2027' gigante sangrando no s2","formato":"carrossel","fundo_inicial":"cloud","capa":json.load(open(D/'p2/capa.json')),"semente_trilha":3646},
{"peca":"p3","big_ideas":{"segura":"tabela por hora","ousada":"barras por hora no quadro 0 com a 1ª hora em destaque e '8h' gigante na cena 2","estranha":"relógio girando","escolhida":"ousada","por_que":"a barra curta das 8h é o gancho visual e está na tela no quadro 0"},"quebra_de_padrao":"'8h' gigante sangrando na cena 2","formato":"reel","fundo_inicial":"night","semente_trilha":3647}])
for p in P["pecas"]:
    for f in [p["capa"],p["material"]["url"],*p["arquivos"]["instagram"],p["arquivos"]["facebook"],p["arquivos"]["linkedin"]]:
        if f: assert Path(f.replace(U,'')).exists(),f
    for r in p["redes"].values():
        if r and r["legenda"]: n=len(r["legenda"])+sum(len(h)+1 for h in r["hashtags"]); print(p['id'],n,len(r["legenda"].split('\n')[0])); assert n<2200 and '!' not in r["legenda"]
print('ok')
