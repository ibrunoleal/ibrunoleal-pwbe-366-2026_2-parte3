from flask import Flask

from controllers.usuario_controller import (
    exibir_form_de_cadastro,
    cadastrar,
    exibir_form_de_entrada,
    login,
    logout,
)


def adicionar_rotas(app: Flask):
    app.add_url_rule(
        rule="/usuario/novo",
        endpoint="usuario_novo",
        view_func=exibir_form_de_cadastro,
        methods=["GET"],
    )
    app.add_url_rule(
        rule="/usuario/salvar",
        endpoint="usuario_salvar",
        view_func=cadastrar,
        methods=["POST"],
    )
    app.add_url_rule(
        rule="/usuario/entrar",
        endpoint="usuario_entrar",
        view_func=exibir_form_de_entrada,
        methods=["GET"],
    )
    app.add_url_rule(
        rule="/usuario/login",
        endpoint="usuario_login",
        view_func=login,
        methods=["POST"],
    )
    app.add_url_rule(
        rule="/usuario/logout",
        endpoint="usuario_logout",
        view_func=logout,
        methods=["GET"],
    )
