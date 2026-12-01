from daos.tarefa_dao import TarefaDAO


class Tarefa:
    def __init__(self, data: dict=None):
        self.data = data
        self.errors = []

    def validate(self):
        # validacao do titulo
        titulo = self.data.get('titulo')
        if titulo is None:
            self.errors.append('Título não pode ser nulo.')
        elif titulo == '':
            self.errors.append('Título não pode ser vazio.')
        else:
            if '  ' in titulo:
                self.errors.append('Título não pode conter dois espaços em sequência.')
            if len(titulo) < 3:
                self.errors.append('Título deve ter no mínimo 3 caracteres.')
            if len(titulo) > 50:
                self.errors.append('Título deve ter no máximo 50 caracteres.')
        
        # validacao do conteudo
        conteudo = self.data.get('conteudo')
        if conteudo is not None and len(conteudo) > 300:
            self.errors.append('Conteúdo deve ter no máximo 300 caracteres.')

        valid_data = {
            'titulo': titulo,
            'password': conteudo
        }
        self.data = valid_data
        

    def save(self, username: str):
        """
        Salva uma tarefa para o dado usuario.
        """
        tarefa = TarefaDAO()
        resultado = tarefa.create(dados_da_tarefa=self.data, username=username)
        if resultado == 1:
            return True
        else:
            return False

    def get_all(self, username: str):
        """
        Recupera todas as tarefas do usuario.
        """
        pass