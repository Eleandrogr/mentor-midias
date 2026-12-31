import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';PC='0.0%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
FONTE='Fonte: Ministério da Gestão e da Inovação em Serviços Públicos, Portaria MGI nº 10.334, de 28/12/2026 (DOU, 29/12/2026) — https://www.in.gov.br/web/dou/-/portaria-mgi-n-10.334-de-28-de-dezembro-de-2026-753080987'
# 1 calendário de feriados 2027 para a escala (carrossel FERIADOS)
wb=Workbook();ws=wb.active;ws.title='Feriados 2027'
ws['A1']='Mentor · Calendário de feriados de 2027 para a escala — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Os 10 feriados nacionais já estão preenchidos. Acrescente em azul os do seu estado e da sua cidade (linhas 20 a 27) e decida quem trabalha e quando sai a folga.'
cab(ws,4,['Data','Dia da semana','Feriado','Tipo','Abro? (sim/não)','Quem trabalha','Folga em','Ponte? (sim/não)','Observação'],[13,15,30,26,13,26,13,13,40])
L=[(1,1,'Confraternização Universal','feriado nacional'),(2,8,'Carnaval','ponto facultativo'),(2,9,'Carnaval','ponto facultativo'),(2,10,'Quarta-feira de Cinzas (até 14h)','ponto facultativo'),(3,26,'Paixão de Cristo','feriado nacional'),(4,21,'Tiradentes','feriado nacional'),(5,1,'Dia Mundial do Trabalho','feriado nacional'),(5,27,'Corpus Christi','ponto facultativo'),(9,7,'Independência do Brasil','feriado nacional'),(10,12,'Nossa Senhora Aparecida','feriado nacional'),(11,2,'Finados','feriado nacional'),(11,15,'Proclamação da República','feriado nacional'),(11,20,'Dia Nacional de Zumbi e da Consciência Negra','feriado nacional'),(12,25,'Natal','feriado nacional')]
for r,(m,d,n,t) in enumerate(L,5):
    ws.cell(r,1,dt.date(2027,m,d)).number_format='DD/MM/YYYY'
    ws.cell(r,2,f'=CHOOSE(WEEKDAY(A{r}),"domingo","segunda","terça","quarta","quinta","sexta","sábado")')
    ws.cell(r,3,n);ws.cell(r,4,t)
    for c in range(5,10): ws.cell(r,c).font=IN
ws['A19']='Do meu estado e da minha cidade:';ws['A19'].font=BD
for r in range(20,28):
    ws.cell(r,1).number_format='DD/MM/YYYY'
    ws.cell(r,2,f'=IF(A{r}="","",CHOOSE(WEEKDAY(A{r}),"domingo","segunda","terça","quarta","quinta","sexta","sábado"))')
    for c in (1,3,4,5,6,7,8,9): ws.cell(r,c).font=IN
R=[('Feriados nacionais','=COUNTIF(D5:D18,"feriado nacional")'),('Nacionais em dia útil (segunda a sexta)','=SUMPRODUCT((D5:D18="feriado nacional")*(WEEKDAY(A5:A18,2)<6))'),('Nacionais no sábado','=SUMPRODUCT((D5:D18="feriado nacional")*(WEEKDAY(A5:A18,2)=6))'),('Nacionais na terça (ponte na segunda?)','=SUMPRODUCT((D5:D18="feriado nacional")*(WEEKDAY(A5:A18,2)=2))'),('Feriados que eu acrescentei','=COUNTA(C20:C27)')]
for r,(a,f) in enumerate(R,29): ws[f'A{r}']=a;ws[f'C{r}']=f;ws[f'A{r}'].font=BD
ws['A35']='Ponto facultativo vale para o serviço público federal: não é feriado nacional. Confira se seu estado ou sua cidade decretou feriado no Carnaval.'
ws['A36']='Quem trabalha em feriado: confira com o contador a convenção coletiva da sua categoria (abertura, pagamento e folga).'
ws['A37']=FONTE
wb.save('materiais/planilha-feriados-2027.xlsx')
# 2 painel de segunda-feira (story SEGUNDA)
wb=Workbook();ws=wb.active;ws.title='Painel de segunda'
ws['A1']='Mentor · Painel de segunda-feira: 5 números da semana — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Toda segunda, no mesmo horário, preencha a linha da semana em azul. A planilha calcula a variação e os alertas. Valores da 1ª linha são exemplo: troque pelos seus.'
cab(ws,4,['Segunda-feira','1. Saldo no caixa e banco (R$)','2. Vendas da semana passada (R$)','3. Contas que vencem em 7 dias (R$)','4. A receber em atraso (R$)','5. Itens sem estoque (qtd)','Vendas × semana anterior','Caixa cobre as contas da semana?'],[15,20,20,20,20,16,18,22])
seg=dt.date(2027,1,4)
for i in range(26):
    r=5+i;ws.cell(r,1,seg+dt.timedelta(weeks=i)).number_format='DD/MM/YYYY'
    for c in range(2,7): ws.cell(r,c).font=IN;ws.cell(r,c).number_format=M if c<6 else '0'
    ws.cell(r,7,'' if i==0 else f'=IF(OR(C{r}="",C{r-1}="",C{r-1}=0),"",C{r}/C{r-1}-1)').number_format=PC
    ws.cell(r,8,f'=IF(OR(B{r}="",D{r}=""),"",IF(B{r}>=D{r},"sim","NÃO: ver antes de pagar"))')
for c,v in zip(range(2,7),(18500,9200,7400,1300,4)): ws.cell(5,c,v)
ws['A33']='Como usar: 5 minutos, sempre no mesmo dia. Se a coluna H disser NÃO, decida esta semana o que pagar primeiro e quem cobrar.'
ws['A34']='Ferramenta de organização, sem dado de fonte externa. Valores da 1ª linha são exemplo.'
wb.save('materiais/planilha-painel-da-segunda.xlsx')
# 3 vendas por hora (reel HORA)
wb=Workbook();ws=wb.active;ws.title='Vendas por hora'
ws['A1']='Mentor · Planilha de vendas por hora — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul as vendas de cada hora (some as de dezembro ou de um dia típico) e quantas pessoas atendem nessa hora. A planilha mostra a venda por pessoa e a hora mais fraca. Valores de exemplo: troque pelos seus.'
cab(ws,4,['Hora','Vendas (R$)','Nº de vendas','Pessoas atendendo','Venda por pessoa (R$)','Ticket médio (R$)','% do dia'],[14,16,14,16,20,16,12])
ex={8:180,9:420,10:650,11:820,12:540,13:610,14:780,15:930,16:1050,17:880}
for i,h in enumerate(range(7,22)):
    r=5+i;ws.cell(r,1,f'{h}h às {h+1}h')
    if h in ex: ws.cell(r,2,ex[h]);ws.cell(r,3,max(1,ex[h]//60));ws.cell(r,4,3)
    for c in (2,3,4): ws.cell(r,c).font=IN
    ws.cell(r,2).number_format=M
    ws.cell(r,5,f'=IF(OR(B{r}="",D{r}="",D{r}=0),"",B{r}/D{r})').number_format=M
    ws.cell(r,6,f'=IF(OR(B{r}="",C{r}="",C{r}=0),"",B{r}/C{r})').number_format=M
    ws.cell(r,7,f'=IF(B{r}="","",B{r}/SUM($B$5:$B$19))').number_format=PC
R=[('Total do dia','=SUM(B5:B19)',M),('Hora que menos vende','=INDEX(A5:A19,MATCH(MIN(B5:B19),B5:B19,0))',None),('Venda por pessoa na hora mais fraca','=MIN(E5:E19)',M),('Venda por pessoa na hora mais forte','=MAX(E5:E19)',M)]
for r,(a,f,n) in enumerate(R,21):
    ws[f'A{r}']=a;ws[f'E{r}']=f;ws[f'A{r}'].font=BD
    if n: ws[f'E{r}'].number_format=n
ws['A26']='Exemplo do post: 8h às 9h, R$ 180 com 3 pessoas = R$ 60 por pessoa; 16h às 17h, R$ 1.050 com 3 pessoas = R$ 350 por pessoa.'
ws['A27']='Na prática: mude a escala (entrada, almoço, folga) para ter mais gente onde a venda está. Não corte o atendimento da hora fraca sem olhar 4 semanas.'
wb.save('materiais/planilha-vendas-por-hora.xlsx')
print('ok')
