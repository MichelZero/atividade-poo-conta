# Arquivo para os testes da atividade.
import pytest
from src.conta import ContaBancaria

def test_criacao_conta():
    conta = ContaBancaria("Ana", 100.0)
    assert conta.titular == "Ana"
    assert conta.saldo == 100.0

def test_deposito_valido():
    conta = ContaBancaria("Carlos", 50.0)
    resultado = conta.depositar(30.0)
    assert resultado is True
    assert conta.saldo == 80.0

def test_deposito_invalido():
    conta = ContaBancaria("Carlos", 50.0)
    resultado = conta.depositar(-10.0)
    assert resultado is False
    assert conta.saldo == 50.0

def test_saque_valido():
    conta = ContaBancaria("Mariana", 100.0)
    resultado = conta.sacar(40.0)
    assert resultado is True
    assert conta.saldo == 60.0

def test_saque_saldo_insuficiente():
    conta = ContaBancaria("Mariana", 100.0)
    resultado = conta.sacar(150.0)
    assert resultado is False
    assert conta.saldo == 100.0
