class Documento:
    def __init__(self, id_documento: int, url: str, tipo_doc: str, id_equipamento: int):
        self.id = id_documento
        self.url = url
        self.tipo_doc = tipo_doc
        self.id_equipamento = id_equipamento

    def __str__(self) -> str:
        return f"Documento {self.id} ({self.tipo_doc}): {self.url}"