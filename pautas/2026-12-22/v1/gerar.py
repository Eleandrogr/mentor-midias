import json,re
from pathlib import Path
D=Path('pautas/2026-12-22/v1'); V='pautas/2026-12-21/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Vendas): encomendas não retiradas
css=est('/p1/story.html')+'''
 .ex{padding-left:30px}.ex:before{display:none}
 .moe{display:none}
 .m{grid-template-columns:1fr 200px 220px}
 .m.f{color:var(--blue)}.m.f span:last-child{color:var(--blue);font-weight:600}
 .cx2{position:absolute;right:-200px;top:520px;width:460px;height:400px;border:36px solid rgba(30,39,46,.12);border-radius:40px}
 .cx2:after{content:"";position:absolute;left:150px;right:150px;top:-36px;bottom:-36px;background:rgba(30,39,46,.12)}
'''
ped=[('Cesta de Natal','sinal pago','sem data'),('Kit presente','pago','dia 24, 10h'),('Peça ajustada','sinal pago','sem data')]
assert sum(1 for *_,d in ped if d=='sem data')==2
li=''.join(f'<div class="m {"f" if d=="sem data" else ""}"><span>{a}</span><span style="text-align:left;color:inherit">{p}</span><span>{d}</span></div>' for a,p,d in ped)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cx2 livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:104px">Encomenda de Natal ainda na loja?</div></div>
<div><div class="ex"><div class="tt"><span>Encomendas sem retirar</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Sem data para buscar</span><b>2 de 3</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Separo quem ainda não retirou","Mando mensagem hoje com dia e hora","Anoto quem confirmou e o que falta pagar"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">RETIRADA</div><div class="s">e eu te mando a planilha das encomendas.</div><div class="c">Hoje, 12h15, no feed: quitar o carnê antes.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Contratos): quitação antecipada do carnê
base=est('/p2/s2.html')+'''
.pc{margin-top:40px;display:flex;flex-direction:column;gap:16px}
.pc .l{display:grid;grid-template-columns:150px 1fr 230px;gap:20px;align-items:center;font-size:38px;font-weight:600}
.pc .l span{color:#A3AFB8}.pc .tr{height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(245,246,250,.10)}
.pc .tr i{position:absolute;inset:0 auto 0 0;border-radius:14px;background:#5D6A75}.pc .tr u{position:absolute;inset:0 auto 0 0;border-radius:14px;background:var(--cyan)}
.pc .l b{font:600 42px "Geist Mono",monospace;text-align:right;white-space:nowrap}
.et2{margin-top:30px;display:flex;flex-direction:column;gap:14px}.et2 .l{display:flex;justify-content:space-between;align-items:baseline;font-size:46px;font-weight:600}.et2 .l b{font:600 50px "Geist Mono",monospace;white-space:nowrap}.et2 .l.k b{font:800 110px "Saira";line-height:.9;color:var(--cyan)}
.dia .b small{display:block;font-size:34px;font-weight:400;color:#5B6670;margin-top:8px;line-height:1.25}
@media (min-height:1500px){.et2 .l.k b{font-size:100px}.dia .b b{font-size:88px}.dia .b small{font-size:32px}}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
hoje=[round(200/1.03**k,2) for k in range(1,5)]
assert hoje==[194.17,188.52,183.03,177.70] and round(sum(hoje),2)==743.42 and round(800-sum(hoje),2)==56.58
br=lambda v: f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
F2='Exemplo: 4 parcelas de R$ 200, juros de 3% ao mês. Fonte: CDC, art. 52, § 2º.'
F3='Fonte: Código de Defesa do Consumidor, art. 52, §§ 1º e 2º.'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    li=''.join(f'<div class="l" data-in="{o+.1+.35*i:.2f}" data-from="left"><span>{i+1}º mês</span><div class="tr"><i style="width:100%"></i><u style="width:{v/2:.2f}%" data-growx="{o+.3+.35*i:.2f}" data-dur="0.6"></u></div><b>{br(v)}</b></div>' for i,v in enumerate(hoje))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-80px;top:1010px;font-size:420px" data-flutua>%</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Dou. Os juros que não correram saem.</div>
<div class="pc">{li}</div>
<div class="et2"><div class="l" data-in="{o+1.7:.1f}" data-from="left"><span>Somando as 4</span><b>R$ 800,00</b></div><div class="l k" data-in="{o+2.3:.1f}" data-from="left"><span>Quitando hoje</span><b data-pulsa="{o+2.9:.1f}" data-som="impacto">R$ 743</b></div></div>
<div class="rg" style="font-size:38px" data-in="{o+3.2:.1f}" data-from="left" data-pulsa="{o+4.0:.1f}">Cada parcela volta 3% por mês que falta. Desconto: R$ 56,58.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:108px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Vale também para uma parte.</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Quitar só uma parte<b>Pode</b><small>com redução dos juros daquela parte</small></div><div class="b" data-in="{o+1.1:.1f}" data-from="right">Multa por atraso<b data-pulsa="{o+1.8:.1f}">até 2%</b><small>do valor da parcela</small></div></div>
<div class="cmp" style="margin-top:40px" data-in="{o+2.5:.1f}" data-from="left" data-pulsa="{o+3.3:.1f}" data-som="impacto">Regra do Código de Defesa do Consumidor.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Acho a taxa de juros do carnê","Está no contrato ou no pedido."),("Trago cada parcela para hoje","Parcela ÷ (1 + taxa), uma vez por mês que falta."),("Somo e mostro a conta ao cliente","Por escrito, com o desconto."),("Dou recibo de quitação","E baixo o carnê no mesmo dia."),("Confirmo o cálculo com o contador","Antes de usar no balcão.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Quando pedirem para quitar</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: CDC, art. 52, § 2º. Exemplo: juros de 3% ao mês.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha da quitação antecipada.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'QUITAR',T,0,200)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:100px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">O cliente quer quitar o carnê antes. Dou desconto?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Somando as 4 parcelas","R$ 800,00",100,"#C5CBD3",-0.3,"")}{bar("Quitando hoje","R$ 743,42",92.93,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Exemplo: juros de 3% ao mês.<br>Fonte: CDC, art. 52, § 2º.</div></div></div></section>'''
assert abs(743.42/800*100-92.93)<0.01
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.9,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'QUITAR',T,2.6,190)))
json.dump({"fundo":"cloud","titulo":"O cliente quer quitar o carnê antes. Dou desconto?","apoio":"Exemplo: faltam 4 parcelas de R$ 200, juros de 3% ao mês. Fonte: CDC, art. 52, § 2º.","previa":{"tipo":"barras","series":[{"rotulo":"Somando R$","valor":800},{"rotulo":"Hoje R$","valor":743,"destaque":True}],"sufixo":""},"chamada":"Arraste para ver a conta"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Estoque): perda de R$ 40
rc=est('/p3/reel.html')+'''
.pra{margin-top:50px;position:relative;width:860px}
.pra .lin{display:grid;grid-template-columns:repeat(5,1fr);gap:22px;align-items:end;height:220px;border-bottom:14px solid #5D6A75;padding:0 20px}
.pra .lin i{display:block;height:190px;border-radius:18px 18px 6px 6px;background:#46535E}
.pra .lin i.k{background:var(--cyan);height:100%}.pra .lin .sl{height:190px;border-radius:18px 18px 6px 6px;border:5px dashed var(--cyan);box-sizing:border-box}
.tg{position:absolute;left:470px;top:-120px;background:#F5F6FA;color:var(--night);border-radius:20px 70px 70px 20px;padding:16px 70px 16px 30px;font:800 70px "Saira";line-height:1;white-space:nowrap}
.tg small{display:block;font:600 28px "Geist";color:#5B6670}
.sm{margin-top:40px;font-size:52px;font-weight:600}.sm b{color:var(--cyan)}
'''
custo,margem=40,0.10
venda=custo/margem
assert round(venda)==400 and round(venda*4)==1600
def b2(r,val,w,i,k=''): return f'<div class="{k}" data-in="{i}" data-from="left"><div class="h"><span>{r}</span><b>{val}</b></div><div class="t"><i style="width:{w:.2f}%" data-growx="{i+.1:.1f}" data-dur="0.8"></i></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:112px;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Sumiu uma peça. Quanto preciso vender?</div>
<div class="pra" style="margin-top:190px"><div class="tg" data-in="-0.6" data-from="down">R$ 40<small>custo da peça</small></div><div class="lin" data-in="-0.8"><i></i><i></i><div class="sl"><i class="k" data-in="-0.8" data-desce="0.7"></i></div><i></i><i></i></div></div>
<div class="sm" data-in="1.4" data-from="left" data-pulsa="2.0" data-som="impacto">Ninguém viu. <b>O prejuízo é meu.</b></div><p class="ap" style="font-size:34px;margin-top:20px;color:#A3AFB8" data-in="-0.5">Valores de exemplo.</p></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1500px" data-in="0" data-flutua>× 10</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:104px;margin-top:80px" data-palavras data-in="0" data-ritmo="0.06">Lucro de 10%. Vendo R$ 400 para repor.</div>
<div class="at" style="gap:26px">{b2("Peça que sumiu","R$ 40",40/1600*100,.3)}{b2("Venda para repor","R$ 400",400/1600*100,.9)}{b2("1 por semana, no mês","R$ 1.600",100,1.5,"k")}</div>
<div class="fala" style="font-size:50px;margin-top:36px;max-width:760px;color:var(--night)" data-in="2.3" data-from="left" data-pulsa="2.9" data-som="impacto">Vendo e não ganho nada.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Anoto tudo que quebra ou some</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Dou baixa no estoque com o motivo</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Conto os 10 itens mais caros toda semana</span></div></div></div></section>
{cta(True,'PERDA','que eu te mando a planilha de perdas.',2.0,190)}'''))
