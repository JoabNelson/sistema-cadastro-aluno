# Montar um sistema de cadastro de alunos e medias e notas 
'''
Menu de opções:
1 - Cadastrar alunos
2 - Listar alunos
3 - Sair 
'''
#Lista de alunos
alunos = []

while True:
    print("=== Sistema Escolar ===")
    print("1 -  Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Sair")

    opcao = input("Escolha uma Opção: ")

    match opcao:
        case "1":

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
        case "2":
                for aluno in alunos:
                     print(aluno)
        case "3":
              print("Encerrando o sistema...")
              break
        case _:
              print("Somente as opções informadas")