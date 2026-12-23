import json,re,datetime as dt
from pathlib import Path
D=Path('pautas/2026-12-24/v1'); V='pautas/2026-12-23/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Vendas): os campeões do Natal e o dia em que acabaram
css=est('/p1/story.html')+'''
 .doc{display:none}
 .m{grid-template-columns:1fr 170px 230px}.m span{white-space:nowrap}
 .est{position:absolute;right:-190px;top:540px;width:440px;height:440px;border:34px solid rgba(30,39,46,.12);border-radius:50%}
 .est:after{content:"";position:absolute;left:50%;top:-34px;bottom:-34px;width:34px;margin-left:-17px;background:rgba(30,39,46,.12)}
'''
prod=[('Pisca-pisca','120 un.','acabou 20/12'),('Panetone','80 un.','acabou 22/12'),('Papel de presente','60 rolos','não acabou')]
acab=sum(1 for *_,m in prod if m.startswith('acabou'))
assert acab==2
li=''.join(f'<div class="m {"f" if m.startswith("acabou") else ""}"><span>{a}</span><span style="text-align:left;color:inherit">{q}</span><span>{m}</span></div>' for a,q,m in prod)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="est livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:104px">Hoje fecho o Natal. O que mais vendeu?</div></div>
<div><div class="ex"><div class="tt"><span>Mais vendidos do Natal</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Acabaram antes do dia 24</span><b>2 de 3</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Anoto hoje os 5 que mais venderam","Marco o dia em que cada um acabou","Em 2027, compro mais desses, e antes"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">TOP5</div><div class="s">e eu te mando a planilha dos campeões do Natal.</div><div class="c">Hoje, 12h15, no feed: mercadoria com defeito.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Contratos): defeito na mercadoria do fornecedor (CC arts. 441, 442, 445, 446)
base=est('/p2/s2.html')+'.pc .l{grid-template-columns:270px 1fr 210px}'
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
ent=dt.date(2026,12,5); lim=ent+dt.timedelta(days=30)
assert lim==dt.date(2027,1,4)
F2='Fonte: Código Civil, arts. 441, 442 e 445.'
F3='Exemplo: entrega em 05/12. Fonte: Código Civil, arts. 445 e 446.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    rows=[("Escondido",30/180*100,"30 dias",False),("Aparece depois",100,"180 dias",True)]
    li=''.join(f'<div class="l" data-in="{o+.1+.4*i:.2f}" data-from="left"><span>{r}</span><div class="tr">'+(f'<u style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></u>' if k else f'<i style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></i>')+f'</div><b>{v}</b></div>' for i,(r,w,v,k) in enumerate(rows))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-80px;top:1010px;font-size:420px" data-flutua>30</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:96px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Entre empresas, vale o Código Civil.</div>
<div class="pc">{li}</div>
<div class="et2"><div class="l" data-in="{o+1.3:.1f}" data-from="left"><span>Posso devolver</span><b>e desfazer</b></div><div class="l k" data-in="{o+1.9:.1f}" data-from="left"><span>Ou fico com ela</span><b data-pulsa="{o+2.5:.1f}" data-som="impacto">com desconto</b></div></div>
<div class="rg" style="font-size:38px" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.7:.1f}">Bem móvel: 30 dias da entrega.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Chegou dia 5. Reclamo até quando?</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Defeito escondido<b>04/01</b><small>30 dias depois da entrega</small></div><div class="b" data-in="{o+1.1:.1f}" data-from="right">Tem garantia no contrato?<b data-pulsa="{o+1.8:.1f}">30 dias</b><small>para avisar, depois que descobri</small></div></div>
<div class="cmp" style="margin-top:40px" data-in="{o+2.5:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}" data-som="impacto">Aviso por escrito, não no balcão.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Separo as peças com defeito","E fotografo cada uma."),("Acho a data de entrega na nota","Conto 30 dias a partir dela."),("Aviso o fornecedor por escrito","E-mail ou WhatsApp, com as fotos."),("Peço troca, devolução ou desconto","E guardo a resposta."),("Confiro se o contrato dá garantia","E levo a dúvida ao advogado.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Defeito na compra do Natal</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: Código Civil, arts. 441 a 446.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha dos prazos do fornecedor.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'DEFEITO',T,0,180)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">A mercadoria do Natal veio com defeito. Ainda reclamo?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Defeito escondido, bem móvel","30 dias",round(30/180*100,2),"#C5CBD3",-0.3,"")}{bar("Defeito que só aparece depois","até 180 dias",100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Compra entre empresas.<br>Fonte: Código Civil, art. 445.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.9,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'DEFEITO',T,2.6,150)))
json.dump({"fundo":"cloud","titulo":"A mercadoria do Natal veio com defeito. Ainda reclamo?","apoio":"Compra entre empresas. Fonte: Código Civil, art. 445.","previa":{"tipo":"barras","series":[{"rotulo":"Defeito escondido","valor":30},{"rotulo":"Aparece depois (máx.)","valor":180,"destaque":True}],"sufixo":" dias"},"chamada":"Arraste para ver os prazos"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Estoque): sobrou enfeite de Natal, guardo até 2027?
rc=est('/p3/reel.html')+'''
.night .at .kn{color:#F5F6FA}.night .at .kn .t{background:rgba(245,246,250,.10)}.night .at .kn .t i{background:var(--cyan)}
.mes{display:grid;grid-template-columns:repeat(12,1fr);gap:10px;margin-top:46px}
.mes div{display:flex;flex-direction:column;align-items:center;gap:10px;font:600 30px "Geist Mono",monospace;color:#A3AFB8}
.mes i{display:block;width:100%;height:90px;border-radius:12px;background:#46535E}
.mes .v i{background:var(--cyan)}.mes .v{color:var(--cyan)}
'''
qt,custo,preco,desc=40,25,50,0.30
tc=qt*custo; tp=qt*preco; pn=preco*(1-desc); tn=qt*pn
assert tc==1000 and tp==2000 and pn==35 and tn==1400 and tn-tc==400
MES=''.join(f'<div class="{"v" if k==11 else ""}" data-in="{-0.6+.09*k:.2f}" data-from="down"><i></i>{m}</div>' for k,m in enumerate('JFMAMJJASOND'))
def b2(r,val,w,i,k=''): return f'<div class="{k}" data-in="{i}" data-from="left"><div class="h"><span>{r}</span><b>{val}</b></div><div class="t"><i style="width:{w:.2f}%" data-growx="{i+.1:.1f}" data-dur="0.8"></i></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.4" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:112px;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Sobrou enfeite de Natal. Guardo até 2027?</div>
<div class="at" style="gap:14px;margin-top:70px">{b2("40 enfeites a R$ 25 cada","R$ 1.000",100,-0.7,"kn")}</div>
<div class="mes">{MES}</div>
<div class="sm" data-in="1.3" data-from="left" data-pulsa="1.9" data-som="impacto">R$ 1.000 parados <b>por 11 meses.</b></div><p class="ap" style="font-size:34px;margin-top:20px;color:#A3AFB8" data-in="-0.5">Valores de exemplo.</p></div></section>
<section class="cena blue" data-dur="4.0" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1500px" data-in="0" data-flutua>− 30%</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Vendo dia 26 com 30% de desconto.</div>
<div class="at" style="gap:12px;margin-top:30px">{b2("Preço cheio: 40 × R$ 50","R$ 2.000",100,.3)}{b2("Com desconto: 40 × R$ 35","R$ 1.400",70,.8,"k")}{b2("O que paguei","R$ 1.000",50,1.3)}</div>
<div class="fala" style="font-size:50px;margin-top:22px;max-width:780px;color:var(--night)" data-in="2.1" data-from="left" data-pulsa="2.8" data-som="impacto">Ainda fico R$ 400 acima do custo.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, no dia 26</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Separo o que só vende no Natal</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Dou desconto sem passar do custo</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>O que sobrar em 10/01, conto e guardo</span></div></div></div></section>
{cta(True,'ENFEITE','que eu te mando a planilha da sobra do Natal.',2.0,170)}'''))
