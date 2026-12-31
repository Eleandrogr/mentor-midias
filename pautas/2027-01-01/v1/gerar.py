import json,re,datetime as dt
from pathlib import Path
D=Path('pautas/2027-01-01/v1'); V='pautas/2026-12-31/v1'
for s in ('p1','p2','p3'): (D/s).mkdir(parents=True,exist_ok=True)
est=lambda f: re.search(r'<style>(.*?)</style>',open(V+f).read(),re.S).group(1)
pg=lambda css,b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>{b}</body></html>'
br=lambda v: 'R$ '+f'{v:,.0f}'.replace(',','.')
# ---------- p1 story (blue, Financeiro): o painel de segunda-feira de 2027
css=est('/p1/story.html')+'''
 .bal{display:none}
 .seg{position:absolute;right:-150px;top:640px;width:400px;height:400px;border:30px solid rgba(30,39,46,.12);border-radius:50%}
 .seg:after{content:"";position:absolute;left:170px;top:60px;width:26px;height:150px;background:rgba(30,39,46,.12);border-radius:13px}
 .ex .ps .p{font-size:40px}
 .ex .nota{font:600 26px "Geist Mono",monospace;color:#5B6670;margin-top:16px;text-transform:uppercase}
'''
P=lambda L: ''.join(f'<div class="p"><span class="n">{i}</span><span>{t}</span></div>' for i,t in enumerate(L,1))
(D/'p1/story.html').write_text(pg(css,f'''
<section class="cena blue"><div class="seg livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q" style="font-size:96px">2027 começou. Que número eu olho toda segunda?</div></div>
<div><div class="ex"><div class="tt"><span>Meu painel de segunda</span><small>5 minutos</small></div>
<div class="ps" style="margin-top:22px">{P(["Quanto tenho no caixa hoje","Quanto vendi na semana","O que vence nos próximos 7 dias"])}</div>
<div class="nota">Mesmo dia, mesma hora, toda semana.</div></div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">SEGUNDA</div><div class="s">e eu te mando o painel de 5 números da semana.</div><div class="c">Hoje, 12h15, no feed: os feriados de 2027.</div></div>
</div></section>'''))
# ---------- p2 carrossel (cloud, Pessoas): os feriados de 2027 na escala
FER=[(1,1,'Confraternização Universal'),(3,26,'Paixão de Cristo'),(4,21,'Tiradentes'),(5,1,'Dia do Trabalho'),(9,7,'Independência'),(10,12,'N. Sra. Aparecida'),(11,2,'Finados'),(11,15,'Proclamação da República'),(11,20,'Consciência Negra'),(12,25,'Natal')]
wd=[dt.date(2027,m,d).weekday() for m,d,_ in FER]
UTIL=sum(w<5 for w in wd); SAB=sum(w==5 for w in wd); TER=sum(w==1 for w in wd); EMENDA=sum(w in(0,4) for w in wd)
assert (len(FER),UTIL,SAB,TER,EMENDA)==(10,7,3,3,3)
FONTE='Fonte: Ministério da Gestão, Portaria MGI nº 10.334/2026 (DOU, 29/12/2026).'
base=est('/p2/s2.html')
doc=lambda b: pg(base,b)
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
def s2(first,dur,tr):
    o=-0.6 if first else 0.2
    return f'''<section class="cena night" data-dur="{dur}" {tr} data-camera="desliza"><div class="big livre" style="right:-60px;top:1010px;font-size:400px" data-flutua>2027</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">10 feriados nacionais. 7 em dia útil.</div>
<div class="iv"><div class="bx d" data-in="{o+.2:.1f}" data-from="left" data-pulsa="{o+2.4:.1f}" data-som="impacto"><div class="l"><span>Segunda a sexta<small>loja fecha ou paga o dia</small></span><b>{UTIL}</b></div><div class="tr"><i style="width:{UTIL*10}%;background:var(--cyan)" data-growx="{o+.3:.1f}" data-dur="0.9"></i></div></div>
<div class="bx" data-in="{o+1.0:.1f}" data-from="left" data-pulsa="{o+3.4:.1f}"><div class="l"><span>Sábado<small>1/5, 20/11 e 25/12</small></span><b>{SAB}</b></div><div class="tr"><i style="width:{SAB*10}%;background:#5D6A75" data-growx="{o+1.1:.1f}" data-dur="0.9"></i></div></div></div></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">{FONTE}</p></div></section>'''
def s3(first,dur,tr):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {tr} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:100px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Três caem na terça. Abro na segunda?</div>
<div class="ct"><div class="f" data-in="{o+.2:.1f}" data-from="left">7/9, 12/10 e 2/11<small>Independência, Aparecida e Finados</small></div>
<div class="f r" data-in="{o+1.0:.1f}" data-from="left">Carnaval, 8 e 9/2<small>ponto facultativo, não feriado nacional</small></div></div>
<div class="res2" data-in="{o+1.8:.1f}" data-from="zoom" data-pulsa="{o+2.5:.1f}" data-som="impacto"><b style="font-size:150px">{EMENDA}</b><span>feriados na sexta<br>ou na segunda</span></div>
<div class="cmp" style="margin-top:30px" data-in="{o+2.6:.1f}" data-from="left">Decido a ponte agora, não na véspera.</div></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">{FONTE}</p></div></section>'''
passos=[("Anoto os 10 nacionais na escala","Com o dia da semana de cada um."),("Somo os do meu estado e cidade","Data magna, padroeiro, aniversário."),("Decido as 3 pontes de terça","E aviso a equipe em janeiro."),("Defino quem trabalha em cada um","E quando sai a folga."),("Confiro a convenção coletiva","Com o contador, antes de abrir.")]
def s4(anim,dur=0,tr=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {tr} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, esta semana</div><div class="t2" style="font-size:96px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha escala de 2027</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Feriados estaduais e municipais não entram na conta. {FONTE}</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.05"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.2" data-from="zoom" data-pulsa="0.9" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.35" data-ritmo="0.05"')}>{txt}</div></div></section>'''
T='que eu te mando o calendário de 2027 para a escala.'
(D/'p2/s2.html').write_text(doc(s2(True,5.4,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.4,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'FERIADOS',T,0,170)))
bar=lambda r,v,w,c,i,cor: f'''<div style="display:flex;justify-content:space-between;font-size:46px;{cor}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:96px;border-radius:16px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="1.0"></i></div>'''
c1=f'''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera" style="justify-content:space-between"><div><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:96px;margin-top:60px" data-palavras data-in="-0.9" data-ritmo="0.08">Vou montar a escala de 2027. Que feriado cai em dia útil?</div></div><div style="margin-top:60px;display:flex;flex-direction:column;gap:24px" data-in="-0.5">
{bar("Segunda a sexta",f"{UTIL} feriados",UTIL*10,"var(--blue)",-0.3,"color:var(--blue);font-weight:600")}{bar("Sábado",f"{SAB} feriados",SAB*10,"#C5CBD3",0.5,"")}<div style="font-size:46px;line-height:1.3;margin-top:20px;font-weight:600">Feriados nacionais do calendário oficial.</div></div><p class="fn" style="margin:0;opacity:1;color:var(--muted-light)" data-in="-0.3">{FONTE}</p></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.4,'data-trans="empurra"')+s3(False,5.2,'data-trans="mascara"')+s4(True,4.5,'data-trans="sobe"')+cta(True,'FERIADOS',T,2.6,160)))
json.dump({"fundo":"cloud","titulo":"Vou montar a escala de 2027. Que feriado cai em dia útil?","apoio":"Feriados nacionais do calendário oficial de 2027. Fonte: Portaria MGI nº 10.334/2026.","previa":{"tipo":"barras","series":[{"rotulo":"Sábado","valor":SAB},{"rotulo":"Dia útil","valor":UTIL,"destaque":True}]},"chamada":"Arraste para fechar a escala"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3 reel (night, Vendas): quanto vendo em cada hora do dia
V8,V11,V16,EQ=180,820,1050,3; PP8,PP16=V8//EQ,V16//EQ; assert (PP8,PP16)==(60,350)
rc=est('/p3/reel.html')
barn=lambda r,v,w,c,i,k='': f'''<div style="display:flex;justify-content:space-between;font-size:46px;margin-top:26px;{k}" data-in="{i}"><span>{r}</span><b style="font-family:'Geist Mono'">{v}</b></div><div style="height:80px;border-radius:16px;position:relative;overflow:hidden;background:rgba(245,246,250,.10);margin-top:10px"><i style="position:absolute;inset:0 auto 0 0;width:{w}%;border-radius:14px;background:{c}" data-growx="{i}" data-dur="0.9"></i></div>'''
cad=lambda n,c,v,i,k='',fr='left': f'<div class="cad {k}" data-in="{i}" data-from="{fr}"><span>{n}<small>{c}</small></span><b>{v}</b></div>'
(D/'p3/reel.html').write_text(pg(rc,f'''
<section class="cena night" data-dur="3.2" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:860px;top:1380px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:90px;margin-top:66px" data-palavras data-in="-0.9" data-ritmo="0.06">Abro às 8h. Quem compra antes das 9h?</div>
<div style="margin-top:30px">{barn("8h às 9h",br(V8),round(V8/V16*100),"var(--cyan)","-0.7","color:var(--cyan);font-weight:600")}{barn("11h às 12h",br(V11),round(V11/V16*100),"#5D6A75","0.3")}{barn("16h às 17h",br(V16),100,"#5D6A75","1.0")}</div>
<div class="fala" style="font-size:60px;margin-top:50px;width:fit-content;transform-origin:left center" data-in="1.7" data-from="left" data-pulsa="2.4" data-som="impacto">A 1ª hora quase não vende.</div>
<div class="tag" data-in="-0.9">exemplo</div></div></section>
<section class="cena blue" data-dur="3.8" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-40px;top:1440px" data-in="0" data-flutua>8h</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:92px;margin-top:50px" data-palavras data-in="0" data-ritmo="0.06">A hora fraca usa a mesma equipe.</div>
{cad("8h às 9h, 3 pessoas","vendido por pessoa",br(PP8),"0.6")}
{cad("16h às 17h, 3 pessoas","vendido por pessoa",br(PP16),"1.2","k")}
<div class="fala" style="font-size:50px;margin-top:40px;color:var(--night);transform-origin:left center" data-in="1.9" data-from="left" data-pulsa="2.5" data-som="impacto">Ponho gente onde a venda está.</div>
<p class="ap" style="font-size:30px;margin-top:14px;color:rgba(255,255,255,.95)" data-in="0.2">Exemplo: vendas de um sábado.</p></div></section>
<section class="cena cloud" data-dur="3.4" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:40px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos"><div class="p" data-in="0.1" data-from="left"><span class="n">1</span><span>Tiro as vendas por hora de dezembro</span></div><div class="p" data-in="0.7" data-from="left"><span class="n">2</span><span>Marco a hora que menos vende</span></div><div class="p" data-in="1.3" data-from="left"><span class="n" data-pulsa="2.0">3</span><span>Mudo a escala, não o atendimento</span></div></div></div></section>
{cta(True,'HORA','que eu te mando a planilha de vendas por hora.',2.4,200)}'''))
print('ok',UTIL,SAB,TER,EMENDA)
