import json,re
from pathlib import Path
D=Path('pautas/2026-12-27/v1'); V='pautas/2026-12-26/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Contratos): cheque pré-datado
css=est('/p1/story.html')+'''
 .env{display:none}
 .chq{position:absolute;right:-230px;top:600px;width:520px;height:250px;border:30px solid rgba(30,39,46,.12);border-radius:26px}
 .chq:after{content:"";position:absolute;left:40px;right:120px;bottom:40px;height:0;border-bottom:16px solid rgba(30,39,46,.12)}
 .ch{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px;padding:16px 0;border-bottom:2px dashed #C5CBD3}
 .ch span{font:600 38px "Geist Mono",monospace;color:#5B6670}.ch b{font:800 72px "Saira";line-height:1;white-space:nowrap}
 .rr{display:grid;grid-template-columns:1fr auto;gap:18px;align-items:baseline;margin-top:16px;font-size:36px;font-weight:600}
 .rr b{font:800 46px "Saira";text-transform:uppercase;line-height:1;white-space:nowrap}
 .rr.k b{color:var(--blue)}
 .rr small{grid-column:1/3;font:600 24px "Geist Mono",monospace;color:#5B6670;margin-top:-8px}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="chq livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:100px">Recebi cheque para janeiro. Deposito antes?</div></div>
<div><div class="ex"><div class="tt"><span>Cheque pré-datado</span><small>exemplo</small></div>
<div class="ch"><span>Bom para 15/01</span><b>{br(1200)}</b></div>
<div class="rr"><span>Se eu deposito hoje</span><b>o banco paga</b><small>Lei 7.357/1985, art. 32</small></div>
<div class="rr k"><span>Mas o cliente pode</span><b>pedir dano moral</b><small>STJ, Súmula 370</small></div></div>
<div class="ps" style="margin-top:24px">{P(["Anoto a data combinada de cada cheque","Lanço como conta a receber nessa data","Deposito só no dia combinado"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">CHEQUE</div><div class="s">e eu te mando a planilha dos cheques pré-datados.</div><div class="c">Hoje, 12h15, no feed: vendi mais. Cresci mesmo?</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Financeiro): crescimento real × IPCA
IPCA=4.82; V25=500000; V26=520000
corr=round(V25*(1+IPCA/100)); assert corr==524100
nom=(V26/V25-1)*100; real=(V26/corr-1)*100; falta=corr-V26
assert round(nom,1)==4.0 and round(real,1)==-0.8 and falta==4100
pc=lambda v,d=2: f'{v:.{d}f}'.replace('.',',')
base=est('/p2/s2.html')+'''
.iv .l b{font-size:96px}
.iv .bx small{display:block;font:600 26px "Geist Mono";color:#A3AFB8;text-transform:uppercase;margin-top:4px}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    w=nom/IPCA*100
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-80px;top:1010px;font-size:360px" data-flutua>{pc(IPCA)}%</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Os preços subiram {pc(IPCA)}% em 12 meses.</div>
<div class="iv"><div class="bx" data-in="{o+.2:.1f}" data-from="left"><div class="l"><span>Minhas vendas<small>exemplo</small></span><b>+{pc(nom,1)}%</b></div><div class="tr"><i style="width:{w:.1f}%;background:#5D6A75" data-growx="{o+.3:.1f}" data-dur="0.9"></i></div></div>
<div class="bx d" data-in="{o+1.0:.1f}" data-from="left" data-pulsa="{o+1.8:.1f}" data-som="impacto"><div class="l"><span>Inflação (IPCA)<small>IBGE</small></span><b>+{pc(IPCA)}%</b></div><div class="tr"><i style="width:100%;background:var(--cyan)" data-growx="{o+1.1:.1f}" data-dur="0.9"></i></div></div></div>
<div class="rg" style="font-size:42px;margin-top:30px" data-in="{o+2.4:.1f}" data-from="left">Corrigido pela inflação, vendi menos.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Fonte: IBGE, IPCA de 12 meses até novembro de 2026.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">A conta do meu ano</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">2025: {br(V25)}<small>× 1,0482 = {br(corr)} só para empatar</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">2026: {br(V26)}<small>+{pc(nom,1)}% no caixa</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b>{pc(real,1).replace("-","−")}%</b><span>de crescimento real</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">Faltaram {br(falta)} para empatar.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Valores de exemplo. IPCA: IBGE, 12 meses até nov/2026.</p></div></section>'''
passos=[("Somo 2026","Vendas de janeiro a dezembro."),("Pego 2025","Mesmo período, mesma loja."),("Corrijo 2025","Multiplico por 1,0482."),("Comparo","Passei ou fiquei abaixo?"),("Faço por mês","Acho o mês que puxou para baixo.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Cresci de verdade?</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Em janeiro, troco pelo IPCA de dezembro do IBGE.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do crescimento real.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.2,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'CRESCI',T,0,190)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Vendi mais que em 2025. Cresci mesmo?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Minhas vendas (exemplo)","+"+pc(nom,1)+"%",round(nom/IPCA*100,1),"#C5CBD3",-0.3,"")}{bar("Inflação (IPCA)","+"+pc(IPCA)+"%",100,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Se as vendas sobem menos que os preços, eu encolhi.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">Fonte: IBGE, IPCA de 12 meses até novembro de 2026.</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'CRESCI',T,2.6,170)))
json.dump({"fundo":"cloud","titulo":"Vendi mais que em 2025. Cresci mesmo?","apoio":"Exemplo. Inflação: IBGE, IPCA em 12 meses.","previa":{"tipo":"barras","series":[{"rotulo":"Minhas vendas","valor":round(nom,1)},{"rotulo":"Inflação","valor":IPCA,"destaque":True}],"sufixo":"%"},"chamada":"Arraste para ver a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Vendas): melhores clientes de 2026 — teste 5/5 (abre com cena ilustrada: pódio)
rc=est('/p3/reel.html')+'''
.pod{margin-top:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:end;height:575px}
.pod .c{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.pod .av{width:120px;height:120px;border-radius:50%;background:#F5F6FA;color:var(--night);font:800 64px "Saira";display:flex;align-items:center;justify-content:center;margin-bottom:16px}
.pod .v{font:600 36px "Geist Mono",monospace;margin-bottom:14px;white-space:nowrap}
.pod .d{width:100%;border-radius:18px 18px 0 0;background:#3A454F;display:flex;align-items:flex-start;justify-content:center;padding-top:20px;font:800 74px "Saira";color:#A3AFB8}
.pod .c.k .av{background:var(--cyan)}.pod .c.k .v{color:var(--cyan)}.pod .c.k .d{background:var(--cyan);color:var(--night)}
.tag{font:600 28px "Geist Mono",monospace;color:#A3AFB8;text-transform:uppercase;margin-top:30px}
.hb{margin-top:46px;display:flex;flex-direction:column;gap:34px}
.hb .l{display:flex;justify-content:space-between;align-items:baseline;font-size:44px;font-weight:600}
.hb .l b{font:800 96px "Saira";line-height:1}
.hb .tr{height:70px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.14);margin-top:10px}
.hb .tr i{position:absolute;inset:0 auto 0 0;border-radius:16px}
.hb .k b{color:var(--night)}
'''
cl=[("B",15100,2,"2º",270),("A",18400,1,"1º",350),("C",12900,3,"3º",200)]
def podio():
    s=''
    for k,(n,v,pos,t,h) in enumerate(cl):
        s+=f'<div class="c {"k" if pos==1 else ""}" data-in="{-0.9+0.1*k:.1f}" data-from="down"><div class="av">{n}</div><div class="v">{br(v)}</div><div class="d" style="height:{h}px">{t}</div></div>'
    return s
TOT,TOP=300,30; pt,po=45,55; assert TOP/TOT==0.10 and pt+po==100
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.3" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:96px;margin-top:36px" data-palavras data-in="-0.9" data-ritmo="0.06">Quem foram meus 10 melhores clientes?</div>
<div class="pod">{podio()}</div><div class="tag" data-in="-0.9">Compras em 2026 · exemplo</div>
<div class="sm" data-in="1.5" data-from="left" data-pulsa="2.1" data-som="impacto">Sei o nome. <b>Não sei o valor.</b></div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1460px" data-in="0" data-flutua>10%</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Exemplo: {TOT} clientes no ano.</div>
<div class="hb"><div class="k" data-in="0.4" data-from="left"><div class="l"><span>Os {TOP} maiores</span><b>{pt}%</b></div><div class="tr"><i style="width:{pt/po*100:.1f}%;background:var(--night)" data-growx="0.5" data-dur="0.9"></i></div></div>
<div data-in="1.1" data-from="left"><div class="l"><span>Os outros {TOT-TOP}</span><b>{po}%</b></div><div class="tr"><i style="width:100%;background:rgba(255,255,255,.55)" data-growx="1.2" data-dur="0.9"></i></div></div></div>
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.9" data-from="left" data-pulsa="2.4" data-som="impacto">Poucos clientes, quase metade da venda.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Valores de exemplo. Faça a conta com as suas vendas.</p></div></section>
<section class="cena cloud" data-dur="3.3" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Somo o que cada cliente comprou</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Ordeno do maior para o menor</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Mando mensagem aos 10 primeiros</span></div></div></div></section>
{cta(True,'CLIENTES','que eu te mando a planilha dos melhores clientes.',2.2,170)}'''))
