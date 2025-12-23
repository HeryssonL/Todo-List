tarefas = []

def mostrar_menu():
    print("\n=== TO-DO LIST ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a nova tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nTarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")

    elif opcao == "3":
        if not tarefas:
            print("Não há tarefas para remover.")
        else:
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa}")
            indice = int(input("Digite o número da tarefa para remover: "))
            if 1 <= indice <= len(tarefas):
                removida = tarefas.pop(indice - 1)
                print(f"Tarefa '{removida}' removida.")
            else:
                print("Número inválido.")

    elif opcao == "4":
        print("Saindo da To-Do List...")
        break

    else:
        print("Opção inválida. Tente novamente.")
