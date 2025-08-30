import csv

# Carregar dados dos usuários
def carregar_usuarios():
    usuarios = []
    try:
        with open('usuarios.csv', 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                usuarios.append(row)
    except FileNotFoundError:
        pass
    return usuarios

# Salvar os dados dos usuários
def salvar_usuarios(usuarios):
    with open('usuarios.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(usuarios)

# Fazer login
def login(usuarios):
    nome_usuario = input("Nome de usuário: ")
    senha = input("Senha: ")
    for usuario in usuarios:
        if usuario[0] == nome_usuario and usuario[1] == senha:
            print(f"Login bem-sucedido! Bem-vindo, {nome_usuario}.")
            return usuario
    print("Credenciais inválidas.")
    return None

# Exibir o menu principal
def menu_principal():
    print("\nMenu Inicial")
    print("1. Fazer Login")
    print("2. Sair")
    escolha = input("Escolha uma das opções: ")

    if escolha == '1':
        usuarios = carregar_usuarios()
        usuario_logado = login(usuarios)
        if usuario_logado:
            menu_usuario(usuario_logado)
    elif escolha == '2':
        print("Saindo...")
        exit()
    else:
        print("Opção inválida.")
        menu_principal()

# Menu do usuário
def menu_usuario(usuario):
    print(f"\nOlá, {usuario[0]}!")
    print("Escolha uma das opções abaixo:")
    print("1. Criar novo usuário")
    print("2. Atualizar cadastro")
    print("3. Excluir usuário")
    print("0. Sair")
    escolha = input("Digite o número da opção desejada: ")

    if escolha == '1':
        criar_usuario()
    elif escolha == '2':
        atualizar_usuario(usuario)
    elif escolha == '3':
        excluir_usuario(usuario)
    elif escolha == '0':
        print("Saindo...")
        exit()
    else:
        print("Opção inválida.")
        menu_usuario(usuario)

# Criar um novo usuário
def criar_usuario():
    usuarios = carregar_usuarios()
    nome = input("Nome de usuário: ")
    senha = input("Senha: ")
    # Verificando se o nome de usuário já existe
    for usuario in usuarios:
        if usuario[0] == nome:
            print("Nome de usuário já existe!")
            return
    usuarios.append([nome, senha])
    salvar_usuarios(usuarios)
    print(f"Usuário {nome} criado com sucesso!")

# Atualizar o cadastro do usuário
def atualizar_usuario(usuario):
    novo_nome = input(f"Novo nome (atual: {usuario[0]}): ")
    novo_senha = input("Nova senha: ")
    usuario[0] = novo_nome
    usuario[1] = novo_senha
    usuarios = carregar_usuarios()
    for i, u in enumerate(usuarios):
        if u[0] == usuario[0]:
            usuarios[i] = usuario
    salvar_usuarios(usuarios)
    print("Cadastro atualizado com sucesso!")

# Excluir o usuário
def excluir_usuario(usuario):
    usuarios = carregar_usuarios()
    usuarios = [u for u in usuarios if u[0] != usuario[0]]  # Remove o usuário da lista
    salvar_usuarios(usuarios)
    print(f"Usuário {usuario[0]} excluído com sucesso!")

# Menu do usuário
def menu_usuario(usuario):
    print(f"\nOlá, {usuario[0]}!")
    print("Escolha uma das opções abaixo:")
    print("1. Criar novo usuário")
    print("2. Atualizar cadastro")
    print("3. Excluir usuário")
    print("0. Sair")
    escolha = input("Digite o número da opção desejada: ")

    if escolha == '1':
        criar_usuario()
    elif escolha == '2':
        atualizar_usuario(usuario)
    elif escolha == '3':
        excluir_usuario(usuario)
    elif escolha == '0':
        print("Saindo...")
        exit()
    else:
        print("Opção inválida.")
        menu_usuario(usuario)

# Criar um novo usuário
def criar_usuario():
    usuarios = carregar_usuarios()
    nome = input("Nome de usuário: ")
    senha = input("Senha: ")
    # Verificando se o nome de usuário já existe
    for usuario in usuarios:
        if usuario[0] == nome:
            print("Nome de usuário já existe!")
            return
    usuarios.append([nome, senha])
    salvar_usuarios(usuarios)
    print(f"Usuário {nome} criado com sucesso!")

# Atualizar o cadastro do usuário
def atualizar_usuario(usuario):
    novo_nome = input(f"Novo nome (atual: {usuario[0]}): ")
    novo_senha = input("Nova senha: ")
    usuario[0] = novo_nome
    usuario[1] = novo_senha
    usuarios = carregar_usuarios()
    for i, u in enumerate(usuarios):
        if u[0] == usuario[0]:
            usuarios[i] = usuario
    salvar_usuarios(usuarios)
    print("Cadastro atualizado com sucesso!")

# Excluir o usuário
def excluir_usuario(usuario):
    usuarios = carregar_usuarios()
    usuarios = [u for u in usuarios if u[0] != usuario[0]]  # Remove o usuário da lista
    salvar_usuarios(usuarios)
    print(f"Usuário {usuario[0]} excluído com sucesso!")

menu_principal()

