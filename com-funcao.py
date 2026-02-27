def menu_opcoes():
    print("=== Sistema Escolar ===")
    print("1 -  Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Total de alunos")
    print("4 - Sair ")

def cadastro_alunos():
    nome = input("Digite o nome do aluno: ")
    nota1 = int(input("Digite a primeira nota: ")) 
    nota2 = int(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "APROVADO"
    else:
        situacao = "REPROVADO"
    
    alunos.append(f"{nome} - {situacao}")
    print("Alunos Cadastrados")
     
def listar_alunos():
    if len(alunos) > 0:
    
     for aluno in alunos:
        print(aluno)
    else:
        print(" A lista de alunos esta vazia!")
def total_alunos():
    total = len(alunos)
    print(f"A quantidade de cadastrados é {total}")

#Lista de alunos
alunos = []

while True:
    menu_opcoes()
    opcao = input("Escolha uma Opção: ")

    match opcao:
        case "1": cadastro_alunos()
        case "2": listar_alunos()
        case "3": total_alunos()
        case "4":
              print("Encerrando o sistema...")
              break 
        case _:
             print("Somente as opções informadas")
    