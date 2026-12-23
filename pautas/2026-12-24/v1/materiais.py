import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
H=PatternFill('solid',fgColor='0984E3');W=Font(bold=True,color='FFFFFF');IN=Font(color='0984E3');BD=Font(bold=True);M='R$ #,##0.00';DT='dd/mm/yyyy'
def cab(ws,tit,sub,hs,larg,r):
    ws['A1']=tit;ws['A1'].font=Font(bold=True,size=13);ws['A2']=sub
    for i,h in enumerate(hs,1):
        c=ws.cell(r,i,h);c.fill=H;c.font=W;c.alignment=Alignment(wrap_text=True,vertical='center');ws.column_dimensions[c.column_letter].width=larg[i-1]
    ws.row_dimensions[r].height=48;ws.freeze_panes=ws.cell(r+1,2)
# 1 campeões do Natal (story TOP5)
wb=Workbook();ws=wb.active;ws.title='Campeoes'
cab(ws,'Mentor · Planilha dos campeões do Natal — Clareza para decidir.','Uma linha por produto. Preencha em azul. Linhas de exemplo: apague e use as suas. Data em que acabou: deixe em branco se não acabou.',['Produto','Quantidade vendida no Natal','Valor vendido (R$)','Data em que acabou','Dias sem o produto até 24/12','Participação no valor vendido','Posição','Para a compra de 2027'],[24,16,16,16,16,16,10,40],4)
ex=[('Pisca-pisca',120,3600,dt.date(2026,12,20)),('Panetone',80,3200,dt.date(2026,12,22)),('Papel de presente',60,600,None)]
for r in range(5,105):
    if r-5<len(ex):
        a,q,v,d=ex[r-5];ws[f'A{r}']=a;ws[f'B{r}']=q;ws[f'C{r}']=v
        if d: ws[f'D{r}']=d
    ws[f'E{r}']=f'=IF(D{r}="","",MAX(0,DATE(2026,12,24)-D{r}))'
    ws[f'F{r}']=f'=IF(C{r}="","",C{r}/SUM($C$5:$C$104))'
    ws[f'G{r}']=f'=IF(C{r}="","",RANK(C{r},$C$5:$C$104))'
    ws[f'H{r}']=f'=IF(A{r}="","",IF(D{r}="","Não acabou: repetir a quantidade ou comprar menos",IF(E{r}>=3,"Acabou "&E{r}&" dias antes do dia 24: comprar mais e mais cedo","Acabou perto do dia 24: comprar um pouco mais")))'
    for c in 'ABCD': ws[f'{c}{r}'].font=IN
    ws[f'C{r}'].number_format=M;ws[f'D{r}'].number_format=DT;ws[f'F{r}'].number_format='0.0%'
w=wb.create_sheet('Resumo');w.column_dimensions['A'].width=46;w.column_dimensions['B'].width=18
w['A1']='Resumo do Natal';w['A1'].font=BD
for r,(a,f,fm) in enumerate([('Produtos cadastrados','=COUNTA(Campeoes!A5:A104)','0'),('Acabaram antes do dia 24','=COUNTIF(Campeoes!D5:D104,"<"&DATE(2026,12,24))','0'),('Valor vendido (R$)','=SUM(Campeoes!C5:C104)',M),('Participação dos 5 primeiros','=IFERROR(SUMPRODUCT((Campeoes!G5:G104<=5)*(Campeoes!G5:G104<>"")*Campeoes!C5:C104)/SUM(Campeoes!C5:C104),0)','0.0%')],3):
    w[f'A{r}']=a;w[f'B{r}']=f;w[f'B{r}'].number_format=fm
w['A9']='Na prática: anote hoje os 5 que mais venderam e o dia em que cada um acabou. Em 2027, compre mais desses e antes.'
w['A10']='Produtos e valores de exemplo: use os da sua loja.'
wb.save('materiais/planilha-campeoes-do-natal.xlsx')
# 2 prazos do fornecedor (carrossel DEFEITO)
wb=Workbook();ws=wb.active;ws.title='Defeitos'
cab(ws,'Mentor · Planilha dos prazos para reclamar do fornecedor — Clareza para decidir.','Uma linha por mercadoria com defeito. Preencha em azul. Código Civil, art. 445: bem móvel, 30 dias da entrega; se o defeito só pode ser visto depois, 30 dias da descoberta, até 180 dias da entrega. Linhas de exemplo.',['Fornecedor','Mercadoria','Nota fiscal','Data da entrega','Data em que descobri','Tem garantia no contrato? (sim/não)','Prazo pela entrega','Prazo pela descoberta (defeito que só aparece depois)','Avisei por escrito em','Situação'],[18,22,12,14,14,16,16,22,16,44],4)
ex=[('Fornecedor 1','Pisca-pisca 20 m','123',dt.date(2026,12,5),dt.date(2026,12,23),'não',None),('Fornecedor 2','Bolas de Natal','456',dt.date(2026,12,10),dt.date(2026,12,22),'sim',None)]
for r in range(5,105):
    if r-5<len(ex):
        for c,x in zip('ABCDEFI',ex[r-5]):
            if x is not None: ws[f'{c}{r}']=x
    ws[f'G{r}']=f'=IF(D{r}="","",D{r}+30)'
    ws[f'H{r}']=f'=IF(OR(D{r}="",E{r}=""),"",MIN(E{r}+30,D{r}+180))'
    ws[f'J{r}']=f'=IF(A{r}="","",IF(I{r}<>"","Avisado: guarde a resposta do fornecedor",IF(LOWER(F{r})="sim","Garantia no contrato: avise em até 30 dias da descoberta ("&TEXT(E{r}+30,"dd/mm/yyyy")&")",IF(TODAY()<=G{r},"Dentro dos 30 dias da entrega: avise por escrito hoje","Passou de 30 dias da entrega: se o defeito só aparecia depois, veja a coluna H e fale com o advogado"))))'
    for c in 'ABCDEFI': ws[f'{c}{r}'].font=IN
    for c in 'DEGHI': ws[f'{c}{r}'].number_format=DT
w=wb.create_sheet('Como usar');w.column_dimensions['A'].width=110
for i,t in enumerate(['Compra entre empresas: vale o Código Civil (arts. 441 a 446).','Defeito escondido que torna a mercadoria imprópria ou diminui o valor: posso devolver (desfazer a compra) ou ficar com ela e pedir desconto (arts. 441 e 442).','Prazo para bem móvel: 30 dias da entrega efetiva (art. 445, caput).','Se o defeito, por natureza, só puder ser visto mais tarde: o prazo conta da descoberta, até no máximo 180 dias (art. 445, § 1º).','Com cláusula de garantia no contrato, esses prazos não correm, mas preciso avisar o fornecedor em até 30 dias depois de descobrir o defeito (art. 446).','Na prática: separe e fotografe, ache a data de entrega na nota, avise por escrito e guarde a resposta.','Fonte: https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm','Material informativo. Confirme o seu caso com o advogado.'],1): w[f'A{i}']=t
wb.save('materiais/planilha-prazos-do-fornecedor.xlsx')
# 3 sobra do Natal (reel ENFEITE)
wb=Workbook();ws=wb.active;ws.title='Sobra'
cab(ws,'Mentor · Planilha da sobra do Natal: vendo com desconto ou guardo? — Clareza para decidir.','Uma linha por produto que só vende no Natal. Preencha em azul: quantidade, custo, preço e desconto. Valores de exemplo: use os da sua loja.',['Produto','Quantidade que sobrou','Custo unitário (R$)','Preço cheio (R$)','Desconto (%)','Preço com desconto (R$)','Dinheiro parado se guardar (R$)','Recebo se vender tudo (R$)','Acima do custo (R$)','Desconto máximo sem perder (%)','Situação'],[22,14,14,14,12,16,18,18,16,18,36],4)
ex=[('Enfeite de Natal',40,25,50,0.30)]
for r in range(5,105):
    if r-5<len(ex):
        for c,x in zip('ABCDE',ex[r-5]): ws[f'{c}{r}']=x
    ws[f'F{r}']=f'=IF(D{r}="","",ROUND(D{r}*(1-E{r}),2))'
    ws[f'G{r}']=f'=IF(OR(B{r}="",C{r}=""),"",B{r}*C{r})'
    ws[f'H{r}']=f'=IF(OR(B{r}="",F{r}=""),"",B{r}*F{r})'
    ws[f'I{r}']=f'=IF(OR(H{r}="",G{r}=""),"",H{r}-G{r})'
    ws[f'J{r}']=f'=IF(OR(C{r}="",D{r}=""),"",1-C{r}/D{r})'
    ws[f'K{r}']=f'=IF(I{r}="","",IF(I{r}>=0,"Desconto acima do custo: pode vender","Abaixo do custo: reduza o desconto"))'
    for c in 'ABCDE': ws[f'{c}{r}'].font=IN
    for c in 'CDFGHI': ws[f'{c}{r}'].number_format=M
    ws[f'E{r}'].number_format='0%';ws[f'J{r}'].number_format='0%'
ws['A106']='Total';ws['A106'].font=BD
for c in 'GHI': ws[f'{c}106']=f'=SUM({c}5:{c}105)';ws[f'{c}106'].number_format=M;ws[f'{c}106'].font=BD
for i,t in enumerate(['Exemplo: 40 enfeites a R$ 25 = R$ 1.000 parados. Com 30% de desconto sobre R$ 50, cada um sai a R$ 35: recebo R$ 1.400, R$ 400 acima do custo.','Na prática, no dia 26: separe o que só vende no Natal, dê desconto sem passar do custo e, em 10/01, conte e guarde o que sobrou.'],108): ws[f'A{i}']=t
wb.save('materiais/planilha-sobra-do-natal.xlsx')
