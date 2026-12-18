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
def lista(ws,rng,ops):
    v=DataValidation(type='list',formula1='"'+','.join(ops)+'"',allow_blank=True);ws.add_data_validation(v);v.add(rng)
# 1 devoluções
wb=Workbook();ws=wb.active;ws.title='Devolucoes'
cab(ws,'Mentor · Planilha das peças que voltam na troca — Clareza para decidir.','Uma linha por produto que voltou. Preencha as colunas em azul. Valores de exemplo.',['Data','Produto','Quantidade','Como voltou','Para onde vai','Lançado no estoque?','Custo da peça (R$)','Valor parado sem lançar (R$)'],[13,28,13,18,20,16,16,20],4)
ex=[(dt.date(2026,12,26),'Camisa básica M',6,'Perfeita','Sim',40),(dt.date(2026,12,26),'Caixa de som',2,'Caixa aberta','Não',90),(dt.date(2026,12,26),'Relógio',1,'Com defeito','Não',70)]
for r in range(5,105):
    if r-5<len(ex):
        for c,x in zip('ABCDFG',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'E{r}']=f'=IF(D{r}="","",IF(D{r}="Perfeita","Prateleira",IF(D{r}="Caixa aberta","Oferta","Fornecedor")))'
    ws[f'H{r}']=f'=IF(AND(C{r}<>"",F{r}<>"Sim"),C{r}*G{r},0)'
    for c in 'ABCDFG': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT
    for c in 'GH': ws[f'{c}{r}'].number_format=M
lista(ws,'D5:D104',['Perfeita','Caixa aberta','Com defeito']);lista(ws,'F5:F104',['Sim','Não'])
w2=wb.create_sheet('Resumo');cab(w2,'Resumo','Calculado pela aba Devolucoes.',['Destino','Peças','Ainda sem lançar'],[26,14,18],4)
for r,n in enumerate(['Prateleira','Oferta','Fornecedor'],5):
    w2[f'A{r}']=n;w2[f'B{r}']=f'=SUMIFS(Devolucoes!C5:C104,Devolucoes!E5:E104,A{r})';w2[f'C{r}']=f'=B{r}-SUMIFS(Devolucoes!C5:C104,Devolucoes!E5:E104,A{r},Devolucoes!F5:F104,"Sim")'
w2['A8']='Total';w2['B8']='=SUM(B5:B7)';w2['C8']='=SUM(C5:C7)';w2['A10']='Valor parado sem lançar (R$)';w2['B10']='=SUM(Devolucoes!H5:H104)';w2['B10'].number_format=M
for c in('A8','B8','C8','A10','B10'): w2[c].font=BD
wb.save('materiais/planilha-pecas-devolvidas.xlsx')
# 2 faltas da equipe
wb=Workbook();eq=wb.active;eq.title='Equipe'
cab(eq,'Mentor · Planilha de faltas da equipe — Clareza para decidir.','Preencha as colunas em azul. O início do período é a data de entrada ou o último aniversário dela. Valores de exemplo.',['Nome','Salário do mês (R$)','Início do período de férias','Fim do período','Faltas sem motivo no período','Dias de férias (CLT, art. 130)'],[24,18,20,16,18,20],4)
for r in range(5,35):
    if r<7:
        for c,x in zip('ABC',[('Ana',3000,dt.date(2026,3,2)),('Bruno',2400,dt.date(2026,8,10))][r-5]): eq[f'{c}{r}']=x
    eq[f'D{r}']=f'=IF(C{r}="","",EDATE(C{r},12)-1)'
    eq[f'E{r}']=f'=IF(OR(A{r}="",C{r}=""),"",COUNTIFS(Faltas!$B$5:$B$304,A{r},Faltas!$D$5:$D$304,"Sem motivo",Faltas!$A$5:$A$304,">="&C{r},Faltas!$A$5:$A$304,"<="&D{r}))'
    eq[f'F{r}']=f'=IF(E{r}="","",IF(E{r}<=5,30,IF(E{r}<=14,24,IF(E{r}<=23,18,IF(E{r}<=32,12,0)))))'
    for c in 'ABC': eq[f'{c}{r}'].font=IN
    eq[f'B{r}'].number_format=M;eq[f'C{r}'].number_format=DT;eq[f'D{r}'].number_format=DT
fa=wb.create_sheet('Faltas')
cab(fa,'Faltas','Uma linha por dia de falta. O repouso entra uma vez por semana (segunda a domingo).',['Data','Nome','Motivo informado','Com ou sem motivo na lei','Comprovante guardado?','Semana (segunda)','Desconto do dia (R$)','Desconto do repouso (R$)','Total (R$)'],[13,20,28,18,16,16,16,18,14],4)
ex=[(dt.date(2026,12,12),'Bruno','Doença','Com motivo','Sim'),(dt.date(2026,12,19),'Ana','Não informou','Sem motivo','Não')]
for r in range(5,305):
    if r-5<len(ex):
        for c,x in zip('ABCDE',ex[r-5]): fa[f'{c}{r}']=x
    fa[f'F{r}']=f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'
    fa[f'G{r}']=f'=IF(D{r}="Sem motivo",ROUND(SUMIFS(Equipe!$B$5:$B$34,Equipe!$A$5:$A$34,B{r})/30,2),0)'
    fa[f'H{r}']=f'=IF(D{r}="Sem motivo",IF(COUNTIFS(B$5:B{r},B{r},D$5:D{r},"Sem motivo",F$5:F{r},F{r})=1,G{r},0),0)'
    fa[f'I{r}']=f'=G{r}+H{r}'
    for c in 'ABCDE': fa[f'{c}{r}'].font=IN
    for c in 'AF': fa[f'{c}{r}'].number_format=DT
    for c in 'GHI': fa[f'{c}{r}'].number_format=M
lista(fa,'D5:D304',['Com motivo','Sem motivo']);lista(fa,'E5:E304',['Sim','Não'])
lei=wb.create_sheet('O que conferir');lei.column_dimensions['A'].width=110
for i,t in enumerate(['Antes de descontar, confira:','Doença comprovada por atestado: não desconta (Lei 605/1949, art. 6º, § 1º).','Casamento: até 3 dias seguidos (CLT, art. 473, II).','Morte de cônjuge, pais, avós, filhos, netos ou irmãos: até 2 dias seguidos (CLT, art. 473, I).','Doação de sangue: 1 dia a cada 12 meses de trabalho (CLT, art. 473, IV).','Comparecer em juízo: pelo tempo necessário (CLT, art. 473, VIII).','Nascimento de filho: a regra da licença-paternidade muda em 01/01/2027. Confirme com o contador.','A lista do art. 473 é maior, e o acordo do sindicato pode dar mais dias.','Dias de férias por faltas sem motivo no período de 12 meses (CLT, art. 130): até 5 = 30; 6 a 14 = 24; 15 a 23 = 18; 24 a 32 = 12.','Desconto do dia e do repouso (Lei 605/1949, art. 6º): conta de salário ÷ 30. Confirme com o contador antes de fechar a folha.'],1): lei[f'A{i}']=t;lei[f'A{i}'].alignment=Alignment(wrap_text=True)
lei['A1'].font=BD
wb.save('materiais/planilha-faltas-da-equipe.xlsx')
# 3 fila
wb=Workbook();ws=wb.active;ws.title='Fila'
cab(ws,'Mentor · Planilha da fila do caixa — Clareza para decidir.','Preencha as células em azul com a sua hora de pico. Valores de exemplo.',['Conta','Hoje','Um cobra, outro embrulha','Com 2 caixas'],[46,18,24,18],4)
L=[('Clientes que chegam ao caixa por hora',(30,30,30)),('Minutos por atendimento no caixa',(3,2,3)),('Caixas abertos',(1,1,2)),('Duração do pico (horas)',(1,1,1))]
for r,(n,v) in enumerate(L,5):
    ws[f'A{r}']=n
    for c,x in zip('BCD',v): ws[f'{c}{r}']=x;ws[f'{c}{r}'].font=IN
for r,n in enumerate(['Clientes atendidos por hora','Pessoas na fila no fim do pico','Espera de quem chega por último (minutos)','Tempo máximo por atendimento para a fila não crescer (minutos)'],9):
    ws[f'A{r}']=n
    for c in 'BCD': ws[f'{c}{r}']={9:f'=60/{c}6*{c}7',10:f'=MAX(0,({c}5-{c}9)*{c}8)',11:f'={c}10/{c}9*60',12:f'=60*{c}7/{c}5'}[r];ws[f'{c}{r}'].font=BD;ws[f'{c}{r}'].number_format='0.0'
ws['A14']='Cronômetro: 5 atendimentos';ws['A14'].font=BD
for i,x in enumerate([3.5,2.5,3,2,4]): ws[f'A{15+i}']=f'Atendimento {i+1} (minutos)';ws[f'B{15+i}']=x;ws[f'B{15+i}'].font=IN
ws['A20']='Média: use na linha "Minutos por atendimento"';ws['B20']='=AVERAGE(B15:B19)';ws['B20'].font=BD
ws['A22']='A conta supõe que os clientes chegam no mesmo ritmo e ninguém desiste. Na loja, a fila varia.'
for r in range(5,23): ws[f'A{r}'].alignment=Alignment(wrap_text=r<22)
wb.save('materiais/planilha-fila-do-caixa.xlsx')
