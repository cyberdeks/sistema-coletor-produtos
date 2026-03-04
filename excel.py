from openpyxl import Workbook

def salvar_em_excel(lista_produtos):

    wb = Workbook()
    ws = wb.active
    ws.title = "Produtos"

    ws.append(["Nome do Produto", "Preço"])

    for nome, preco in lista_produtos:
        ws.append([nome, preco])

    wb.save("produtos.xlsx")