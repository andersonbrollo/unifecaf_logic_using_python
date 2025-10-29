import os
from colorama import init, Fore 
from produtos import *

init (autoreset=True)
def limpar_tela():
    os.system('cls' if os.name == "nt" else 'clear')

# FUNCOES
def executar_sistema():
    continuar = True
    while continuar:
        limpar_tela()
        exibir_menu()
        opcao = input("Digite a opção desejada: ")        
        processar_opcao(opcao)
        if int(opcao)>0:
            pausar()
        else:
            continuar = False
    
    limpar_tela()
    print("programa encerrado")


def pausar():
    print("")
    input(f"{Fore.BLUE}Tecle algo para continuar")


def processar_opcao(opcao):
    if opcao =="1":
        inicializa_adicao()
    elif opcao =="2":
        atualizar()
    elif opcao =="3":
        excluir()
    elif opcao=="4":
        visualizar_estoque()
  
    
def inicializa_adicao():
    limpar_tela()
    print(f"{Fore.WHITE}Adicionando novo produto, digite")
    nome = input("Nome Produto : ").strip()
    marca = input("Marca: ").strip()
    quant_str = input("Quantidade inicial: ")

    try:
        quant = int(quant_str)
    except ValueError:
        print(f"\n{Fore.RED}Erro: A quantidade deve ser um número inteiro.")
        return
    
    if nome != "" and marca !="" and quant>0:
        print(registra_adicao(nome, marca, quant))
    else:
        print("Confira os dados corretamente")



def atualizar():
    limpar_tela()
    print(f"{Fore.WHITE}Atualizando quantidade do produto, digite")
    nome = input("Nome Produto : ").strip()
    marca = input("Marca: ").strip()
    print("Digite a quantidade para adiconar ou subtrair")
    quant_str = input("Use sinal de menos para subtrair: ")

    try:
        quant = int(quant_str)
    except ValueError:
        print(f"\n{Fore.RED}Erro: A quantidade deve ser um número inteiro.")
        return
    
    if nome != "" and marca !="" and quant!=0:
        print(registra_atualizacao(nome, marca, quant))
    else:
        print("Confira os dados corretamente")


def excluir():
    limpar_tela()
    print(f"{Fore.WHITE}Digite nome e marca para excluir")
    nome = input("Nome Produto : ").strip()
    marca = input("Marca: ").strip()

    if nome != "" and marca !="":
        print(registra_exclusao(nome, marca))
    else:
        print("Confira os dados corretamente")


def exibir_menu():
    print(f"{Fore.WHITE}  ESCOLHA UMA OPÇÃO")
    print(f"{Fore.GREEN}  1. Adicionar Produto")
    print(f"{Fore.GREEN}  2. Atualizar Quantidade")
    print(f"{Fore.GREEN}  3. Excluir Produto")
    print(f"{Fore.GREEN}  4. Visualizar Estoque")
    print(f"{Fore.GREEN}  0. Sair")
    
# EXECUÇÃO/SISTEMA RODANDO
executar_sistema()