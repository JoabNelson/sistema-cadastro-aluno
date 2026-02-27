def menu_opcao():
    print("Cadastrar Novo Aluno: ")
    print("Listar todos os alunos: ")
    print("Total de alunos: ")
    print("Sair: ")



def cadastrar_alunos():
    nome = input("Qual o nome do aluno: ")
    nota1 = int(input("Qual a sua primeira nota ? "))
    nota2 = int(input("Qual a sua segunda nota ? "))


alunos = []

while True:
    menu_opcao()
    opcao = input("Qual a opção desejada: ")