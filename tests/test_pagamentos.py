import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == 90


def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0

    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)

    # Assert
    assert resultado_com_atraso == 105.0   # CORRIGIDO: 100 + (100*0.01*5)
    assert resultado_sem_atraso == 100.0


def test_validar_metodo_pagamento():
    # Arrange
    metodos_validos = ["pix", "cartao_credito", "cartao_debito", "boleto"]
    metodos_invalidos = ["cheque", "dinheiro", "transferencia"]

    for metodo in metodos_validos:
        # Act
        resultado = validar_metodo_pagamento(metodo)
        # Assert
        assert resultado == True, f"{metodo} deveria ser aceito"

    for metodo in metodos_invalidos:
        # Act
        resultado = validar_metodo_pagamento(metodo)
        # Assert
        assert resultado == False, f"{metodo} deveria ser rejeitado"


def test_processar_reembolso():
    # Arrange - caso normal
    valor_pago = 150.00
    valor_reembolso = 75.50

    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)

    # Assert
    assert resultado == 74.50

    # Arrange - Caso de Valor Limite: reembolso exato
    valor_pago_limite = 200.00
    reembolso_exato = 200.00  # Caso de Valor Limite

    # Act
    resultado_limite = processar_reembolso(valor_pago_limite, reembolso_exato)

    # Assert
    assert resultado_limite == 0.00  # Caso de Valor Limite

    # Arrange - Caso de Valor Limite: reembolso ultrapassa R$1,00
    reembolso_invalido = 201.00  # Caso de Valor Limite

    # Act
    resultado_invalido = processar_reembolso(valor_pago_limite, reembolso_invalido)

    # Assert
    assert resultado_invalido == -1  # Caso de Valor Limite