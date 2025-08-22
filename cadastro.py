from colorama import init, Fore, Style

# Inicializa o colorama
init(autoreset=True)

def mostrar_menu():
    print(Fore.CYAN + "="*50)
    print(Fore.YELLOW + "         SISTEMA DE CADASTRO         ")
    print(Fore.CYAN + "="*50)
    print(Fore.GREEN + "1 - Cadastrar pessoa")
    print("2 - Listar cadastros")
    print("3 - Buscar cadastro")
    print("4 - Excluir cadastro")
    print("0 - Sair")
    print(Fore.CYAN + "-"*50)

def cadastrar(cadastros):
    print(Fore.MAGENTA + "\n--- Cadastrar Pessoa ---")
    nome = input("Nome: ")
    idade = input("Idade: ")
    email = input("Email: ")
    
    for pessoa in cadastros:
        if pessoa["nome"].lower() == nome.lower():
            print(Fore.RED + "Erro: pessoa já cadastrada!\n")
            return
    
    cadastros.append({"nome": nome, "idade": idade, "email": email})
    print(Fore.CYAN + f"{nome} cadastrado(a) com sucesso!\n")

def listar(cadastros):
    print(Fore.MAGENTA + "\n--- Lista de Cadastros ---")
    if not cadastros:
        print(Fore.RED + "Nenhum cadastro encontrado.\n")
        return
    for i, pessoa in enumerate(cadastros, 1):
        print(Fore.YELLOW + f"{i}. Nome: {pessoa['nome']}, Idade: {pessoa['idade']}, Email: {pessoa['email']}")
    print(Fore.MAGENTA + "-"*30 + "\n")

def buscar(cadastros):
    nome = input(Fore.MAGENTA + "Digite o nome para buscar: ")
    encontrados = [p for p in cadastros if nome.lower() in p["nome"].lower()]
    print(Fore.MAGENTA + "\n--- Resultados da Busca ---")
    if not encontrados:
        print(Fore.RED + "Nenhum cadastro encontrado com esse nome.\n")
        return
    for pessoa in encontrados:
        print(Fore.YELLOW + f"Nome: {pessoa['nome']}, Idade: {pessoa['idade']}, Email: {pessoa['email']}")
    print(Fore.MAGENTA + "-"*30 + "\n")

def excluir(cadastros):
    nome = input(Fore.MAGENTA + "Digite o nome para excluir: ")
    for pessoa in cadastros:
        if pessoa["nome"].lower() == nome.lower():
            cadastros.remove(pessoa)
            print(Fore.CYAN + f"{nome} excluído(a) com sucesso!\n")
            return
    print(Fore.RED + "Pessoa não encontrada.\n")

def main():
    cadastros = []
    while True:
        mostrar_menu()
        escolha = input(Fore.MAGENTA + "Escolha uma opção: ")
        
        if escolha == "0":
            print(Fore.CYAN + "\nSaindo do sistema... Até logo!")
            break
        elif escolha == "1":
            cadastrar(cadastros)
        elif escolha == "2":
            listar(cadastros)
        elif escolha == "3":
            buscar(cadastros)
        elif escolha == "4":
            excluir(cadastros)
        else:
            print(Fore.RED + "Opção inválida! Tente novamente.\n")

if __name__ == "__main__":
    main()
