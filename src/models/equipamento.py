from datetime import date
from models.garantia import Garantia
from models.loja import Loja
from typing import Optional

class Equipamento:
    def __init__(self, id_equipamento: int, produto: str, dt_compra: date, preco: float, id_loja: int, numero_serie: str):
        self.id = id_equipamento
        self.produto = produto
        self.dt_compra = dt_compra
        self.preco = preco
        self.id_loja = id_loja
        self.numero_serie = numero_serie
        
        # Relações POO (para ser preenchido após a consulta)
        self.garantia: Optional[Garantia] = None
        self.loja: Optional[Loja] = None

    def __str__(self) -> str:
        return f"Produto: {self.produto} (S/N: {self.numero_serie})"