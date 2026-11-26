from flask import render_template, request, redirect, session
from werkzeug.security import check_password_hash, generate_password_hash

from models.usuario import User

def exibir_form_de_cadastro(erros: list=None):
    contexto = {
        'erros': erros
    }
    return render_template('/user/signup.html', context=contexto)

def exibir_form_de_entrada(erros: list=None):
    contexto = {
        'erros': erros
    }
    return render_template('/user/signin.html', context=contexto)

def cadastrar():
    """
    Salvar um novo usuário.
    1. recuperar os dados do usuario da requisição;
    2. validar os dados;
    2.1 Se os dados forem válidos salvar o usuário e redirecionar para página inicial.
    2.2. Caso contrário exibir os erros.
    """
    dados = request.form
    user = User(data=dados)
    user.validate()
    if len(user.errors) == 0:
        password = user.data.get('password')
        password_hash = generate_password_hash(password=password)
        user.data['password'] = password_hash
        res = user.save()
        if res == True:
            # inseriu com sucesso, ir para pagina inicial ou de login
            return redirect('/')
        else:
            # problema ao inserir no banco
            erros = ['nao foi possivel salvar na base de dados']
            return exibir_form_de_cadastro(erros=erros)
    else:
        return exibir_form_de_cadastro(erros=user.errors)

def login():
    """
    Realiza o login do usuário.
    1. recupera os dados de login da requisição;
    2. valida os dados (segurança e evitar possível consulta desnessária ao banco);
    3. recupera os dados do usuario no banco pelo username caso exista;
    3.1 em caso positivo compara a senha da requisição com a senha do banco;
    3.1.1 se a senha conferir adicionar o nome do usuario na sessao.
    3.1.2 caso contrario exibir erro.
    """
    # recuperar os dados da requisicao
    dados = request.form
    # criar o modelo
    usuario = User(data=dados)
    # validar_usuario
    usuario.validate()
    if len(usuario.errors) == 0:
        # recuperar (ler) o modelo do banco
        user = User()
        usuario_recuperado = user.get_one_by_username(usuario.data.get('username'))
        # caso o usuario exista comparar as senhas
        if usuario_recuperado is not None:
            password_digitado = usuario.data.get('password')
            password_do_banco = usuario_recuperado.get('password')
            if check_password_hash(password=password_digitado, pwhash=password_do_banco):
                # se conferir adicionar o usuario na sessao e redirecionar
                session['username'] = usuario_recuperado.get('username')
                return redirect('/')
            else:
                # caso contrario mostrar erro
                erros = ['senha não confere']
                return exibir_form_de_entrada(erros=erros)
        else:
            erros = ['usuario nao encontrado']
            return exibir_form_de_entrada(erros=erros)
    else:
        # dados do formulario nao sao validos
        return exibir_form_de_entrada(erros=usuario.errors)

def logout():
    """
    Remove o nome de usuario da sessao caso o usuario estaja logado.
    Caso contrário bota o valor como nulo (None).
    """
    session.pop('username', None)
    return redirect("/")