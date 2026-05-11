class Aluno:
    _id_counter = 1

    def __init__(self, nome: str, email: str):
        self.id = Aluno._id_counter
        self.nome = nome
        self.email = email
        Aluno._id_counter += 1
