from flask import Flask

from database.sqlitedb import SQLiteDB

from routers.index_router import adicionar_rotas as adicionar_rotas_de_index
from routers.usuario_router import adicionar_rotas as adicionar_rotas_de_usuario
from routers.tarefa_router import adicionar_rotas as adicionar_rotas_de_tarefa

app = Flask(__name__)

app.secret_key = 'gerar_uma_secret_key_segura'

db = SQLiteDB()
db.conectar() # Abre a conexão com o banco de dados
db.executar_script_sql('database/esquema.sql') # cria a tabela de alunos
db.desconectar() # Fecha a conexão com o banco de dados

adicionar_rotas_de_index(app=app)
adicionar_rotas_de_usuario(app=app)
adicionar_rotas_de_tarefa(app=app)

