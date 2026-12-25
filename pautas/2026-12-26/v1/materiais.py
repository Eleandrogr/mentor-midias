import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy'
def cab(ws,tit,sub,hs,larg,r):
    ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,2)
# 1 contas de janeiro (story CONTAS)
wb=Workbook();ws=wb.active;ws.title='Contas de janeiro'
ws['A1']='Mentor · Planilha das contas de janeiro de 2027 — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. Linhas de exemplo: apague e use as suas. O saldo mostra se o caixa cobre cada conta na data.'
ws['A3']='Caixa disponível em 01/01/2027 (R$)';ws['D3']=5000;ws['D3'].font=IN;ws['D3'].number_format=M
hs=['Vencimento','Conta','Valor a pagar (R$)','Entradas previstas até o dia (R$)','Saldo depois de pagar (R$)','Situação']
for i,(h,w) in enumerate(zip(hs,[14,30,18,22,20,46]),1):
    c=ws.cell(5,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=w
ws.row_dimensions[5].height=48;ws.freeze_panes='A6'
ex=[(dt.date(2027,1,5),'Aluguel',3000,4000),(dt.date(2027,1,10),'Fornecedor do Natal',8000,6000),(dt.date(2027,1,15),'Cartão da empresa',2500,5000)]
for r in range(6,56):
    if r-6<len(ex):
        for c,x in zip('ABCD',ex[r-6]): ws[f'{c}{r}']=x
    ws[f'E{r}']=f'=IF(C{r}="","",$D$3+SUM($D$6:D{r})-SUM($C$6:C{r}))'
    ws[f'F{r}']=f'=IF(C{r}="","",IF(E{r}>=0,"Caixa cobre","Falta "&TEXT(-E{r},"#.##0")&": negocie a data ou separe antes"))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'A{r}'].number_format=DT
    for c in 'CDE': ws[f'{c}{r}'].number_format=M
ws['A57']='Total de janeiro';ws['A57'].font=BD;ws['C57']='=SUM(C6:C56)';ws['C57'].number_format=M;ws['C57'].font=BD
ws['A59']='Exemplo: aluguel 3.000 + fornecedor 8.000 + cartão 2.500 = 13.500 a pagar em janeiro.'
ws['A60']='Na prática: liste hoje toda conta de janeiro, marque o dia de cada uma e compare com o que entra no caixa até aquele dia.'
wb.save('materiais/planilha-contas-de-janeiro.xlsx')
# 2 política de troca (carrossel TROCA)
wb=Workbook();ws=wb.active;ws.title='Politica de troca'
ws['A1']='Mentor · Modelo da política de troca da loja — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. O texto pronto (linha 12) monta sozinho: copie para a placa do caixa e para o cupom.'
ws.column_dimensions['A'].width=34;ws.column_dimensions['B'].width=70
campos=[('Nome da loja','Loja Exemplo'),('Prazo para troca (dias corridos)',30),('Condição','com etiqueta e o cupom fiscal'),('Como troco','por outro tamanho, cor ou vale-troca'),('O que não troco','peças ajustadas ou de uso íntimo'),('Onde a regra fica escrita','placa no caixa e no cupom')]
for r,(a,v) in enumerate(campos,4):
    ws[f'A{r}']=a;ws[f'B{r}']=v;ws[f'B{r}'].font=IN
ws['A12']='Texto pronto';ws['A12'].font=BD
ws['B12']='=B4&": trocamos produtos sem defeito em até "&B5&" dias da compra, "&B6&", "&B7&". Não trocamos "&B8&". Produto com defeito segue o Código de Defesa do Consumidor."'
ws['B12'].alignment=Alignment(wrap_text=True);ws.row_dimensions[12].height=90
ws['A14']='Lembretes'
for i,t in enumerate(['Compra na loja física, sem defeito: a lei não obriga a troca; vale o que a loja prometeu (CDC, art. 30).','Compra pela internet ou telefone: o cliente pode desistir em 7 dias (CDC, art. 49).','Produto com defeito: a regra é outra; confira os prazos com o contador ou o advogado.','Fonte: https://www.planalto.gov.br/CCIVIL_03/leis/L8078compilado.htm','Material informativo. Confirme o seu caso com um advogado.'],15): ws[f'A{i}']=t
w=wb.create_sheet('Registro de trocas')
cab(w,'Registro de trocas','Uma linha por troca. O prazo é calculado pela data da compra e pelo prazo da sua política.',['Data da compra','Data da troca','Produto que voltou','Produto que saiu','Dias desde a compra','Dentro do prazo?'],[14,14,30,30,16,20],4)
for r in range(5,105):
    w[f'E{r}']=f'=IF(OR(A{r}="",B{r}=""),"",B{r}-A{r})'
    w[f'F{r}']=f'=IF(E{r}="","",IF(E{r}<=\'Politica de troca\'!$B$5,"Sim","Fora do prazo"))'
    for c in 'ABCD': w[f'{c}{r}'].font=IN
    for c in 'AB': w[f'{c}{r}'].number_format=DT
w['A5']=dt.date(2026,12,20);w['B5']=dt.date(2026,12,26);w['C5']='Camisa M (exemplo)';w['D5']='Camisa G (exemplo)'
wb.save('materiais/planilha-politica-de-troca.xlsx')
# 3 férias coletivas (reel FÉRIAS)
wb=Workbook();ws=wb.active;ws.title='Datas'
ws['A1']='Mentor · Planilha e modelo do aviso de férias coletivas — Clareza para decidir.';ws['A1'].font=Font(bold=True,size=13)
ws['A2']='Preencha em azul. Aviso com no mínimo 15 dias de antecedência; cada período com no mínimo 10 dias corridos (CLT, art. 139).'
ws.column_dimensions['A'].width=44;ws.column_dimensions['B'].width=40
lin=[('Nome da empresa','Loja Exemplo',None,1),('Setor ou equipe','todos os empregados',None,1),('Primeiro dia de férias',dt.date(2027,1,11),DT,1),('Dias corridos de férias',10,'0',1),('Hoje',dt.date(2026,12,26),DT,1),
     ('Último dia de férias','=B6+B7-1',DT,0),('Volta ao trabalho','=B6+B7',DT,0),('Aviso até (15 dias antes)','=B6-15',DT,0),
     ('Período válido? (mínimo 10 dias)','=IF(B7>=10,"Sim","Não: mínimo de 10 dias corridos")',None,0),
     ('Dá tempo de avisar?','=IF(B8<=B11,"Sim: avise até "&TEXT(B11,"dd/mm/yyyy"),"Não: o prazo de aviso já passou. Escolha outra data.")',None,0)]
for r,(a,v,fm,inp) in enumerate(lin,4):
    ws[f'A{r}']=a;ws[f'B{r}']=v
    if fm: ws[f'B{r}'].number_format=fm
    ws[f'B{r}'].font=IN if inp else BD
ws['A15']='ME ou EPP: dispensada de comunicar o Ministério do Trabalho (Lei Complementar 123/2006, art. 51, V). Confirme com o contador o aviso ao sindicato e à equipe.'
ws['A16']='Fontes: https://www.gov.br/pt-br/servicos/comunicar-ferias-coletivas · https://www.legjur.com/legislacao/art/lec_00001232006-51'
m=wb.create_sheet('Modelo do aviso');m.column_dimensions['A'].width=110
m['A1']='AVISO DE FÉRIAS COLETIVAS';m['A1'].font=Font(bold=True,size=14)
m['A3']='=Datas!B4&" comunica que "&Datas!B5&" terão férias coletivas de "&TEXT(Datas!B6,"dd/mm/yyyy")&" a "&TEXT(Datas!B9,"dd/mm/yyyy")&", com retorno em "&TEXT(Datas!B10,"dd/mm/yyyy")&"."'
m['A5']='O pagamento das férias e do terço constitucional será feito conforme a lei. Dúvidas: fale com a gerência.'
m['A7']='="Local e data: ____________________, "&TEXT(Datas!B8,"dd/mm/yyyy")'
m['A9']='Afixe no local de trabalho e envie cópia ao sindicato da categoria com 15 dias de antecedência (CLT, art. 139, § 3º).'
for c in ('A3','A5','A7','A9'): m[c].alignment=Alignment(wrap_text=True)
wb.save('materiais/planilha-ferias-coletivas.xlsx')
