class Loja:
    def __init__(self, id_loja: int, nome_loja: str, cnpj_loja: str, id_usuario: int):
        self.id = id_loja
        self.nome = nome_loja
        self.cnpj = cnpj_loja
        self.id_usuario = id_usuario

    def __str__(self) -> str:
        return f"Loja: {self.nome} (CNPJ: {self.cnpj})"