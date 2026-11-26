from flask import Flask

from controllers.index_controller import exibir_home

def adicionar_rotas(app: Flask):
    app.add_url_rule(
        rule='/',
        endpoint='index',
        view_func=exibir_home,
        methods=['GET']
    )