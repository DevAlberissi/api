from model.user import User

user = []

def criar_user(dados):
    novo_user = User(dados['nome'], dados['email'], dados['senha'], dados['cpf'])
    if buscar_user(novo_user.cpf):
        return 'CPF já cadastrado'
    if buscar_user(novo_user.email):
        return 'Email já cadastrado'
    user.append(novo_user.dicionario())
    return novo_user.dicionario()

def listar_user():
    return user

def buscar_user(cpf):
    for i in user:
        if i['cpf'] == cpf:
            return i
    return None

def deletar_user(cpf):
    for i in user:
        if i['cpf'] == cpf:
            user.remove(i)
            return True
    return False