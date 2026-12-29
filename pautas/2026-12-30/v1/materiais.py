from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';PC='0.0%'
def cab(ws,r,hs,larg):
    for i,(h,w) in enumerate(zip(hs,larg),1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,1)
def tit(ws,a,b):
    ws['A1']=a;ws['A1'].font=Font(bold=True,size=13);ws['A2']=b

# 1 foto de 31/12 (story SALDO)
wb=Workbook();ws=wb.active;ws.title='Foto de 31-12'
tit(ws,'Mentor · Planilha da foto de 31/12 — Clareza para decidir.','Preencha em azul no dia 31, depois do último movimento. Linhas de exemplo: troque pelos seus valores.')
cab(ws,4,['Onde está o dinheiro','Tipo','Valor em 31/12 (R$)','Observação'],[34,18,20,40])
L=[('Banco 1 (conta da empresa)','Tenho',8000),('Banco 2','Tenho',400),('Dinheiro no caixa','Tenho',600),('Cartão a receber (maquininha)','A receber',3200),('Clientes a prazo / fiado','A receber',2000),('Fornecedores','A pagar',6500),('Impostos de janeiro','A pagar',1800),('Salários e encargos de janeiro','A pagar',1500)]
N=34
for r in range(5,N+1):
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'C{r}'].number_format=M
for r,(a,b,c) in enumerate(L,5): ws[f'A{r}']=a;ws[f'B{r}']=b;ws[f'C{r}']=c
ws['F4']='Tipos aceitos: Tenho, A receber, A pagar'
s=wb.create_sheet('Resumo');s.column_dimensions['A'].width=44;s.column_dimensions['B'].width=20
s['A1']='Resumo da foto de 31/12';s['A1'].font=BD
R="'Foto de 31-12'"
for i,(a,f) in enumerate([('Tenho hoje (bancos e caixa)',f'=SUMIF({R}!B5:B{N},"Tenho",{R}!C5:C{N})'),('A receber',f'=SUMIF({R}!B5:B{N},"A receber",{R}!C5:C{N})'),('A pagar',f'=SUMIF({R}!B5:B{N},"A pagar",{R}!C5:C{N})'),('Posição em 31/12 (tenho + a receber − a pagar)','=B3+B4-B5')],3):
    s[f'A{i}']=a;s[f'B{i}']=f;s[f'B{i}'].number_format=M
s['A6'].font=BD;s['B6'].font=BD
s['A8']='Na prática: 1) anote o saldo de cada banco e do caixa; 2) some o que recebe e o que paga; 3) guarde esta foto: é o ponto de partida de 2027.'
wb.save('materiais/planilha-foto-31-12.xlsx')
# 2 desconto do vale-transporte (carrossel VALE)
wb=Workbook();ws=wb.active;ws.title='Vale-transporte'
tit(ws,'Mentor · Planilha do desconto do vale-transporte — Clareza para decidir.','Preencha em azul. Uma linha por funcionário. O desconto é de até 6% do salário básico; a empresa paga o que passar disso. Linhas 5 a 7 são exemplo.')
cab(ws,4,['Funcionário','Salário básico (R$)','Valor da passagem (R$)','Passagens por dia','Dias de trabalho no mês','Vale do mês (R$)','6% do salário (R$)','Desconto do funcionário (R$)','A empresa paga (R$)'],[24,16,14,12,14,16,16,18,18])
N=104
for r in range(5,N+1):
    ws[f'F{r}']=f'=IF(OR(C{r}="",D{r}="",E{r}=""),"",C{r}*D{r}*E{r})'
    ws[f'G{r}']=f'=IF(B{r}="","",ROUND(B{r}*0.06,2))'
    ws[f'H{r}']=f'=IF(OR(F{r}="",G{r}=""),"",MIN(F{r},G{r}))'
    ws[f'I{r}']=f'=IF(OR(F{r}="",H{r}=""),"",F{r}-H{r})'
    for c in 'ABCDE': ws[f'{c}{r}'].font=IN
    for c in 'BCFGHI': ws[f'{c}{r}'].number_format=M
for r,(a,b,c,d,e) in enumerate([('Exemplo 1 (salário mínimo 2027)',1743,5,2,22),('Exemplo 2',2400,5,2,22),('Exemplo 3 (mora perto)',1743,4.5,2,10)],5):
    ws[f'A{r}']=a;ws[f'B{r}']=b;ws[f'C{r}']=c;ws[f'D{r}']=d;ws[f'E{r}']=e
ws[f'A{N+2}']='Exemplo do post (linha 5): salário de R$ 1.743, vale de R$ 220 no mês. Desconto de 6% = R$ 104,58; a empresa paga R$ 115,42. Em 2026, com o mínimo de R$ 1.621, o desconto era R$ 97,26.'
ws[f'A{N+3}']='Salário básico: sem horas extras nem adicionais. Se o vale custar menos que 6%, o desconto é só o valor do vale (linha 7). Confira com o contador e com a convenção coletiva.'
ws[f'A{N+4}']='Fontes: Lei 7.418/1985, art. 4º, parágrafo único · Decreto 10.854/2021, arts. 114 a 116 · Decreto 13.219/2026 (salário mínimo de R$ 1.743 em 2027).'
wb.save('materiais/planilha-desconto-vale-transporte.xlsx')
# 3 produto duplicado no cadastro (reel CADASTRO)
wb=Workbook();ws=wb.active;ws.title='Cadastro'
tit(ws,'Mentor · Planilha para achar produto duplicado — Clareza para decidir.','Cole em azul a lista de produtos do seu sistema (código, nome e saldo). A planilha limpa o nome e marca os parecidos. Linhas 5 a 8 são exemplo.')
cab(ws,4,['Código','Nome no cadastro','Saldo no sistema (un.)','Nome limpo (automático)','Quantas vezes aparece','Aviso'],[12,34,16,34,14,46])
N=1004
for r in range(5,N+1):
    ws[f'D{r}']=f'=IF(B{r}="","",SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(UPPER(TRIM(B{r}))," ",""),".",""),"-",""),"AZUL","AZ"))'
    ws[f'E{r}']=f'=IF(D{r}="","",COUNTIF($D$5:$D${N},D{r}))'
    ws[f'F{r}']=f'=IF(E{r}="","",IF(E{r}>1,"Possível duplicado: junte em um código só e some os saldos",IF(AND(C{r}<>"",C{r}<0),"Saldo negativo: confira se há outro cadastro do mesmo produto","")))'
    for c in 'ABC': ws[f'{c}{r}'].font=IN
for r,(a,b,c) in enumerate([('1021','Caneta azul cx 50',-12),('3307','CANETA AZ. CX50',12),('1040','Caderno 96 folhas',30),('2210','Caderno 96 folhas',4)],5):
    ws[f'A{r}']=a;ws[f'B{r}']=b;ws[f'C{r}']=c
ws['H4']='A limpeza tira espaços, pontos e hífens, junta maiúsculas e minúsculas e troca AZUL por AZ. Nomes muito diferentes não aparecem: confira também pelo código de barras.'
ws['H6']='Na prática: 1) busque nomes parecidos; 2) junte tudo em um código só; 3) produto novo só com código de barras.'
wb.save('materiais/planilha-produto-duplicado.xlsx')
print('ok')
