from flask import redirect, render_template, request, session
from models.tarefa import Tarefa


def exibir_form_de_cadastro(erros: list = None):
    contexto = {"erros": erros}
    return render_template("/tarefa/new.html", context=contexto)


def cadastrar():
    data = request.form
    tarefa = Tarefa(data=data)
    tarefa.validate()
    if len(tarefa.errors) == 0:
        # vincular a tarefa ao usuario logado
        username = session.get('username')
        print(f"salvando tarefa para o usuario: {username}")
        if username is None:
            erros = ['Usuario não logado']
            return exibir_form_de_cadastro(erros=erros)
        else:
            res = tarefa.save(username=username)
            if res == True:
                return redirect('/')
            else:
                # problema ao inserir no banco
                erros = ['nao foi possivel salvar na base de dados']
                return exibir_form_de_cadastro(erros=erros)
    else:
        # erros de validação
        return exibir_form_de_cadastro(erros=tarefa.errors)