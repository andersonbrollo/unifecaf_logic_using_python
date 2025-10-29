import json

def ler_produtos():
    produtos = []
    with open("produtos.json", "r") as f:
        produtos = json.load(f)

    return produtos



def registra_adicao(nome, marca, quant):
    produtos_list = ler_produtos()
    existe=False

    for p in produtos_list:
        if p["nome"].lower()==nome.lower() and p["marca"].lower()==marca.lower():
           p["quant"] += quant
           existe=True  

    if not existe:
        um_produto = {"nome": nome, "quant": quant, "marca": marca}
        produtos_list.append(um_produto)


    salvar_produtos(produtos_list)

    if existe:
        return f"\nProduto {nome} ({marca}) encontrado! Quantidade ATUALIZADA para {p['quant']}."
    else:
        return f"\nProduto {nome} ({marca}) adicionado com sucesso! Quantidade inicial: {quant}."



def registra_atualizacao(nome, marca, quant):
    produtos_list = ler_produtos()
    existe=False

    new_quant =0
    for p in produtos_list:
        if p["nome"].lower()==nome.lower() and p["marca"].lower()==marca.lower():         
           p["quant"] += quant
           new_quant = p["quant"]
           existe=True  

    if not existe:
        return f"\nProduto {nome} ({marca}) NÃO encontrado!"
    else:
        salvar_produtos(produtos_list)
        return f"\nProduto {nome} ({marca}) Quantidade ATUALIZADA para {new_quant}."



def registra_exclusao(nome, marca):
    produtos_list = ler_produtos()
    for p in produtos_list:
        if p["nome"].lower()==nome.lower() and p["marca"].lower()==marca.lower():
           produtos_list.remove(p)
           salvar_produtos(produtos_list)
           return f"\nProduto {nome} ({marca}) Excluido com sucesso!"

    return f"\nProduto {nome} ({marca}) NÃO encontrado!"



def visualizar_estoque():
    LARGURA_NOME = 20
    LARGURA_QTD = 10
    LARGURA_MARCA = 15

    titulo_nome = "Nome"
    titulo_qtd = "Quantidade"
    titulo_marca = "Marca"

    separador = "-" * (LARGURA_NOME + LARGURA_QTD + LARGURA_MARCA + 2) # +2 para os espaços

    produtos = ler_produtos()
    cabecalho = f"{titulo_nome:<{LARGURA_NOME}} {titulo_qtd:<{LARGURA_QTD}} {titulo_marca:<{LARGURA_MARCA}}"
    print(cabecalho)
    print(separador)

    for produto in produtos:
        print(f"{produto['nome']:<{LARGURA_NOME}} {produto['quant']:<{LARGURA_QTD}} {produto['marca']:<{LARGURA_MARCA}}")




def salvar_produtos(produtos_list):
    with open("produtos.json", "w", encoding="utf-8") as f:
        json.dump(produtos_list,f, indent=4)
