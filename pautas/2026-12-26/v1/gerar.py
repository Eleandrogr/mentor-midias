import json,re
from pathlib import Path
D=Path('pautas/2026-12-26/v1'); V='pautas/2026-12-25/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story (blue, Financeiro): contas de janeiro
css=est('/p1/story.html')+'''
 .cal{display:none}
 .m{grid-template-columns:120px 1fr 230px}
 .m span:first-child{font-family:"Geist Mono";color:#5B6670}
 .m span{white-space:nowrap}
 .env{position:absolute;right:-200px;top:560px;width:440px;height:300px;border:34px solid rgba(30,39,46,.12);border-radius:30px}
 .env:after{content:"";position:absolute;left:30px;right:30px;top:20px;height:150px;border-bottom:30px solid rgba(30,39,46,.12);border-right:30px solid rgba(30,39,46,.12);transform:rotate(45deg) scale(.6);transform-origin:center}
'''
contas=[('05/01','Aluguel',3000),('10/01','Fornecedor do Natal',8000),('15/01','Cartão da empresa',2500)]
tot=sum(v for *_,v in contas); assert tot==13500
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
li=''.join(f'<div class="m"><span>{d}</span><span style="text-align:left;color:inherit">{n}</span><b>{br(v)}</b></div>' for d,n,v in contas)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="env livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:100px">Dezembro pago. E as contas de janeiro?</div></div>
<div><div class="ex"><div class="tt"><span>Vence em janeiro</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Preciso ter em caixa</span><b>{br(tot)}</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Listo hoje toda conta de janeiro","Marco o dia de cada uma","Comparo com o que entra no caixa"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">CONTAS</div><div class="s">e eu te mando a planilha das contas de janeiro.</div><div class="c">Hoje, 12h15, no feed: o presente não serviu.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Contratos): troca de presente sem defeito na loja física
base=est('/p2/s2.html')+'''
.rg2{display:flex;flex-direction:column;gap:22px;margin-top:40px}
.rg2 .c{border-radius:24px;padding:26px 30px;background:rgba(245,246,250,.08);border:2px solid rgba(245,246,250,.22)}
.rg2 .c small{display:block;font-size:34px;color:#A3AFB8;font-weight:600}
.rg2 .c b{display:block;font:800 66px "Saira";line-height:1;margin-top:8px;text-transform:uppercase}
.rg2 .c.k{border:4px solid var(--cyan)}.rg2 .c.k b{color:var(--cyan)}
.pl{margin-top:40px;background:#F5F6FA;color:var(--night);border-radius:26px;padding:30px 34px;box-shadow:0 14px 0 rgba(0,0,0,.15)}
.pl small{display:block;font:600 28px "Geist Mono";color:#5B6670;text-transform:uppercase}
.pl b{display:block;font:800 70px "Saira";line-height:1;margin-top:10px;text-transform:uppercase}
.pl span{display:block;font-size:36px;margin-top:10px;color:#5B6670}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1000px;font-size:380px" data-flutua>7 dias</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Na loja, sem defeito, a lei não me obriga.</div>
<div class="rg2"><div class="c" data-in="{o+.2:.1f}" data-from="left"><small>Comprou pela internet ou telefone</small><b>7 dias para desistir</b></div>
<div class="c k" data-in="{o+1.0:.1f}" data-from="left" data-pulsa="{o+1.7:.1f}" data-som="impacto"><small>Comprou na loja, sem defeito</small><b>Troca só se eu prometi</b></div></div>
<div class="rg" style="font-size:38px;margin-top:30px" data-in="{o+2.4:.1f}" data-from="left">Com defeito, a regra é outra.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Fonte: Código de Defesa do Consumidor, art. 49.</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Mas o que eu prometo, vale.</div>
<div class="pl" data-in="{o+.3:.1f}" data-from="down" data-som="pop"><small>Placa no caixa · exemplo</small><b>Troca em 30 dias</b><span>com etiqueta e cupom</span></div>
<div class="cmp" style="margin-top:40px" data-in="{o+1.6:.1f}" data-from="left" data-pulsa="{o+2.4:.1f}" data-som="impacto">Escrevi, virou obrigação.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Fonte: Código de Defesa do Consumidor, art. 30.</p></div></section>'''
passos=[("Prazo","Exemplo: até 30 dias da compra."),("Condição","Com etiqueta e o cupom."),("Como troco","Tamanho, cor ou vale-troca."),("O que não troco","Exemplo: peça ajustada."),("Onde escrevo","Placa no caixa e no cupom.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha política de troca</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Combine antes, escreva e mostre no caixa.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando o modelo da política de troca.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.0,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'TROCA',T,0,190)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">O presente não serviu. Sou obrigado a trocar?</div></div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Comprou pela internet","7 dias",100,"var(--blue)",-0.3,"color:var(--blue);font-weight:600")}{bar("Na loja, sem defeito","se eu prometi",4,"#C5CBD3",0.5,"")}<div style="font-size:40px;line-height:1.3;margin-top:10px">Prazo que a lei dá para desistir da compra.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">Fonte: Código de Defesa do Consumidor, art. 49.</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,4.6,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'TROCA',T,2.6,170)))
json.dump({"fundo":"cloud","titulo":"O presente não serviu. Sou obrigado a trocar?","apoio":"Produto sem defeito. Fonte: CDC, art. 49.","previa":{"tipo":"barras","series":[{"rotulo":"Internet","valor":7,"destaque":True},{"rotulo":"Loja física","valor":0}],"sufixo":" dias"},"chamada":"Arraste para ver a regra"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Pessoas): férias coletivas em janeiro, aviso com 15 dias
import datetime as dt
rc=est('/p3/reel.html')+'''
.jan{margin-top:36px;background:rgba(245,246,250,.06);border:2px solid rgba(245,246,250,.2);border-radius:28px;padding:26px 28px}
.jan .tt{display:flex;justify-content:space-between;font:600 34px "Geist";color:#A3AFB8;margin-bottom:16px}
.jan .g{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.jan .g i{height:68px;border-radius:12px;background:#3A454F;font:600 28px "Geist Mono";font-style:normal;color:#A3AFB8;display:flex;align-items:center;justify-content:center}
.jan .g i.f{background:var(--cyan);color:var(--night)}
.av{margin-top:44px;display:flex;flex-direction:column;gap:28px}
.av .l{display:grid;grid-template-columns:1fr 70px 1fr;align-items:center;background:#F5F6FA;color:var(--night);border-radius:22px;padding:26px 30px}
.av .l small{display:block;font:600 32px "Geist";color:#5B6670}
.av .l b{display:block;font:800 80px "Saira";line-height:1;white-space:nowrap}
.av .l em{font:800 50px "Saira";font-style:normal;text-align:center;color:#5B6670}
.av .l.x{opacity:.55}.av .l.x b{text-decoration:line-through}
.av .l.k{outline:6px solid var(--night)}.av .l.k .r b{color:var(--blue)}
'''
ini=[dt.date(2027,1,4),dt.date(2027,1,11),dt.date(2027,1,18)]
lim=[d-dt.timedelta(days=15) for d in ini]
assert [x.strftime('%d/%m') for x in lim]==['20/12','27/12','03/01']
fim=ini[1]+dt.timedelta(days=9); assert fim==dt.date(2027,1,20)
# janeiro de 2027 começa numa sexta: grade de seg a dom
dias=['']*4+[str(d) for d in range(1,29)]
G=''.join(f'<i class="{"f" if d and 11<=int(d)<=20 else ""}" {f"""data-in="{-0.9+0.04*k:.2f}" data-from="zoom" """ if d and 11<=int(d)<=20 else ""}>{d}</i>' if d else '<i style="background:transparent"></i>' for k,d in enumerate(dias))
assert sum(1 for d in dias if d and 11<=int(d)<=20)==10
f=lambda d: d.strftime('%d/%m')
av=lambda i,cls,nota,t: f'<div class="l {cls}" data-in="{t}" data-from="left"><div><small>Férias a partir de</small><b>{f(ini[i])}</b></div><em>→</em><div class="r"><small>Aviso até {nota}</small><b>{f(lim[i])}</b></div></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:100px;margin-top:40px" data-palavras data-in="-0.9" data-ritmo="0.07">Quero fechar 10 dias em janeiro. Dá tempo?</div>
<div class="jan" data-in="-0.9"><div class="tt"><span>Janeiro de 2027</span><span>exemplo: 11 a 20</span></div><div class="g">{G}</div></div>
<div class="sm" data-in="1.4" data-from="left" data-pulsa="2.0" data-som="impacto">Férias coletivas: <b>aviso com 15 dias.</b></div></div></section>
<section class="cena blue" data-dur="4.2" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-60px;top:1480px" data-in="0" data-flutua>15 dias</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">Conto 15 dias para trás.</div>
<div class="av">{av(0,"x","(passou)",.3)}{av(1,"k","amanhã",.9)}{av(2,"","",1.5)}</div>
<div class="fala" style="font-size:50px;margin-top:26px;color:var(--night)" data-in="2.3" data-from="left" data-pulsa="3.0" data-som="impacto">Cada período: no mínimo 10 dias.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Fonte: CLT, art. 139. Datas de exemplo.</p></div></section>
<section class="cena cloud" data-dur="3.6" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Escolho as datas: 10 dias ou mais</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Aviso a equipe e o sindicato</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>ME ou EPP: não comunico o Ministério</span></div></div>
<p class="ap" style="font-size:30px;margin-top:40px;color:#5B6670" data-in="1.3">Fonte: Lei Complementar 123/2006, art. 51, V.</p></div></section>
{cta(True,'FÉRIAS','que eu te mando o modelo do aviso de férias coletivas.',2.2,180)}'''))
