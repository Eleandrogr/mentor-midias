import json,re,datetime as dt
from pathlib import Path
D=Path('pautas/2026-12-25/v1'); V='pautas/2026-12-24/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Pessoas): quem trabalha no feriado de 1º de janeiro
css=est('/p1/story.html')+'''
 .est{display:none}
 .m{grid-template-columns:1fr 220px 240px}
 .tt2 b{font-size:64px !important}.m span{white-space:nowrap}
 .fte{font-size:28px;color:#5B6670;margin-top:14px}
 .cal{position:absolute;right:-180px;top:560px;width:420px;height:440px;border:34px solid rgba(30,39,46,.12);border-radius:40px}
 .cal:after{content:"";position:absolute;left:-34px;right:-34px;top:70px;height:34px;background:rgba(30,39,46,.12)}
'''
esc=[('Ana','trabalha','folga 05/01'),('Bruno','trabalha','em dobro'),('Carla','folga','—')]
assert sum(1 for _,t,_ in esc if t=='trabalha')==2
li=''.join(f'<div class="m {"f" if t=="trabalha" else ""}"><span>{a}</span><span style="text-align:left;color:inherit">{t}</span><span>{c}</span></div>' for a,t,c in esc)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cal livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:100px">Hoje é Natal. E no dia 1º, quem trabalha?</div></div>
<div><div class="ex"><div class="tt"><span>Escala de 01/01</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Feriado trabalhado</span><b>dobro ou folga</b></div>
<div class="fte">Fonte: Lei 605/1949, art. 9º.</div></div>
<div class="ps" style="margin-top:24px">{P(["Confiro a convenção do sindicato","Fecho hoje quem trabalha no dia 1º","Combino com cada um: folga ou dobro"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">ESCALA</div><div class="s">e eu te mando a planilha da escala do Ano-Novo.</div><div class="c">Hoje, 12h15, no feed: quanto vou vender em janeiro.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Vendas): previsão de janeiro com as vendas da própria loja
base=est('/p2/s2.html')+'.pc .l{grid-template-columns:270px 1fr 230px}.dia>*{min-width:0}.dia .b b{font-size:70px !important}.dia .b small{display:block}'
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
d25,j26,d26,dias=60000,39000,70000,26
fat=j26/d25; prev=d26*fat; dia=prev/dias
assert abs(fat-0.65)<1e-9 and round(prev)==45500 and round(dia)==1750
FX='Valores de exemplo: use os da sua loja.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    rows=[("Dez/25",100,"R$ 60 mil",False),("Jan/26",65,"R$ 39 mil",True)]
    li=''.join(f'<div class="l" data-in="{o+.1+.4*i:.2f}" data-from="left"><span>{r}</span><div class="tr">'+(f'<u style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></u>' if k else f'<i style="width:{w:.2f}%" data-growx="{o+.3+.4*i:.2f}" data-dur="0.7"></i>')+f'</div><b>{v}</b></div>' for i,(r,w,v,k) in enumerate(rows))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-80px;top:1010px;font-size:380px" data-flutua>65%</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:96px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Olho o janeiro passado da minha loja.</div>
<div class="pc">{li}</div>
<div class="et2"><div class="l" data-in="{o+1.3:.1f}" data-from="left"><span>Janeiro ÷ dezembro</span><b>39 ÷ 60</b></div><div class="l k" data-in="{o+1.9:.1f}" data-from="left"><span>Janeiro vendeu, de dezembro</span><b data-pulsa="{o+2.5:.1f}" data-som="impacto">65%</b></div></div>
<div class="rg" style="font-size:38px" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.7:.1f}">É a queda da minha loja.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{FX}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Dezembro de 2026 fechou em R$ 70 mil.</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Janeiro previsto<b>R$ 45.500</b><small>70 mil × 65%</small></div><div class="b" data-in="{o+1.1:.1f}" data-from="right">Meta por dia<b data-pulsa="{o+1.8:.1f}">R$ 1.750</b><small>em 26 dias de loja aberta</small></div></div>
<div class="cmp" style="margin-top:40px" data-in="{o+2.5:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}" data-som="impacto">Compro e monto a escala para isso.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{FX}</p></div></section>'''
passos=[("Abro as vendas de dez/25 e jan/26","No sistema, no caderno ou no extrato."),("Divido janeiro por dezembro","Essa é a queda da minha loja."),("Multiplico pelo dezembro de 2026","Esse é o meu janeiro previsto."),("Ajusto compras e escala","Para janeiro, não para dezembro."),("Confiro toda segunda-feira","Se a venda ficou acima ou abaixo.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha previsão de janeiro</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Conta pronta com as vendas da sua loja.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha da previsão de janeiro.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'JANEIRO',T,0,180)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Janeiro chega. Quanto vou vender?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Dezembro de 2026","R$ 70 mil",100,"#C5CBD3",-0.3,"")}{bar("Janeiro de 2027 (previsto)","R$ 45,5 mil",65,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Conta com as vendas da própria loja.<br>Valores de exemplo.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.9,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'JANEIRO',T,2.6,150)))
json.dump({"fundo":"cloud","titulo":"Janeiro chega. Quanto vou vender?","apoio":"Conta com as vendas da própria loja. Valores de exemplo.","previa":{"tipo":"barras","series":[{"rotulo":"Dez/26","valor":70},{"rotulo":"Jan/27 previsto","valor":45.5,"destaque":True}],"sufixo":" mil"},"chamada":"Arraste para ver a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Financeiro, teste 4/5 abertura ilustrada): vendi no cartão, quanto entra em janeiro
rc=est('/p3/reel.html')+'''
.maq{position:relative;width:440px;height:600px;margin:150px 0 0 0}
.maq .cp{position:absolute;inset:0;border-radius:56px;background:#46535E;box-shadow:inset 0 -26px 0 #3A454F}
.maq .tl{position:absolute;left:30px;right:30px;top:120px;height:150px;border-radius:22px;background:#2C363E;display:flex;flex-direction:column;justify-content:center;padding:0 26px;font:600 30px "Geist";color:#A3AFB8}
.maq .tl b{font:800 58px "Saira";color:var(--cyan);line-height:1;white-space:nowrap;letter-spacing:-1px}
.maq .tc{position:absolute;left:60px;right:60px;top:310px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.maq .tc i{display:block;height:54px;border-radius:14px;background:#5B6670}
.maq .rc{position:absolute;left:400px;top:-40px;width:400px;background:#F5F6FA;color:var(--night);border-radius:18px;padding:24px 28px;font:600 32px "Geist";line-height:1.35;box-shadow:0 14px 0 rgba(0,0,0,.18)}
.maq .rc b{display:block;font:800 40px "Saira";margin-bottom:6px}
.maq .rc span{display:flex;justify-content:space-between;font-family:"Geist Mono"}
.maq .rc em{font-style:normal;color:#5B6670}
'''
v1x,v3x=15000,15000
jan=v1x+v3x/3; fev=v3x/3; mar=v3x/3
assert jan==20000 and fev==5000 and mar==5000 and jan+fev+mar==v1x+v3x==30000
TC=''.join(f'<i data-in="{-0.9+.05*k:.2f}" data-from="down"></i>' for k in range(6))
def b2(r,val,w,i,k=''): return f'<div class="{k}" data-in="{i}" data-from="left"><div class="h"><span>{r}</span><b>{val}</b></div><div class="t"><i style="width:{w:.2f}%" data-growx="{i+.1:.1f}" data-dur="0.8"></i></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:108px;margin-top:70px" data-palavras data-in="-0.9" data-ritmo="0.07">Vendi muito no cartão. Quanto entra em janeiro?</div>
<div class="maq" style="margin-top:60px"><div class="cp" data-in="-0.9"></div><div class="tl" data-in="-0.8">Crédito em dezembro<b>R$ 30.000</b></div><div class="tc">{TC}</div>
<div class="rc" data-in="-0.6" data-from="down" data-som="pop"><b>Comprovantes</b><span><em>1x</em>R$ 15.000</span><span><em>3x</em>R$ 15.000</span></div></div>
<div class="sm" data-in="1.4" data-from="left" data-pulsa="2.0" data-som="impacto">Nem tudo cai <b>em janeiro.</b></div><p class="ap" style="font-size:34px;margin-top:20px;color:#A3AFB8" data-in="-0.5">Valores de exemplo.</p></div></section>
<section class="cena blue" data-dur="4.0" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1500px" data-in="0" data-flutua>20 mil</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Metade foi em 3x. Cai assim:</div>
<div class="at" style="gap:12px;margin-top:30px">{b2("Janeiro: 15.000 + 5.000","R$ 20.000",100,.3,"k")}{b2("Fevereiro: 1 parcela","R$ 5.000",25,.8)}{b2("Março: 1 parcela","R$ 5.000",25,1.3)}</div>
<div class="fala" style="font-size:50px;margin-top:22px;max-width:780px;color:var(--night)" data-in="2.1" data-from="left" data-pulsa="2.8" data-som="impacto">Janeiro recebe 20, não 30.</div>
<p class="ap" style="font-size:30px;margin-top:16px;color:rgba(255,255,255,.95)" data-in="0.2">Exemplo antes das taxas: 1 parcela a cada 30 dias.</p></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Somo o crédito parcelado de dezembro</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Separo o que cai em cada mês</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Pago janeiro com o que cai em janeiro</span></div></div></div></section>
{cta(True,'PARCELA','que eu te mando a planilha do que entra em janeiro.',2.0,170)}'''))
