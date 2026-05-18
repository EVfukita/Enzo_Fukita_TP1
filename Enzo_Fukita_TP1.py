tarefas = []

def adicionar_tarefa(descricao):
    """
    Adiciona uma nova tarefa a lista
    Parametros:
        descricao (str): descrição da tarefa
    Retorno:
        None
    """

    tarefa = {
        "descricao": descricao,
        "concluida": False
    }
    tarefas.append(tarefa)
    print("Tarefa adicionada")

def listar_tarefas():
    """
    Lista todas as tarefas pendentes e concluidas
    Retorno:
        None
    """
    if not tarefas:
        print("Nenhuma tarefa cadastrada")
        return
    
    print("Lista de Tarefas:")
    for i, tarefa in enumerate(tarefas, start=1):
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{i}. {tarefa['descricao']} - {status}")

def concluir_tarefa(indice):
    """
    Marca uma tarefa como concluida
    Parametros:
        indice (int): posição da tarefa na lista
    Retorno:
        None
    """
    try:
        tarefas[indice]["concluida"] = True
        print("Tarefa marcada como concluída")
    except IndexError:
        print("Índice inválido")

def remover_tarefa(indice):
    """
    Remove uma tarefa da lista
    Parametros:
        indice (int): posição da tarefa na lista
    Retorno:
        None
    """
    try:
        tarefas.pop(indice)
        print("Tarefa removida")
    except IndexError:
        print("Índice inválido")

def menu():
    """
    Exibe o menu principal e controla o fluxo do programa
    Retorno:
        None
    """
    while True:
        print("\nMenu:")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Concluir Tarefa")
        print("4. Remover Tarefa")
        print("5. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            descricao = input("Digite a descrição da tarefa: ")
            adicionar_tarefa(descricao)
        elif escolha == "2":
            listar_tarefas()
        elif escolha == "3":
            indice = int(input("Digite o número da tarefa a concluir: ")) - 1
            concluir_tarefa(indice)
        elif escolha == "4":
            indice = int(input("Digite o número da tarefa a remover: ")) - 1
            remover_tarefa(indice)
        elif escolha == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida")