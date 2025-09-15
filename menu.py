import mysql.connector

conexao = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "sistema"
)

cursor = conexao.cursor()

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

    def cadastrar(self, cursor, conexao):
        cursor.execute("SELECT * FROM user WHERE email = %s", (self.email,))
        if cursor.fetchone():
            print("Já existe um usuário com este e-mail.")
            return
        
        cursor.execute(
        "INSERT INTO user (nome, email, senha) values (%s, %s, %s)",
        (self.nome, self.email, self.senha))
        
        conexao.commit()
        print(f"{self.nome} cadastrado com sucesso. ")
    

    def login(self, cursor):
        cursor.execute(
            "SELECT nome FROM user WHERE email = %s AND senha = %s",
            (self.email, self.senha)
        )

        resultado = cursor.fetchone()
        if resultado:
            nome_real = resultado[0]
            print(f"Bem-vindo(a), {nome_real}")
            return True
        else:
            print("E-mail ou senha incorreta")
            return False
        
def menu():
    opcao = int(input("1. Fazer Login\n2. Se cadastrar\n3. Sair\n"))
    if opcao == 1:
        email = input("Insira o seu email -- ")
        senha = input("Insira a sua senha -- ")
        usuario = Usuario(" ", email, senha)
        usuario.login(cursor)
        menu()
    if opcao == 2:
        nome = input("Nome -- ")
        email = input("Email -- ")
        senha = input("Senha -- ")
        usuario = Usuario(nome, email, senha)
        usuario.cadastrar(cursor, conexao)
        menu()
    if opcao == 3:
        cursor.close()
        conexao.close()
        print("Desligando...")
    if opcao < 1 or opcao > 3:
        print("Opção invalida")
        menu()

menu()