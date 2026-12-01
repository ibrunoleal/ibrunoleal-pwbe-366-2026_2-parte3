from flask import render_template


def exibir_form_de_cadastro(erros: list = None):
    contexto = {"erros": erros}
    return render_template("/tarefa/new.html", context=contexto)
