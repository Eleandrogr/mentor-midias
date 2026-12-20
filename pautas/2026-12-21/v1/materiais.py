import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy'
def cab(ws,tit,sub,hs,larg,r):
    ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,2)
# 1 troco
wb=Workbook();ws=wb.active;ws.title='Troco'
cab(ws,'Mentor · Planilha do troco do caixa — Clareza para decidir.','Preencha as colunas em azul. Quantidades de exemplo.',['Nota ou moeda','Valor (R$)','Tenho (unidades)','Uso por dia (unidades)','Dias de loja aberta até repor','Preciso (unidades)','Falta buscar (unidades)','Falta buscar (R$)'],[18,12,14,16,18,14,16,16],4)
ex=[('Nota de 50',50,4,4),('Nota de 20',20,6,8),('Nota de 10',10,5,12),('Nota de 5',5,10,10),('Nota de 2',2,20,15),('Moeda de 1',1,3,20),('Moeda de 0,50',.5,20,12),('Moeda de 0,25',.25,20,8),('Moeda de 0,10',.1,20,8),('Moeda de 0,05',.05,20,6)]
for r,(a,v,t,u) in enumerate(ex,5):
    for c,x in zip('ABCDE',(a,v,t,u,4)): ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=D{r}*E{r}';ws[f'G{r}']=f'=MAX(0,F{r}-C{r})';ws[f'H{r}']=f'=G{r}*B{r}'
    for c in 'CDE': ws[f'{c}{r}'].font=IN
    for c in 'BH': ws[f'{c}{r}'].number_format=M
ws['A15']='Total';ws['H15']='=SUM(H5:H14)';ws['H15'].number_format=M
for c in('A15','H15'): ws[c].font=BD
ws['A17']='Não sabe o uso por dia? Conte o troco de manhã e à noite por dois dias e anote a diferença.'
ws['A18']='Dica: confira com o seu banco o horário do dia 24 e se ele troca moedas.'
wb.save('materiais/planilha-troco-do-caixa.xlsx')
# 2 saída antecipada
wb=Workbook();ws=wb.active;ws.title='Conta'
ws.column_dimensions['A'].width=62;ws.column_dimensions['B'].width=20;ws.column_dimensions['C'].width=70
ws['A1']='Mentor · Planilha da saída antecipada do contrato com data para acabar — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Só para dispensa sem justa causa, contratado direto pela empresa. Preencha as células em azul. Valores de exemplo.'
L=[('Último dia trabalhado',dt.date(2026,12,26),'',DT,1),('Data final do contrato',dt.date(2027,1,25),'',DT,1),('Remuneração do mês (R$)',2000,'Salário e médias habituais. Confirme com o contador.',M,1),('Depósitos de FGTS feitos no contrato (R$)',160,'Veja no extrato do FGTS. Exemplo.',M,1),('Tem cláusula de saída antecipada? (Sim ou Não)','Não','Se Sim, vale a regra do aviso prévio (CLT, art. 481). Peça a conta ao contador.',None,1),
('Dias que faltam','=MAX(0,B5-B4)','Dias corridos depois do último dia trabalhado.','0',0),('Receberia até o fim (R$)','=ROUND(B6/30*B9,2)','Mês de 30 dias. Estimativa.',M,0),('Metade do que falta (R$)','=IF(B8="Sim",0,ROUND(B10/2,2))','CLT, art. 479.',M,0),('Multa de 40% do FGTS (R$)','=ROUND(B7*40%,2)','Decreto 99.684/1990, arts. 9º e 14.',M,0),('Soma da saída antecipada (R$)','=IF(B8="Sim","Peça a conta ao contador",B11+B12)','Fora o acerto normal da saída (dias trabalhados, 13º, férias).',M,0),('Pagar até','=B4+10','Até 10 dias do fim do contrato (CLT, art. 477, § 6º).',DT,0)]
for r,(a,b,c,f,e) in enumerate(L,4):
    ws[f'A{r}']=a;ws[f'B{r}']=b;ws[f'C{r}']=c;ws[f'B{r}'].alignment=Alignment(horizontal='right')
    if f: ws[f'B{r}'].number_format=f
    if e: ws[f'B{r}'].font=IN
for c in('A13','B13'): ws[c].font=BD
v=DataValidation(type='list',formula1='"Sim,Não"');ws.add_data_validation(v);v.add('B8')
for i,t in enumerate(['Antes de avisar:','1. Leia a data final do contrato e compare com o custo de esperar o fim.','2. Procure a cláusula de saída antecipada.','3. Veio por agência de trabalho temporário (Lei 6.019/1974)? A regra é outra: fale com a agência.','4. Pergunte ao contador se a pessoa tem estabilidade.','Esta conta é uma estimativa. Confirme com o contador antes de pagar.'],16): ws[f'A{i}']=t
wb.save('materiais/planilha-saida-antecipada.xlsx')
# 3 descontos
wb=Workbook();ws=wb.active;ws.title='Descontos'
cab(ws,'Mentor · Planilha dos descontos do balcão — Clareza para decidir.','Uma linha por venda com desconto. Preencha as colunas em azul. Valores de exemplo.',['Data','Quem vendeu','Preço da etiqueta (R$)','Preço cobrado (R$)','Desconto (R$)','Desconto (%)','Aviso'],[13,20,18,18,14,14,26],4)
ws['I4']='Desconto máximo da loja';ws['J4']=.03;ws['J4'].number_format='0.0%';ws['J4'].font=IN;ws.column_dimensions['I'].width=26
ex=[('Vendedor 1',187,180),('Vendedor 2',95,90),('Vendedor 1',320,315)]
for r in range(5,505):
    if r-5<3:
        for c,x in zip('ABCD',(dt.date(2026,12,21),*ex[r-5])): ws[f'{c}{r}']=x
    ws[f'E{r}']=f'=IF(OR(C{r}="",D{r}=""),"",C{r}-D{r})';ws[f'F{r}']=f'=IF(E{r}="","",E{r}/C{r})';ws[f'G{r}']=f'=IF(F{r}="","",IF(F{r}>$J$4,"Passou do máximo",""))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT;ws[f'F{r}'].number_format='0.0%'
    for c in 'CDE': ws[f'{c}{r}'].number_format=M
w=wb.create_sheet('Resumo');cab(w,'Resumo','Escreva o nome como está na aba Descontos.',['Quem vendeu','Vendas com desconto','Desconto total (R$)','Passaram do máximo'],[24,18,20,18],4)
for r in range(5,15):
    if r<7: w[f'A{r}']=f'Vendedor {r-4}'
    w[f'A{r}'].font=IN
    w[f'B{r}']=f'=IF(A{r}="","",COUNTIFS(Descontos!B5:B504,A{r}))';w[f'C{r}']=f'=IF(A{r}="","",SUMIFS(Descontos!E5:E504,Descontos!B5:B504,A{r}))';w[f'D{r}']=f'=IF(A{r}="","",COUNTIFS(Descontos!B5:B504,A{r},Descontos!G5:G504,"Passou do máximo"))';w[f'C{r}'].number_format=M
w['A15']='Total da loja';w['C15']='=SUM(Descontos!E5:E504)';w['C15'].number_format=M;w['A15'].font=w['C15'].font=BD
s=wb.create_sheet('Simulação');s.column_dimensions['A'].width=40;s.column_dimensions['B'].width=18
for r,(a,b) in enumerate([('Desconto por venda (R$)',7),('Vendas com desconto por dia',10),('Dias de loja aberta no mês',26)],3): s[f'A{r}']=a;s[f'B{r}']=b;s[f'B{r}'].font=IN
s['A1']='Quanto o desconto custa no mês (exemplo)';s['A1'].font=BD;s['A7']='Por dia (R$)';s['B7']='=B3*B4';s['A8']='No mês (R$)';s['B8']='=B7*B5';s['A8'].font=s['B8'].font=BD
for c in('B3','B7','B8'): s[c].number_format=M
wb.save('materiais/planilha-descontos-do-balcao.xlsx')
