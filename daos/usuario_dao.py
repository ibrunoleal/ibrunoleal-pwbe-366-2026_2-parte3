from database.sqlitedb import SQLiteDB

class UsuarioDAO:
    def __init__(self):
        self.db = SQLiteDB()

    def create(self, dados_do_usuario: dict):
        """
        Cria/Salva um Usuario no banco de dados.
        Retorna 1 em caso de sucesso e 0 caso contrário.
        """
        self.db.conectar()
        sql = """
            INSERT INTO usuarios(username, password)
            VALUES (?, ?);
            """
        username = dados_do_usuario.get('username')
        password = dados_do_usuario.get('password')
        valores  = (username, password)
        resultado = self.db.executar(query=sql, params=valores)
        self.db.desconectar()
        return resultado

    def read_one_by_username(self, username: str):
        sql = """
            SELECT username, password 
            FROM usuarios
            WHERE username = ?;
            """
        valores = (username,)
        self.db.conectar()
        resultado = self.db.consultar(query=sql, params=valores)
        self.db.desconectar()
        if len(resultado) > 0:
            primeira_linha = resultado[0]
            username = primeira_linha[0]
            password = primeira_linha[1]
            user_data = {
                'username': username,
                'password': password
            }
            return user_data
        else:
            return None