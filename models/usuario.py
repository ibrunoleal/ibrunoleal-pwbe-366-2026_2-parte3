from daos.usuario_dao import UsuarioDAO

class User:
    def __init__(self, data: dict=None):
        self.data = data
        self.errors = []

    def validate(self):
        # validacao do username
        username = self.data.get('username')
        if username is None:
            self.errors.append('Username não pode ser nulo.')
        else:
            if username == '':
                self.errors.append('Username não pode ser vazio.')
            else:
                if any(c.isspace() for c in username):
                    self.errors.append('Username não pode conter espaços.')
                if len(username) >= 20:
                    self.errors.append('Username deve ter menos de 20 caracteres.')
        # validadcao de password
        password = self.data.get('password')
        if password is None:
            self.errors.append('Password não pode ser nulo.')
        else:
            if password == '':
                self.errors.append('Password não pode ser vazio.')
            else:
                if any(c.isspace() for c in password):
                    self.errors.append('Password não pode conter espaços.')
                if len(password) >= 30:
                    self.errors.append('Password deve ter menos de 30 caracteres.')
        # limpa os dados removendo possiveis atrbutos indesejados da requisicao e 
        # definindo os valores validados e alterados caso necessário (conversoes de tipo por ex.)
        if len(self.errors) == 0:
            valid_data = {
                'username': username,
                'password': password
            }
            self.data = valid_data

    def save(self):
        dao = UsuarioDAO()
        resultado = dao.create(dados_do_usuario=self.data)
        if resultado == 1:
            return True
        else:
            return False

    def get_one_by_username(self, username: str):
        """
        Retorna os dados do usuario se ele foi encontrado. None caso contrario.
        """
        dao = UsuarioDAO()
        usuario = dao.read_one_by_username(username=username)
        return usuario

    def get_all(self):
        pass

    def edit(self):
        pass

    def remove(self):
        pass