from flask import render_template

def exibir_form_de_cadastro():
    return render_template('/tarefa/new.html')