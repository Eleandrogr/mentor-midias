from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';PC='0.0%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
def tit(ws,a,b):
    ws['A1']=a;ws['A1'].font=Font(bold=True,size=13);ws['A2']=b
# 1 itens sem venda em dezembro (story PARADO)
wb=Workbook();ws=wb.active;ws.title='Itens sem venda'
tit(ws,'Mentor · Planilha dos itens sem venda em dezembro — Clareza para decidir.','Preencha em azul. Uma linha por item. Linhas 5 a 7 são exemplo: apague e use as suas.')
cab(ws,4,['Item','Tenho hoje (un.)','Vendi em dezembro (un.)','Custo unitário (R$)','Dinheiro parado (R$)','O que fazer','Ação escolhida'],[28,14,16,16,18,46,28])
N=304
for r in range(5,N+1):
    ws[f'E{r}']=f'=IF(OR(B{r}="",D{r}=""),"",B{r}*D{r})'
    ws[f'F{r}']=f'=IF(C{r}="","",IF(C{r}=0,"Sem venda no mês: pôr na frente ou montar kit; não recomprar em janeiro",IF(B{r}>C{r}*3,"Venda lenta: comprar pouco em janeiro","Vende: repor pela venda do janeiro passado")))'
    for c in 'ABCDG': ws[f'{c}{r}'].font=IN
    for c in 'DE': ws[f'{c}{r}'].number_format=M
for r,(n,b,c,d) in enumerate([('Item exemplo 1',14,0,22),('Item exemplo 2',40,9,8.5),('Item exemplo 3',12,30,15)],5):
    ws[f'A{r}']=n;ws[f'B{r}']=b;ws[f'C{r}']=c;ws[f'D{r}']=d
s=wb.create_sheet('Resumo');s.column_dimensions['A'].width=40;s.column_dimensions['B'].width=18
s['A1']='Resumo';s['A1'].font=BD
R=f"'Itens sem venda'"
for i,(a,f,fmt) in enumerate([('Itens na lista',f'=COUNTA({R}!A5:A{N})','0'),('Itens sem nenhuma venda em dezembro',f'=COUNTIF({R}!C5:C{N},0)','0'),('Dinheiro parado nos itens sem venda (R$)',f'=SUMIF({R}!C5:C{N},0,{R}!E5:E{N})',M)],3):
    s[f'A{i}']=a;s[f'B{i}']=f;s[f'B{i}'].number_format=fmt
s['A8']='Na prática: 1) tire a lista do que não saiu em dezembro; 2) ponha na frente ou monte um kit; 3) não recompre em janeiro.'
wb.save('materiais/planilha-itens-sem-venda-dezembro.xlsx')
# 2 faturamento do MEI em 2026 (carrossel MEI)
wb=Workbook();ws=wb.active;ws.title='Faturamento 2026'
tit(ws,'Mentor · Planilha do faturamento do MEI em 2026 — Clareza para decidir.','Preencha em azul o que entrou de venda em cada mês (notas, Pix, cartão e dinheiro). A planilha compara com o teto de 2026.')
ws['A3']='Teto do MEI em 2026 (R$):';ws['C3']=81000
ws['A4']='Teto + 20% (R$):';ws['C4']='=C3*1.2'
ws['A5']='Teto do MEI em 2027 (R$):';ws['C5']=110000
for c in ('C3','C4','C5'): ws[c].number_format=M
ws['C3'].font=IN;ws['C5'].font=IN
cab(ws,7,['Mês','Faturamento do mês (R$)','Acumulado no ano (R$)'],[16,22,22])
ms=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro']
for i,m in enumerate(ms):
    r=8+i;ws[f'A{r}']=m;ws[f'B{r}'].font=IN;ws[f'B{r}'].number_format=M
    ws[f'C{r}']=f'=SUM($B$8:B{r})';ws[f'C{r}'].number_format=M
for a,f,fmt in [('A21','Faturamento de 2026 (R$)','=SUM(B8:B19)'),]: pass
ws['A21']='Faturamento de 2026 (R$)';ws['C21']='=SUM(B8:B19)'
ws['A22']='Passou do teto em (R$)';ws['C22']='=MAX(0,C21-C3)'
ws['A23']='Passou do teto em (%)';ws['C23']='=IF(C21=0,0,MAX(0,C21/C3-1))'
ws['A24']='Situação';ws['C24']='=IF(C21<=C3,"Dentro do teto de 2026",IF(C21<=C4,"Até 20% acima: DAS complementar sobre o excesso; fale com o contador","Mais de 20% acima: desenquadramento retroage ao início do ano; fale com o contador já"))'
for c in ('C21','C22'): ws[c].number_format=M
ws['C23'].number_format=PC
for c in ('A21','A22','A23','A24','C21','C24'): ws[c].font=BD
ws['A26']='Exemplo do post: faturei R$ 90.000 em 2026. Passei R$ 9.000 do teto (11%), dentro dos 20%: DAS complementar sobre os R$ 9.000.'
ws['A27']='Fontes: gov.br, Ministério do Empreendedorismo — https://www.gov.br/memp/pt-br/teto-do-mei · Lei Complementar nº 238/2026 (teto de R$ 110 mil em 2027) — https://www.planalto.gov.br/ccivil_03/Leis/LCP/Lcp238.htm'
ws['A28']='Material informativo. Confirme com o contador a sua situação e o que muda para você em 2027.'
wb.save('materiais/planilha-faturamento-mei-2026.xlsx')
# 3 desconto que cabe na margem (reel DESCONTO)
wb=Workbook();ws=wb.active;ws.title='Desconto na margem'
tit(ws,'Mentor · Planilha do desconto que cabe na margem — Clareza para decidir.','Preencha em azul. Mostra quanto sobra por peça com o desconto e quantas peças precisa vender para ganhar o mesmo. Linhas 5 a 7 são exemplo.')
cab(ws,4,['Item','Preço (R$)','Custo (R$)','Desconto (%)','Preço com desconto (R$)','Sobra sem desconto (R$)','Sobra com desconto (R$)','Peças para ganhar o mesmo que 1 sem desconto','Aviso'],[26,12,12,12,16,16,16,20,36])
N=304
for r in range(5,N+1):
    ws[f'E{r}']=f'=IF(OR(B{r}="",D{r}=""),"",B{r}*(1-D{r}))'
    ws[f'F{r}']=f'=IF(OR(B{r}="",C{r}=""),"",B{r}-C{r})'
    ws[f'G{r}']=f'=IF(OR(E{r}="",C{r}=""),"",E{r}-C{r})'
    ws[f'H{r}']=f'=IF(G{r}="","",IF(G{r}<=0,"não recupera",ROUNDUP(F{r}/G{r},1)))'
    ws[f'I{r}']=f'=IF(G{r}="","",IF(G{r}<=0,"Desconto maior que a margem: vende no prejuízo",IF(F{r}/G{r}>=3,"Desconto pesado: só no que está parado","Desconto cabe na margem")))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    for c in 'BCEFG': ws[f'{c}{r}'].number_format=M
    ws[f'D{r}'].number_format=PC
for r,(n,b,c,d) in enumerate([('Item exemplo 1',100,60,0.30),('Item exemplo 2',100,60,0.10),('Item exemplo 3',50,40,0.25)],5):
    ws[f'A{r}']=n;ws[f'B{r}']=b;ws[f'C{r}']=c;ws[f'D{r}']=d
ws[f'A{N+2}']='Exemplo do vídeo (item 1): preço R$ 100, custo R$ 60, sobra R$ 40. Com 30% de desconto, vendo por R$ 70 e sobram R$ 10: preciso vender 4 peças para ganhar o mesmo.'
ws[f'A{N+3}']='Custo = o que você pagou na peça. Não inclui impostos, taxa do cartão e comissão: some esses valores ao custo para uma conta mais real.'
wb.save('materiais/planilha-desconto-na-margem.xlsx')
print('ok')
