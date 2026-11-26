from flask import Flask

from controllers.tarefa_controller import (exibir_form_de_cadastro,)

def adicionar_rotas(app: Flask):
    app.add_url_rule(
        rule="/tarefa/nova",
        endpoint="tarefa_nova",
        view_func=exibir_form_de_cadastro,
        methods=['GET']
    )