from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from playwright.sync_api import sync_playwright
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';PC='0.00%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
CSS='''@page{size:A4;margin:0} body{width:210mm;margin:0;background:#fff} .p{padding:12mm 18mm;color:var(--night)} h1{font:800 22pt "Saira";text-transform:uppercase;line-height:1;margin:6mm 0 3mm}
.sub{font-size:12pt;color:var(--muted-light);margin-bottom:5mm} h2{font:800 14pt "Saira";text-transform:uppercase;margin:6mm 0 2mm}
.msg{background:#F5F6FA;border-left:4px solid var(--blue);border-radius:2mm;padding:4mm 5mm;font-size:12pt;line-height:1.5;margin-bottom:2mm;break-inside:avoid}
.q{font-size:10pt;color:#3b4650;line-height:1.45;margin-bottom:4mm}
.it{display:grid;grid-template-columns:10mm 1fr;gap:4mm;margin-bottom:2.5mm;font-size:11pt;line-height:1.4;break-inside:avoid}.box{width:7mm;height:7mm;border:2px solid var(--blue);border-radius:2mm}
.it small{display:block;color:#5B6670;font-size:9.5pt}
.ft{margin-top:6mm;padding-top:4mm;border-top:1px solid #C5CBD3;font-size:9pt;color:var(--muted-light);line-height:1.5}'''
doc=lambda b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/base.css"><style>{CSS}</style></head><body><div class="p"><img src="marca/logos/mentor-logo-claro.svg" style="height:12mm">{b}</div></body></html>'
ck=lambda L: ''.join(f'<div class="it"><div class="box"></div><div>{a}<small>{b}</small></div></div>' for a,b in L)
# 1 mensagens de Ano Novo (story ANO)
m1=doc('''<h1>3 mensagens prontas de Ano Novo</h1>
<p class="sub">Para mandar hoje, 31/12, ou amanhã aos clientes que compraram em 2026. Troque o que está entre colchetes e use o canal onde o cliente comprou.</p>
<h2>1. Para quem mais comprou no ano</h2>
<div class="msg">Oi, [nome]. Obrigado por comprar com a gente em 2026. Foi bom ter você por perto o ano todo. Feliz Ano Novo para você e sua família.</div>
<p class="q">Objetivo: só agradecer. Sem oferta e sem link.</p>
<h2>2. Para quem comprou uma vez</h2>
<div class="msg">Oi, [nome]. Passando para desejar um feliz 2027. Obrigado por ter escolhido a [nome da empresa] este ano. Em janeiro, abrimos dia [dia], às [hora].</div>
<p class="q">Objetivo: lembrar que a empresa existe e avisar quando volta a abrir.</p>
<h2>3. Para quem faz pedido recorrente (cliente empresa)</h2>
<div class="msg">Oi, [nome]. Obrigado pela parceria em 2026. Para janeiro, nosso primeiro dia de entrega é [dia]. Se quiser, já deixo seu pedido anotado.</div>
<p class="q">Objetivo: agradecer e já organizar o primeiro pedido de janeiro. Uma pergunta de sim ou não.</p>
<h2>Como eu organizaria</h2>'''+ck([("Lista dos 20 clientes que mais compraram em 2026","Nome, telefone e canal onde compraram."),("Uma mensagem por pessoa, com o nome dela","Nada de lista de transmissão com nome genérico."),("Quem pediu para não receber mensagens sai da lista","Respeite o pedido na hora."),("Anoto quem respondeu","É a lista para o primeiro contato de janeiro.")])+'<p class="ft">Mentor · Clareza para decidir. Modelos de mensagem: adapte ao jeito que você fala com seus clientes.</p>')
# 2 checklist da troca de preço (reel ETIQUETA)
m3=doc('''<h1>Checklist da troca de preço</h1>
<p class="sub">Para o reajuste de janeiro. Se o mesmo produto tiver preços diferentes na etiqueta, no caixa ou no site, o cliente paga o menor (Lei 10.962/2004, art. 5º).</p>
<h2>Antes de mudar o preço</h2>'''+ck([("Listo os produtos que vão mudar","Código, preço antigo e preço novo."),("Separo onde cada preço aparece","Etiqueta, gôndola, vitrine, cartaz, site, catálogo do WhatsApp."),("Marco o dia da troca","Preço no sistema e etiqueta mudam no mesmo dia.")])+'''<h2>No dia da troca</h2>'''+ck([("Troco o preço no sistema do caixa","E imprimo as etiquetas novas pela mesma lista."),("Troco etiqueta e cartaz antes de abrir","Tiro os cartazes de promoção que já acabaram."),("Atualizo site e catálogo","Com o mesmo preço da etiqueta.")])+'''<h2>Depois da troca</h2>'''+ck([("Confiro 10 itens: etiqueta × caixa","Passo o produto no leitor e comparo com a etiqueta."),("Achei diferença? Corrijo na hora","Enquanto não corrigir, vale o menor preço."),("Repito a conferência na semana seguinte","Nos itens que mais vendem.")])+'''<h2>Conta pronta (exemplo)</h2>
<div class="msg">Etiqueta R$ 49,90 e caixa R$ 54,90: o cliente paga R$ 49,90. São R$ 5 a menos por unidade. Em 30 unidades, R$ 150 do reajuste que não entraram no caixa.</div>
<p class="ft">Fonte: Lei nº 10.962/2004, art. 5º — "o consumidor pagará o menor dentre eles" — https://planalto.gov.br/ccivil_03/_Ato2004-2006/2004/Lei/L10.962.htm<br>Material informativo. Valores de exemplo. Confirme seu caso com um advogado ou com o Procon da sua cidade.<br>Mentor · Clareza para decidir.</p>''')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    for nome,h in (('modelo-mensagens-ano-novo',m1),('checklist-troca-de-preco',m3)):
        Path(f'materiais/{nome}.html').write_text(h)
        tmp=Path(f'_{nome}.html');tmp.write_text(h)
        pg.goto('file://'+str(tmp.resolve()));pg.wait_for_timeout(400)
        pg.pdf(path=f'materiais/{nome}.pdf',format='A4',print_background=True);tmp.unlink()
    b.close()
# 3 planilha do caixa parado (carrossel RENDE)
wb=Workbook();ws=wb.active;ws.title='Caixa parado'
ws['A1']='Mentor · Planilha do caixa parado — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. A planilha separa o que fica na conta (o que você paga em 30 dias) e estima quanto o resto renderia. Valores de exemplo: troque pelos seus.'
L=[('Saldo hoje na conta da empresa (R$)',20000,M),('Taxa anual de referência (Selic, Banco Central)',0.1375,PC),('Quanto a sua aplicação paga da referência (%)',1.0,'0%')]
for r,(a,v,f) in enumerate(L,4): ws[f'A{r}']=a;ws[f'B{r}']=v;ws[f'B{r}'].number_format=f;ws[f'B{r}'].font=IN
ws.column_dimensions['A'].width=58;ws.column_dimensions['B'].width=20;ws.column_dimensions['D'].width=60
cab(ws,8,['O que pago nos próximos 30 dias','Valor (R$)'],[58,20]);ws.freeze_panes=None
for r,(a,v) in enumerate([('Fornecedores',6500),('Salários e encargos',4800),('Impostos',1800),('Aluguel e contas fixas',2400)],9): ws[f'A{r}']=a;ws[f'B{r}']=v
for r in range(9,29): ws[f'A{r}'].font=IN;ws[f'B{r}'].font=IN;ws[f'B{r}'].number_format=M
R=[('Fica na conta (total dos próximos 30 dias)','=SUM(B9:B28)',M),('Pode render (saldo − fica na conta)','=MAX(B4-B30,0)',M),('Taxa ao mês equivalente','=(1+B5*B6)^(1/12)-1','0.000%'),('Rendimento estimado em 1 mês (antes do IR)','=B31*B32',M),('Rendimento estimado em 12 meses (antes do IR)','=B31*B5*B6',M),('Parado na conta corrente, rende','=0',M)]
for r,(a,f,n) in enumerate(R,30): ws[f'A{r}']=a;ws[f'B{r}']=f;ws[f'B{r}'].number_format=n;ws[f'A{r}'].font=BD
ws['A37']='Exemplo do post: R$ 20 mil inteiros rendendo a Selic de 13,75% ao ano = cerca de R$ 216 no 1º mês e R$ 2.750 em 12 meses, antes do imposto de renda.'
ws['A38']='Nesta planilha, só rende o que sobra depois de separar as contas de 30 dias (linha 31).'
ws['A39']='Simplificação: a taxa é anual e não desconta IR nem tarifas. A sua aplicação pode render menos que a Selic: confira com o gerente e o contador. Não é recomendação de investimento.'
ws['A40']='Fonte: Banco Central, ata da 283ª reunião do Copom (8 e 9/12/2026): Selic em 13,75% ao ano — https://www.bcb.gov.br/content/copom/atascopom/Copom283-not20261209283.pdf'
ws['D4']='Atualize a linha 5 depois de cada reunião do Copom.'
wb.save('materiais/planilha-caixa-parado.xlsx')
print('ok')
