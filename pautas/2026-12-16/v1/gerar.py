import json,re
from pathlib import Path
D=Path('pautas/2026-12-16/v1'); V='pautas/2026-12-15/v1'
# ---------- p1 story
h=open(V+'/p1/story.html').read()
css=re.search(r'<style>(.*?)</style>',h,re.S).group(1)
css+='''
 .moeda{display:none} .r{font-size:48px !important;white-space:nowrap}
 .cxd{position:absolute;right:-190px;top:560px;width:420px;height:420px;border:34px solid rgba(30,39,46,.12);border-radius:40px}
 .ln{margin-top:20px}.ln .l{display:flex;justify-content:space-between;font-size:36px;font-weight:600;align-items:baseline}.ln .l b{font:800 56px "Saira";line-height:1}
 .g{display:grid;grid-template-columns:repeat(12,1fr);gap:9px;margin-top:10px}.g i{height:50px;border-radius:9px;background:#C5CBD3}.g i.v{background:transparent;border:3px dashed #A3AFB8}.g i.a{background:var(--blue)}
 .ps .p{display:grid;grid-template-columns:56px 1fr;gap:20px;align-items:center;font-size:38px;line-height:1.15}
'''
g=lambda n,v,c:''.join(f'<i class="{c if k<n else "v"}"></i>' for k in range(v))
story=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{css}</style></head><body>
<section class="cena blue"><div class="cxd livre"></div><div class="camera">
<img class="logo" src="marca/logos/mentor-logo-sobre-azul.svg" style="height:64px;align-self:flex-start">
<div><div class="q">Depósito cheio. Prateleira vazia.</div><div class="r">Meu cliente só compra o que vê.</div></div>
<div><div class="ex"><div class="tt"><span>Panetone, sábado às 15h</span><small>exemplo</small></div>
<div class="ln"><div class="l"><span>Na prateleira</span><b>2</b></div><div class="g">{g(2,12,"")}</div></div>
<div class="ln"><div class="l"><span>No depósito</span><b style="color:var(--blue)">24</b></div><div class="g">{g(24,24,"a")}</div></div></div>
<div class="ps" style="margin-top:20px"><div class="p"><span class="n">1</span><span>Listo os 10 itens que mais saem</span></div><div class="p"><span class="n">2</span><span>Olho a prateleira às 10h, 14h e 17h</span></div><div class="p"><span class="n">3</span><span>Reponho e anoto o que desceu</span></div></div></div>
<div class="resp"><div class="p1">Responda este story com</div><div class="k">PRATELEIRA</div><div class="s">e eu te mando o checklist de reposição da loja.</div><div class="c">Hoje, 12h15, no feed: vitrine de Natal sem preço.</div></div>
</div></section></body></html>'''
(D/'p1/story.html').write_text(story)
# ---------- p2
base=re.search(r'<style>(.*?)</style>',open(V+'/p2/s2.html').read(),re.S).group(1)+'''
.vt{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:36px}
.vt .c{height:150px;border-radius:16px;border:3px dashed rgba(245,246,250,.45);display:flex;align-items:center;justify-content:center;font:800 60px "Saira";color:#F5F6FA}
.vt .c.k{background:var(--cyan);border:0;color:var(--night);font:600 34px "Geist Mono",monospace}
.lg{display:flex;justify-content:space-between;font-size:40px;font-weight:600;margin-top:22px}
.rg{margin-top:26px;font-size:42px;line-height:1.25;border-left:8px solid var(--cyan);padding-left:26px}
.et{background:#F5F6FA;color:var(--night);border-radius:28px;padding:30px 38px;margin-top:36px;display:flex;flex-direction:column;gap:16px}
.et .l{display:flex;justify-content:space-between;align-items:baseline;font-size:42px;border-bottom:2px solid #D8DCE2;padding-bottom:12px}
.et .l:last-child{border:0;padding-bottom:0}
.et .l b{font:600 50px "Geist Mono",monospace}.et .l.v b{font:800 92px "Saira";line-height:.9}
'''
def doc(b): return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{base}</style></head><body>{b}</body></html>'
def logo(v,i): return f'<img class="logo" src="marca/logos/mentor-logo-{v}.svg" data-in="{i}" style="align-self:flex-start">'
# ordem: 7 com preço (pos), 5 sem
sem={2,4,7,8,11}
def s2(first,dur,trans):
    o=-0.6 if first else 0.2
    cel=''.join(f'<div class="c" data-in="{o-.2+.03*k:.2f}" data-from="zoom">?</div>' if k in sem else f'<div class="c k" data-in="{o+.06*k:.2f}" data-from="zoom">R$</div>' for k in range(12))
    return f'''<section class="cena night" data-dur="{dur}" {trans} data-camera="desliza"><div class="big livre" data-flutua>R$ ?</div><div class="camera" style="justify-content:space-between">{logo("escuro",-1 if first else 0)}
<div><div class="t2" style="font-size:92px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Peça na vitrine precisa de preço à vista.</div>
<div class="vt">{cel}</div>
<div class="lg"><span style="color:var(--cyan)" data-in="{o+1.2:.1f}" data-from="left">7 com preço</span><span data-in="{o+1.7:.1f}" data-from="right" data-pulsa="{o+2.2:.1f}">5 sem preço (exemplo)</span></div>
<div class="rg" data-in="{o+2.5:.1f}" data-from="left">Letra legível. Visível enquanto a loja estiver aberta.</div>
<p class="ap" style="font-size:40px;margin-top:24px;color:#F5F6FA" data-in="{o+3.3:.1f}" data-pulsa="{o+3.5:.1f}" data-som="impacto">Na prática: hoje eu olho a vitrine da calçada.</p></div>
<p class="fn" style="margin:0;opacity:1;color:#A3AFB8" data-in="{-.3 if first else .4}">Fonte: Lei 10.962/2004, art. 2º, I; Decreto 5.903/2006, art. 4º.</p></div></section>'''
def s3(first,dur,trans):
    o=-0.5 if first else 0.3
    return f'''<section class="cena blue" data-dur="{dur}" {trans} data-camera="afasta"><div class="quad livre" data-flutua></div><div class="camera" style="justify-content:space-between">{logo("sobre-azul",-1 if first else 0)}
<div><div class="t2" style="font-size:90px" data-palavras data-in="{-0.8 if first else 0}" data-ritmo="0.07">Só a parcela na etiqueta não basta.</div>
<div class="et" data-in="{o}" data-from="down">
<div class="l v" data-in="{o+.2:.1f}" data-from="left"><span>À vista</span><b style="color:var(--blue)">R$ 259</b></div>
<div class="l" data-in="{o+1.0:.1f}" data-from="left"><span>Parcelas</span><b>10x R$ 29,90</b></div>
<div class="l" data-in="{o+1.7:.1f}" data-from="left" data-pulsa="{o+2.3:.1f}"><span>Total a prazo</span><b>R$ 299,00</b></div>
<div class="l" data-in="{o+2.4:.1f}" data-from="left"><span>Juros</span><b>2,7% ao mês</b></div></div>
<p class="ap" style="font-size:40px;margin-top:28px;font-weight:600" data-in="{o+3.2:.1f}" data-pulsa="{o+3.5:.1f}" data-som="impacto">A etiqueta inteira cabe em 4 linhas.<br>Valores de exemplo.</p></div>
<p class="fn" style="margin:0;color:rgba(255,255,255,.95);opacity:1" data-in="{-.3 if first else .4}">Fonte: Decreto 5.903/2006, arts. 3º e 9º, IV.</p></div></section>'''
passos=[("Olho da calçada, não do balcão","Dá para ler o preço de fora?"),("Preço à vista em cada peça","Etiqueta virada para o cliente."),("Parcelou? Mostro a conta toda","Parcelas, total e juros."),("Troquei a peça, troco a etiqueta","Na mesma hora."),("Vitrine e caixa com o mesmo preço","Se divergir, o cliente paga o menor.")]
def s4(anim,dur=0,trans=''):
    it=''.join(f'<div class="it" {f"""data-in="{.6+.5*i:.2f}" data-from="left" """ if anim else ""}><span class="n">{i+1}</span><span>{a}<small>{b}</small></span></div>' for i,(a,b) in enumerate(passos))
    return f'''<section class="cena cloud" data-dur="{dur}" {trans} data-camera="desliza"><div class="camera" style="justify-content:space-between"><img class="logo" src="marca/logos/mentor-logo-claro.svg" style="align-self:flex-start"><div><div class="rot"><span class="marcador acc-bg"></span>Na prática, antes de abrir</div><div class="t2" style="font-size:92px;margin-top:22px" {'data-palavras data-in="0" data-ritmo="0.06"' if anim else ''}>Minha vitrine em 5 passos</div><div class="ck">{it}</div></div><p class="fn" style="margin:0;color:var(--muted-light);opacity:1">Fonte: Lei 10.962/2004 e Decreto 5.903/2006, arts. 3º a 5º.</p></div></section>'''
def cta(anim,pal,txt,dur=0,tam=170):
    a=lambda s: s if anim else ''
    return f'''<section class="cena blue" data-dur="{dur}" data-trans="zoom" data-camera="aproxima"><div class="quad livre" style="top:auto;bottom:-120px" {a('data-flutua')}></div><div class="camera"><img src="marca/logos/mentor-logo-sobre-azul.svg" style="height:96px;align-self:flex-start" {a('data-in="0"')}><div class="fala" style="font-size:96px;margin-top:56px" {a('data-palavras data-in="0.1"')}>Comente</div><div class="cta" style="font-size:{tam}px" {a('data-in="0.3" data-from="zoom" data-pulsa="1.0" data-som="impacto"')}>{pal}</div><div class="fala" style="font-size:64px;margin-top:24px" {a('data-palavras data-in="0.5" data-ritmo="0.06"')}>{txt}</div></div></section>'''
T='que eu te mando o checklist da vitrine com preço.'
(D/'p2/s2.html').write_text(doc(s2(True,5.5,'')));(D/'p2/s3.html').write_text(doc(s3(True,5.5,'')))
(D/'p2/s4.html').write_text(doc(s4(False)));(D/'p2/s5.html').write_text(doc(cta(False,'VITRINE',T)))
c1='''<section class="cena cloud" data-dur="3.0" data-camera="aproxima"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="-1"><div class="t1" style="font-size:108px" data-palavras data-in="-0.9" data-ritmo="0.08">Montei a vitrine de Natal. Cadê o preço?</div><div style="margin-top:50px;display:flex;flex-direction:column;gap:22px" data-in="-0.5">
<div style="display:flex;justify-content:space-between;font-size:40px"><span>Com preço</span><b style="font-family:'Geist Mono'">7 peças</b></div><div style="height:70px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:100%;border-radius:14px;background:#C5CBD3" data-growx="-0.3" data-dur="0.9"></i></div>
<div style="display:flex;justify-content:space-between;font-size:40px;color:var(--blue);font-weight:600"><span>Sem preço</span><b style="font-family:'Geist Mono'">5 peças</b></div><div style="height:70px;border-radius:14px;position:relative;overflow:hidden;background:rgba(30,39,46,.08)"><i style="position:absolute;inset:0 auto 0 0;width:71.4%;border-radius:14px;background:var(--blue)" data-growx="0.5" data-dur="1.1" data-pulsa="2.0"></i></div><div style="font-size:34px;color:var(--muted-light)">Exemplo: vitrine com 12 peças.</div></div></div></section>'''
(D/'p2/video.html').write_text(doc(c1+s2(False,5.2,'data-trans="empurra"')+s3(False,5.0,'data-trans="mascara"')+s4(True,4.6,'data-trans="sobe"')+cta(True,'VITRINE',T,3.0)))
json.dump({"fundo":"cloud","titulo":"Montei a vitrine de Natal. Cadê o preço?","apoio":"Exemplo: 12 peças na vitrine. O que a lei pede?","previa":{"tipo":"barras","series":[{"rotulo":"Com preço","valor":7},{"rotulo":"Sem preço","valor":5,"destaque":True}],"sufixo":" peças"},"chamada":"Arraste para ver a etiqueta certa"},open(D/'p2/capa.json','w'),ensure_ascii=False,indent=1)
# ---------- p3
rc=re.search(r'<style>(.*?)</style>',open(V+'/p3/reel.html').read(),re.S).group(1)+'''
.cal{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:44px}
.cal .d{height:190px;border-radius:20px;background:rgba(245,246,250,.08);border:2px solid rgba(245,246,250,.22);padding:18px 22px;display:flex;flex-direction:column;justify-content:space-between}
.cal .d span{font-size:32px;font-weight:600;color:#A3AFB8}.cal .d b{font:800 96px "Saira";line-height:.85}
.cal .d.x{border:4px solid #F5F6FA}.cal .d.x span{color:#F5F6FA}
.cal .d.ok{background:var(--cyan);border-color:var(--cyan);color:var(--night)}.cal .d.ok span{color:var(--night)}
.mv{margin-top:34px;display:flex;flex-direction:column;gap:26px}
.mv .m{background:#F5F6FA;color:var(--night);border-radius:26px;padding:26px 32px}
.mv .m small{display:block;font-size:36px;color:#5B6670;font-weight:600}
.mv .m div{display:flex;align-items:center;justify-content:space-between;margin-top:8px;font:800 84px "Saira";line-height:1;white-space:nowrap}
.mv .m div em{font:600 36px "Geist";font-style:normal}.mv .m div u{text-decoration:none;color:var(--blue)}
'''
def dia(n,s,c,i,x=''): return f'<div class="d {c}" data-in="{i}" data-from="zoom" {x}><span>{s}</span><b>{n}</b></div>'
reel=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/reel.css"><style>{rc}</style></head><body>
<section class="cena night" data-dur="3.8" data-camera="aproxima"><div class="quadrado livre" style="width:460px;height:460px;left:-220px;top:1280px;background:rgba(0,206,201,.10)" data-flutua></div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-escuro.svg" data-in="-1">
<div class="t1" style="font-size:100px;margin-top:90px" data-palavras data-in="-0.9" data-ritmo="0.07">Meu contrato vence dia 25, feriado. Pago quando?</div>
<div class="cal">{dia(23,"quarta","","-0.8")}{dia(24,"quinta","","-0.7")}{dia(25,"feriado","x","-0.6",'data-pulsa="0.8"')}{dia(26,"sábado","","0.9")}{dia(27,"domingo","","1.4")}{dia(28,"segunda","ok","2.0",'data-pulsa="2.6" data-som="impacto"')}</div></div></section>
<section class="cena blue" data-dur="4.4" data-trans="empurra" data-camera="desliza"><div class="bigm livre" style="right:-300px;top:1250px" data-in="0" data-flutua>+3 dias</div><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-sobre-azul.svg" data-in="0">
<div class="t2" style="font-size:90px;margin-top:80px" data-palavras data-in="0" data-ritmo="0.06">Caiu no feriado? Vai para o próximo dia útil.</div>
<div class="mv"><div class="m" data-in="0.6" data-from="left"><small>Natal</small><div>25/12 <em>sex</em><span style="color:#A3AFB8">→</span><u>28/12</u> <em>seg</em></div></div><div class="m" data-in="1.5" data-from="left" data-pulsa="2.2"><small>Ano Novo</small><div>01/01 <em>sex</em><span style="color:#A3AFB8">→</span><u>04/01</u> <em>seg</em></div></div></div>
<p class="ap" style="font-size:40px;font-weight:600" data-in="2.5" data-pulsa="3.0">Vale se o contrato não disser outra coisa.</p>
<p class="fn" style="margin-top:20px;opacity:1" data-in="0.3">Fonte: Código Civil, art. 132, caput e § 1º.</p></div></section>
<section class="cena cloud" data-dur="4.0" data-trans="mascara" data-camera="afasta"><div class="camera"><img class="logo topo" src="marca/logos/mentor-logo-claro.svg" data-in="0"><div class="rot" data-in="0" style="margin-top:70px"><span class="marcador acc-bg"></span>Na prática, esta semana</div>
<div class="passos" style="margin-top:56px"><div class="p" data-in="0.15" data-from="left"><span class="n">1</span><span>Listo o que vence de 24/12 a 04/01</span></div><div class="p" data-in="0.9" data-from="left"><span class="n">2</span><span>Leio a cláusula de vencimento</span></div><div class="p" data-in="1.7" data-from="left"><span class="n">3</span><span>Imposto tem regra própria: vejo com o contador</span></div><div class="p" data-in="2.5" data-from="left"><span class="n" data-pulsa="3.0">4</span><span>Confirmo a data por escrito</span></div></div></div></section>
{cta(True,'DATAS','que eu te mando a planilha dos vencimentos no feriado.',2.6,210)}
</body></html>'''
(D/'p3/reel.html').write_text(reel)
