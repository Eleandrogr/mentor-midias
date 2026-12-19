import json,re
from pathlib import Path
D=Path('pautas/2026-12-20/v1'); V='pautas/2026-12-19/v1'
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
# ---------- p1 story
css=est('/p1/story.html')+'''
 .m{grid-template-columns:1fr 150px 250px}
 .ex{position:relative;padding-left:64px}.ex:before{content:"";position:absolute;left:38px;top:0;bottom:0;width:4px;background:#B9D9F5}
 .cad{position:absolute;right:-170px;top:520px;width:440px;height:560px;border:36px solid rgba(30,39,46,.12);border-radius:44px;transform:rotate(12deg)}
 .fal{color:var(--blue) !important;font-weight:600 !important}
'''
ms=[('João',120,'sem telefone'),('Dona Ana',80,'sem data'),('Moço da moto',150,'quem?')]
assert sum(m[1] for m in ms)==350
li=''.join(f'<div class="m"><span>{a}</span><b>{v}</b><span>{q}</span></div>' for a,v,q in ms)
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="cad livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:108px">Vendi fiado. Anotei direito?</div></div>
<div><div class="ex"><div class="tt"><span>Meu caderno, em R$</span><small>exemplo</small></div>{li}
<div class="tt2"><span>Cobro quem, e quando?</span><b>R$ 350</b></div></div>
<div class="ps" style="margin-top:24px">{P(["Nome completo e telefone","Valor e dia combinado para pagar","Cliente confirma por mensagem"])}</div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">FIADO</div><div class="s">e eu te mando a planilha das vendas fiadas.</div><div class="c">Hoje, 12h15, no feed: tirar o lucro do ano paga imposto?</div></div>
</div></section>'''))
# ---------- p2
base=est('/p2/s2.html')+'''
.lv{margin-top:38px;display:flex;flex-direction:column;gap:20px}
.lv .b{border-radius:24px;padding:26px 32px;background:rgba(245,246,250,.08);border:2px solid rgba(245,246,250,.22);display:flex;justify-content:space-between;align-items:center;gap:20px;font-size:46px;font-weight:600}
.lv .b b{font:600 42px "Geist Mono",monospace;color:var(--cyan);white-space:nowrap}
.dia{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:38px}
.dia .b{background:#F5F6FA;color:var(--night);border-radius:26px;padding:26px 30px;font-size:40px;font-weight:600;line-height:1.2}
.dia .b b{display:block;font:800 110px "Saira";line-height:1;margin-top:10px;white-space:nowrap}
@media (min-height:1500px){.dia{gap:18px}.dia .b{padding:24px 22px}.dia .b b{font-size:92px}}
.tl{display:flex;justify-content:space-between;align-items:baseline;margin-top:26px;font-size:48px;font-weight:600}.tl b{font:800 130px "Saira";line-height:.9;color:var(--night);white-space:nowrap}
'''
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
F2='Exemplo. Fonte: Lei 15.270/2025 (art. 6º-A da Lei 9.250/1995).'
F3='Exemplo. Fonte: Lei 15.270/2025 (art. 6º-A, § 2º, da Lei 9.250/1995).'
assert 60000*.1==6000
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    L=[("Tiro R$ 50 mil","retém R$ 0"),("Tiro R$ 60 mil","retém R$ 6 mil")]
    li=''.join(f'<div class="b" data-in="{o+.2+1.0*i:.1f}" data-from="left"><span>{a}</span><b>{b}</b></div>' for i,(a,b) in enumerate(L))
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-30px" data-flutua>10%</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:104px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Passou de R$ 50 mil no mês? Retém 10%.</div>
<div class="lv">{li}</div>
<div class="rg" data-in="{o+2.8:.1f}" data-from="left" data-pulsa="{o+3.6:.1f}" data-som="impacto">Os 10% pegam o valor todo, não só o que passou.</div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{F2}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:104px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Dividi em dois Pix. Muda?</div>
<div class="dia"><div class="b" data-in="{o+.2:.1f}" data-from="left">Dia 5, em R$<b>30 mil</b></div><div class="b" data-in="{o+1.0:.1f}" data-from="right">Dia 20, em R$<b>30 mil</b></div></div>
<div class="tl" data-in="{o+1.8:.1f}" data-from="left"><span>Retenção</span><b data-pulsa="{o+2.3:.1f}" data-som="impacto">R$ 6 mil</b></div>
<div class="cmp" data-in="{o+2.9:.1f}" data-from="left" data-pulsa="{o+3.6:.1f}">Não. A lei soma tudo o que o sócio recebeu da empresa no mês.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{F3}</p></div></section>'''
passos=[("Peço o balancete ao contador","Para saber quanto é lucro de verdade."),("Somo o que cada sócio já tirou","O limite é por sócio, por mês e por empresa."),("Passou de R$ 50 mil? Separo os 10%","Quem retém e recolhe é a empresa."),("Separo o lucro até 2025","Aprovado até 31/12/2025, pode ficar fora."),("Sou do Simples? Pergunto antes","A Receita diz que vale. Há disputa na Justiça.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:92px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Antes do Pix do lucro</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: Lei 15.270/2025; Receita Federal, Perguntas e Respostas (2025).</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando a planilha do lucro por sócio.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'SÓCIO',T,0,250)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:40px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:60px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:104px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Vou tirar o lucro do ano. Pago imposto?</div><div style="margin-top:44px;display:flex;flex-direction:column;gap:18px" data-in="-0.5">
{bar("Tiro da empresa","R$ 60 mil",100,"#C5CBD3",-0.3,"")}{bar("Cai na minha conta","R$ 54 mil",90,"var(--blue)",0.5,"color:var(--blue);font-weight:600")}<div style="font-size:34px;color:var(--muted-light);line-height:1.3">Exemplo: tudo no mesmo mês.<br>Fonte: Lei 15.270/2025.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.2,'data-trans="empurra"')+s3(False,5.5,'data-trans="mascara"')+s4(True,4.3,'data-trans="sobe"')+cta(True,'SÓCIO',T,2.6,240)))
json.dump({"fundo":"cloud","titulo":"Vou tirar o lucro do ano. Pago imposto?","apoio":"Exemplo: tudo no mesmo mês. Fonte: Lei 15.270/2025.","previa":{"tipo":"barras","series":[{"rotulo":"Tiro R$","valor":60},{"rotulo":"Recebo R$","valor":54,"destaque":True}],"sufixo":" mil"},"chamada":"Arraste para ver o limite do mês"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel
rc=est('/p3/reel.html')+'''
.pr5{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:44px;padding-bottom:22px;border-bottom:14px solid #46535E}
.pr5 .x{position:relative;height:280px}.pr5 .x>div{position:absolute;inset:0;border-radius:18px}
.pr5 .g{background:var(--cyan)}.pr5 .g:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:22px;margin-left:-11px;background:rgba(30,39,46,.28)}.pr5 .g:after{content:"";position:absolute;left:0;right:0;top:78px;height:22px;background:rgba(30,39,46,.28)}
.num{position:relative;width:170px;height:190px}.num b{position:absolute;left:0;top:0;width:170px !important;height:190px;background:var(--night);font-size:210px !important;line-height:190px !important}
.pr5 .z{background:#2C3740;border:4px dashed #A3AFB8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font:800 46px "Saira";color:#F5F6FA}.pr5 .z small{font:600 25px "Geist";color:#A3AFB8}
'''
tem,res=5,3
assert tem-res==2 and 3-(tem-3)==1
cx=''.join(f'<div class="x"><div class="g" data-in="{-1+.04*i:.2f}"></div>'+(f'<div class="z" data-in="{.5+.65*i:.2f}" data-from="down" data-som="tick">{n}<small>reservada</small></div>' if n else '')+'</div>' for i,n in enumerate(['Ana','João','Bia','','']))
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.5" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1330px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:132px;margin-top:80px" data-palavras data-in="-0.9" data-ritmo="0.07">Tenho 5. Vendo quantas?</div>
<p class="ap" style="font-size:40px;margin-top:22px;color:#F5F6FA" data-in="-0.7">Exemplo: 5 caixas de som na prateleira.</p>
<div class="pr5">{cx}</div>
<div class="tot" style="margin-top:40px;align-items:center"><div class="num"><b>5</b><b data-in="0.5">4</b><b data-in="1.15">3</b><b data-in="1.8" data-pulsa="2.4" data-som="impacto">2</b></div><span style="font-size:48px" data-in="-0.4">livres<br>para vender</span></div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1500px" data-in="0" data-flutua>5 − 3</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:104px;margin-top:80px" data-palavras data-in="0" data-ritmo="0.06">A prateleira mostra 5. Livres, só 2.</div>
<div class="at" style="gap:26px"><div data-in="0.3" data-from="left"><div class="h"><span>Na prateleira</span><b>5</b></div><div class="t"><i style="width:100%" data-growx="0.4" data-dur="0.8"></i></div></div>
<div data-in="0.9" data-from="left"><div class="h"><span>Reservadas</span><b>3</b></div><div class="t"><i style="width:60%" data-growx="1.0" data-dur="0.8"></i></div></div>
<div class="k" data-in="1.5" data-from="left"><div class="h"><span>Livres para vender</span><b>2</b></div><div class="t"><i style="width:40%" data-growx="1.6" data-dur="0.8"></i></div></div></div>
<div class="fala" style="font-size:50px;margin-top:36px;max-width:760px;color:var(--night)" data-in="2.3" data-from="left" data-pulsa="2.9" data-som="impacto">Se vendo 3, uma reserva fica sem produto.</div></div></section>
<section class="cena cloud" data-dur="3.1" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, até o dia 24</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Etiqueto com nome e dia da retirada</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Tiro a reserva da prateleira</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.1">3</span><span>Desconto do que posso vender</span></div></div></div></section>
{cta(True,'RESERVA','que eu te mando a planilha das reservas.',2.0,185)}'''))
