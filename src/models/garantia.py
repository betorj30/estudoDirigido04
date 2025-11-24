from datetime import date

class Garantia:
    def __init__(self, id_garantia: int, dt_inicio: date, dt_final: date, tipo_garantia: str, id_equipamento: int):
        self.id = id_garantia
        self.dt_inicio = dt_inicio
        self.dt_final = dt_final
        self.tipo_garantia = tipo_garantia
        self.id_equipamento = id_equipamento

    def get_status(self) -> str:
        """ Calcula e retorna o status da garantia. """
        hoje = date.today()
        if hoje > self.dt_final:
            return "VENCIDA"
        if hoje <= self.dt_final and hoje >= self.dt_inicio:
            # Cálculo dos dias restantes (simples)
            dias_restantes = (self.dt_final - hoje).days
            if dias_restantes <= 30:
                return f"ALERTA: Vence em {dias_restantes} dias"
            return "ATIVA"
        return "PENDENTE"

    def __str__(self) -> str:
        status = self.get_status()
        return f"Garantia {self.tipo_garantia} | Fim: {self.dt_final.strftime('%d/%m/%Y')} | Status: {status}"