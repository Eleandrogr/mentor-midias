import json,re,datetime as dt
from pathlib import Path
D=Path('pautas/2027-01-02/v1'); V='pautas/2027-01-01/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Pessoas): a reunião de 10 minutos do 1º sábado
css=est('/p1/story.html')+'''
 .seg{display:none}
 .rel2{position:absolute;right:-170px;top:640px;width:420px;height:420px;border:30px solid rgba(30,39,46,.12);border-radius:50%}
 .rel2:after{content:"";position:absolute;left:180px;top:70px;width:26px;height:150px;background:rgba(30,39,46,.12);border-radius:13px;transform-origin:bottom center;transform:rotate(60deg)}
 .ex .ps .p{font-size:40px}
 .ex .nota{font:600 26px "Geist Mono",monospace;color:#5B6670;margin-top:16px;text-transform:uppercase}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="rel2 livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:96px">1º sábado de 2027. Minha equipe sabe o plano de janeiro?</div></div>
<div><div class="ex"><div class="tt"><span>Reunião antes de abrir</span><small>10 minutos</small></div>
<div class="ps" style="margin-top:22px">{P(["A meta de vendas de janeiro","Quem folga e quando","O que muda na loja este mês"])}</div>
<div class="nota">Em pé, com todo mundo junto.</div></div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">EQUIPE</div><div class="s">e eu te mando a pauta da reunião de 10 minutos.</div><div class="c">Hoje, 12h15, no feed: quanto tempo guardo as notas.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Financeiro): posso jogar fora as notas de 2021?
F1='Fonte: Código Tributário Nacional (Lei 5.172/1966), art. 173, I.'
F2='Fonte: CTN, arts. 174 e 195, parágrafo único; Lei Complementar 123/2006, art. 26, II.'
FT='Fonte: CTN (Lei 5.172/1966), arts. 173, 174 e 195; LC 123/2006, art. 26, II.'
base=est('/p2/s2.html')+'''
 .anos{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:40px}
 .anos .c{height:150px;border-radius:16px;background:rgba(245,246,250,.10);display:flex;flex-direction:column;align-items:center;justify-content:center;font:600 34px "Geist Mono",monospace;color:#F5F6FA}
 .anos .c small{font:600 24px "Geist",sans-serif;color:#A3AFB8;margin-top:6px}
 .anos .c.z{background:transparent;border:3px dashed rgba(245,246,250,.45)}
 .anos .c.k{background:var(--cyan);color:var(--night)}.anos .c.k small{color:var(--night)}
 .fim{display:flex;justify-content:space-between;align-items:baseline;gap:24px;margin-top:26px;font-size:38px;font-weight:600}
 .fim b{font:600 42px "Geist Mono",monospace;color:var(--cyan)}
 .ct .f{white-space:normal;font-size:46px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
ANOS=[(2021,'nota','z'),(2022,'ano 1',''),(2023,'ano 2',''),(2024,'ano 3',''),(2025,'ano 4',''),(2026,'ano 5','k')]
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    pu=f'data-pulsa="{o+2.6:.1f}" data-som="impacto"'
    cs=''.join(f'<div class="c {k}" data-in="{o+.15*i:.2f}" data-from="zoom" {pu if k=="k" else ""}>{a}<small>{r}</small></div>' for i,(a,r,k) in enumerate(ANOS))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:auto;bottom:-60px;font-size:360px" data-flutua>5 anos</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">O fisco tem 5 anos. Contados de 1º de janeiro.</div>
<div class="anos">{cs}</div>
<div class="fim" data-in="{o+1.3:.1f}" data-from="left"><span style="white-space:nowrap">Nota de março/2021</span><b style="white-space:nowrap">vai até 31/12/2026</b></div>
<div class="cmp" style="border-color:var(--cyan)" data-in="{o+2.0:.1f}" data-from="left">O prazo começa no ano seguinte ao da nota.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F1} Exemplo de data.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:96px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Mas 2021 ainda pode voltar.</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">Imposto lançado ou declarado<small>tem mais 5 anos para ser cobrado (art. 174)</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">Livros e comprovantes<small>guardo até acabar o prazo da cobrança (art. 195)</small></div></div>
<div class="cmp" style="margin-top:36px" data-in="{o+1.8:.1f}" data-from="left" data-pulsa="{o+2.5:.1f}" data-som="impacto">No Simples, a LC 123 manda guardar os papéis da apuração.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
passos=[("Separo os papéis por ano","Uma caixa ou pasta por ano."),("Digitalizo notas e recibos","Arquivo com o mês no nome."),("Separo os papéis de funcionário","Folha, FGTS e férias têm outros prazos."),("Levo a lista ao contador","Antes de descartar qualquer ano."),("Descarto só com o ok dele","Picotado, nunca no lixo comum.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha gaveta de 2027</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Regra geral de impostos; fraude e processo em andamento mudam o prazo. {FT}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do arquivo de documentos.'
(D/'p2/s2.html').write_text(doc(s2(True,5.4,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.4,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'GAVETA',T,0,170)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Arrumei a gaveta. Jogo fora as notas de 2021?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Prazo para lançar","5 anos",100,"#C5CBD3",-0.3,"")}{bar("Prazo para cobrar","+ 5 anos",100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Regra geral dos impostos.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">Fonte: CTN (Lei 5.172/1966), arts. 173 e 174.</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,5.2,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'GAVETA',T,2.6,170)))
json.dump({"fundo":"cloud","titulo":"Arrumei a gaveta. Jogo fora as notas de 2021?","apoio":"Regra geral dos impostos. Fonte: CTN (Lei 5.172/1966), arts. 173 e 174.","previa":{"tipo":"barras","series":[{"rotulo":"Lançar","valor":5},{"rotulo":"Cobrar","valor":5,"destaque":True}],"sufixo":" anos"},"chamada":"Arraste antes de jogar fora"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Contratos, teste 3/5 CTA no quadro 0): orçamento sem validade
EMI=dt.date(2026,12,20); VAL=EMI+dt.timedelta(days=10); assert VAL==dt.date(2026,12,30)
rc=est('/p3/reel.html')+'''
 .orc2{background:#F5F6FA;color:var(--night);border-radius:28px;padding:28px 36px;margin-top:44px;display:flex;flex-direction:column;gap:12px}
 .orc2 .h{font:800 44px "Saira";text-transform:uppercase;line-height:1;display:flex;justify-content:space-between;align-items:baseline}
 .orc2 .h small{font:600 26px "Geist Mono",monospace;color:#5B6670}
 .orc2 .l{display:flex;justify-content:space-between;align-items:baseline;font-size:40px;border-bottom:2px solid #D8DCE2;padding-bottom:10px}
 .orc2 .l b{font:600 44px "Geist Mono",monospace}
 .orc2 .l.v{border:0;color:var(--blue);font-weight:600}.orc2 .l.v b{border-bottom:4px dashed var(--blue);min-width:220px;text-align:right}
 .dias{display:grid;grid-template-columns:repeat(11,1fr);gap:8px;margin-top:40px}
 .dias i{height:110px;border-radius:10px;background:rgba(30,39,46,.18);display:flex;align-items:flex-end;justify-content:center;font:600 24px "Geist Mono",monospace;font-style:normal;color:#fff;padding-bottom:8px}
 .dias i.k{background:var(--night)}
 .dl{display:flex;justify-content:space-between;font:600 34px "Geist Mono",monospace;margin-top:12px;color:#fff}
'''
ch=lambda k,i: f'<div class="chip {k}" data-in="{i}">Comente VALIDADE</div>'
dias=''.join(f'<i class="{"k" if n in (0,10) else ""}" data-in="{0.3+0.08*n:.2f}" data-from="zoom">{(EMI+dt.timedelta(days=n)).day}</i>' for n in range(11))
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.0" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div>{ch("","-1")}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Dei orçamento em 20/12. Vale em janeiro?</div>
<div class="orc2" data-in="-0.7" data-from="left"><div class="h"><span>Orçamento</span><small>serviço</small></div>
<div class="l"><span>Pintura da fachada</span><b>R$ 4.800</b></div><div class="l"><span>Entregue ao cliente</span><b>20/12</b></div>
<div class="l v" data-pulsa="1.6" data-som="impacto"><span>Válido até</span><b>?</b></div></div>
<div class="tag" data-in="-0.9">exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>10</div>{ch("az","0")}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Sem prazo escrito, vale 10 dias.</div>
<div class="dias">{dias}</div><div class="dl" data-in="0.4"><span>20/12 recebeu</span><span>30/12 venceu</span></div>
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.6" data-from="left" data-pulsa="2.3" data-som="impacto">Em janeiro, o preço pode mudar.</div>
<p class="ap" style="font-size:28px;margin-top:18px;color:rgba(255,255,255,.95)" data-in="0.2">Fonte: Código de Defesa do Consumidor (Lei 8.078/1990), art. 40, § 1º.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta">{ch("cl","0")}<div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Escrevo "válido até" em todo orçamento</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Conto do dia em que o cliente recebe</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Aprovado, o preço só muda com acordo</span></div></div></div></section>
{cta(True,'VALIDADE','que eu te mando o modelo de orçamento com validade.',2.4,170)}'''))
print('ok',VAL)
