from database.sqlitedb import SQLiteDB

class TarefaDAO:
    def __init__(self):
        self.db = SQLiteDB()

    def create(self, dados_da_tarefa: dict, username: str):
        """
        Cria uma nova tarefa no banco de dados.
        :param dados_da_tarefa: Dicionário contendo os dados da tarefa.
        :param username: Nome de usuário do investidor que está criando a tarefa.
        :return: True se a tarefa foi criada com sucesso, False caso contrário.
        """
        self.db.conectar()
        query = """
                INSERT INTO tarefas (titulo, conteudo, username_fk)
                VALUES (?, ?, ?);
            """
        titulo = dados_da_tarefa.get('titulo')
        conteudo = dados_da_tarefa.get('conteudo')  
        values = (titulo, conteudo, username)
        resultado = self.db.executar(query, values)
        self.db.desconectar()
        return resultado