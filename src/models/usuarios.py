class Usuario:
    def __init__(self, id_usuario: int, nome: str, email: str):
        self.id = id_usuario
        self.nome = nome
        self.email = email

    def __str__(self) -> str:
        return f"Usuário: {self.nome} (ID: {self.id})"