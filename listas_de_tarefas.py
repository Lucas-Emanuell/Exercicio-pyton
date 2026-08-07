tarefas = ["estudar"]
while True:
    print("=== Lista de Tarefas ==="
"\n1 - Adicionar tarefa"
"\n2 - Ver tarefas"
"\n3 - Remover tarefa"
"\n4 - Sair")

    action=int(input("digite o numero da ação"))

    

    if action == 1: 
        print("Qual ação deseja inserir ?")
        nova_tarefa=input("digite a tarefe")
        tarefas.append(nova_tarefa)

    elif action == 2:
        print(tarefas)   

    elif action == 3:
        print(tarefas)
        excluir = int(input("Digite o número da tarefa: "))
        tarefas.pop(excluir-1)
    
    elif action == 4:
        break
     