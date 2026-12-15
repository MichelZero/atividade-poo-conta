# Arquivo onde o aluno deve implementar a atividade.
class ContaBancaria:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        # TODO: Implemente o construtor com titular (público) e _saldo (protegido)
        pass

    @property
    def saldo(self) -> float:
        # TODO: Retorne o saldo atual
        pass

    def depositar(self, valor: float) -> bool:
        # TODO: Adicione o valor ao saldo se valor > 0 e retorne True. Caso contrário, False.
        pass

    def sacar(self, valor: float) -> bool:
        # TODO: Subtraia o valor se houver saldo suficiente e valor > 0, retornando True.
        pass
