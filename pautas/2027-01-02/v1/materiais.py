import datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
V='pautas/2026-12-31/v1/materiais.py'
src=open(V).read()
CSS=src.split("CSS='''")[1].split("'''")[0]
doc=lambda b: f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="marca/base.css"><style>{CSS}</style></head><body><div class="p"><img src="marca/logos/mentor-logo-claro.svg" style="height:12mm">{b}</div></body></html>'
ck=lambda L: ''.join(f'<div class="it"><div class="box"></div><div>{a}<small>{b}</small></div></div>' for a,b in L)
# 1 pauta da reunião de 10 minutos (story EQUIPE)
m1=doc('''<h1>Pauta da reunião de 10 minutos</h1>
<p class="sub">Para o primeiro sábado de janeiro, antes de abrir. Em pé, com todo mundo junto. Preencha os espaços antes da reunião.</p>
<h2>1. A meta de janeiro (3 minutos)</h2>
<div class="msg">Em janeiro, a meta é vender R$ [valor] no mês. Dá R$ [valor ÷ dias abertos] por dia. Toda segunda eu mostro onde estamos.</div>
<p class="q">Um número só. Se não tem meta ainda, use o que vendeu em janeiro do ano passado como ponto de partida.</p>
<h2>2. Quem folga e quando (3 minutos)</h2>
<div class="msg">Folgas e férias de janeiro: [nome] — [datas]. [nome] — [datas]. Quem precisar trocar, fala comigo até [dia].</div>
<p class="q">A escala impressa fica no mesmo lugar de sempre.</p>
<h2>3. O que muda na loja este mês (3 minutos)</h2>
<div class="msg">Em janeiro muda: [preços que sobem], [produtos que entram ou saem], [horário], [liquidação].</div>
<p class="q">No máximo 3 mudanças. O resto vai por escrito no grupo da equipe.</p>
<h2>4. Pergunta para a equipe (1 minuto)</h2>
<div class="msg">O que atrapalhou vocês em dezembro e eu posso resolver em janeiro?</div>
<h2>Depois da reunião</h2>'''+ck([("Anoto o que a equipe falou","E respondo até a próxima reunião."),("Mando a meta e as folgas por escrito","No grupo da equipe, no mesmo dia."),("Marco a próxima reunião","Mesmo dia da semana, mesmo horário.")])+'<p class="ft">Mentor · Clareza para decidir. Modelo de pauta: adapte ao jeito da sua equipe. Sem dado de fonte externa.</p>')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    for nome,h in (('pauta-reuniao-de-janeiro',m1),):
        Path(f'materiais/{nome}.html').write_text(h)
        tmp=Path(f'_{nome}.html');tmp.write_text(h)
        pg.goto('file://'+str(tmp.resolve()));pg.wait_for_timeout(400)
        pg.pdf(path=f'materiais/{nome}.pdf',format='A4',print_background=True);tmp.unlink()
    b.close()
# 2 planilha do arquivo de documentos (carrossel GAVETA)
CTN='https://www.planalto.gov.br/ccivil_03/leis/L5172compilado.htm'
LC='https://www2.camara.leg.br/legin/fed/leicom/2006/leicomplementar-123-14-dezembro-2006-548099-normaatualizada-pl.pdf'
wb=Workbook();ws=wb.active;ws.title='Arquivo de documentos'
ws['A1']='Mentor · Planilha do arquivo de documentos — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Uma linha por caixa ou pasta. Preencha em azul. A planilha calcula o fim do prazo geral do fisco para lançar o imposto (5 anos contados de 1º de janeiro do ano seguinte) e avisa: nada sai sem o ok do contador.'
cab(ws,4,['Caixa/pasta','Tipo de papel','Ano dos papéis','Digitalizado? (sim/não)','Onde está o arquivo digital','É de funcionário? (sim/não)','Fim do prazo geral para lançar (art. 173, I)','Ok do contador? (sim/não)','Situação','Descartado em'],[12,28,12,14,28,14,20,14,34,14])
ex=[('Cx 01','Notas de venda',2021,'sim','Nuvem / Notas 2021','não','sim'),('Cx 02','Notas de compra',2021,'sim','Nuvem / Compras 2021','não','não'),('Cx 03','Folha e FGTS',2021,'não','','sim','não'),('Cx 04','Notas de venda',2022,'não','','não','não')]
dv=DataValidation(type='list',formula1='"sim,não"',allow_blank=True);ws.add_data_validation(dv)
for i in range(40):
    r=5+i
    if i<len(ex):
        for c,v in zip((1,2,3,4,5,6,8),ex[i]): ws.cell(r,c,v)
    for c in (1,2,3,4,5,6,8,10): ws.cell(r,c).font=IN
    for c in (4,6,8): dv.add(ws.cell(r,c))
    ws.cell(r,10).number_format='DD/MM/YYYY'
    ws.cell(r,7,f'=IF(C{r}="","",DATE(C{r}+5,12,31))').number_format='DD/MM/YYYY'
    ws.cell(r,9,f'=IF(C{r}="","",IF(F{r}="sim","papel de funcionário: outros prazos, pergunte ao contador",IF(TODAY()<=G{r},"guardar: prazo geral ainda corre",IF(H{r}="sim","pode descartar (picotado)","guardar até o ok do contador"))))')
R=[('Caixas no arquivo','=COUNTA(A5:A44)'),('Caixas ainda no prazo geral','=COUNTIF(I5:I44,"guardar: prazo geral*")'),('Caixas liberadas pelo contador','=COUNTIF(I5:I44,"pode descartar*")'),('Caixas não digitalizadas','=COUNTIF(D5:D44,"não")')]
for r,(a,f) in enumerate(R,47): ws[f'A{r}']=a;ws[f'G{r}']=f;ws[f'A{r}'].font=BD
ws['A52']='Regra geral (CTN, art. 173, I): o fisco tem 5 anos, contados do 1º dia do ano seguinte àquele em que o lançamento poderia ter sido feito, para lançar o imposto. Exemplo: nota de março de 2021 → prazo até 31/12/2026.'
ws['A53']='Atenção: imposto já lançado ou declarado tem mais 5 anos para ser cobrado (CTN, art. 174), e livros e comprovantes ficam guardados até acabar esse prazo (CTN, art. 195, parágrafo único). No Simples, a LC 123/2006, art. 26, II, manda guardar os documentos da apuração enquanto não decorrer a decadência e não prescreverem as ações. Fraude, parcelamento e processo em andamento mudam o prazo.'
ws['A54']='Papéis de funcionário (folha, FGTS, férias, rescisão) seguem outras regras: pergunte ao contador. Linhas 5 a 8 são exemplo.'
ws['A55']=f'Fontes: Código Tributário Nacional (Lei 5.172/1966), arts. 173, 174 e 195 — {CTN} · Lei Complementar 123/2006, art. 26, II — {LC}'
wb.save('materiais/planilha-arquivo-de-documentos.xlsx')
# 3 modelo de orçamento com validade (reel VALIDADE)
CDC='https://planalto.gov.br/ccivil_03/leis/l8078compilado.htm'
wb=Workbook();ws=wb.active;ws.title='Orçamento'
ws.column_dimensions['A'].width=34;ws.column_dimensions['B'].width=16;ws.column_dimensions['C'].width=14;ws.column_dimensions['D'].width=16;ws.column_dimensions['E'].width=18
ws['A1']='Mentor · Modelo de orçamento com validade — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. O CDC (art. 40) pede no orçamento de serviço: mão de obra, materiais e equipamentos, condições de pagamento e datas de início e término. Sem prazo escrito, o orçamento vale 10 dias do recebimento pelo cliente (§ 1º).'
L=[(4,'Empresa',''),(5,'Cliente',''),(6,'Serviço','Pintura da fachada (exemplo)'),(7,'Data em que o cliente recebeu',dt.date(2026,12,20)),(8,'Validade (dias)',10)]
for r,a,v in L:
    ws[f'A{r}']=a;ws[f'A{r}'].font=BD;ws[f'B{r}']=v;ws[f'B{r}'].font=IN
ws['B7'].number_format='DD/MM/YYYY'
ws['A9']='Válido até';ws['A9'].font=BD;ws['B9']='=IF(OR(B7="",B8=""),"",B7+B8)';ws['B9'].number_format='DD/MM/YYYY';ws['B9'].font=Font(bold=True,color='0984E3')
ws['A10']='Situação hoje';ws['A10'].font=BD;ws['B10']='=IF(B9="","",IF(TODAY()<=B9,"válido","vencido: confirme o preço antes de aceitar"))'
cab(ws,12,['Item','Tipo (mão de obra/material/equipamento)','Quantidade','Preço unitário (R$)','Total (R$)'],[34,22,14,18,18])
it=[('Mão de obra de pintura','mão de obra',1,3200),('Tinta e massa','material',1,1350),('Andaime (aluguel)','equipamento',1,250)]
for i in range(12):
    r=13+i
    if i<len(it):
        for c,v in zip((1,2,3,4),it[i]): ws.cell(r,c,v)
    for c in (1,2,3,4): ws.cell(r,c).font=IN
    ws.cell(r,4).number_format=M
    ws.cell(r,5,f'=IF(OR(C{r}="",D{r}=""),"",C{r}*D{r})').number_format=M
ws['A26']='Total do orçamento';ws['A26'].font=BD;ws['E26']='=SUM(E13:E24)';ws['E26'].number_format=M;ws['E26'].font=BD
for r,a in ((28,'Condições de pagamento'),(29,'Data de início do serviço'),(30,'Data de término do serviço')):
    ws[f'A{r}']=a;ws[f'A{r}'].font=BD;ws[f'B{r}'].font=IN
    if r>28: ws[f'B{r}'].number_format='DD/MM/YYYY'
ws['A32']='Aprovado pelo cliente em';ws['A32'].font=BD;ws['B32'].font=IN;ws['B32'].number_format='DD/MM/YYYY'
ws['A34']='Depois de aprovado, o orçamento obriga as duas partes e só muda com acordo entre elas (CDC, art. 40, § 2º).'
ws['A35']='Valores das linhas 6 e 13 a 15 são exemplo: troque pelos seus. Vale para orçamento de serviço a consumidor; para cliente empresa, combine a validade por escrito.'
ws['A36']=f'Fonte: Código de Defesa do Consumidor (Lei 8.078/1990), art. 40, caput e §§ 1º e 2º — {CDC}'
wb.save('materiais/modelo-orcamento-com-validade.xlsx')
print('ok')
