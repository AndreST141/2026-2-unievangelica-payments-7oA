#!/usr/bin/env python3
"""
Testes de INTEGRAÇÃO — Módulo Carrinho (SQLite :memory:)
Aula 11 — Teste de Software (2026.1) | UniCode UniEvangelica

=======================================================================
⚠️  POR QUE ESTE ARQUIVO É DIFERENTE DE test_pagamentos.py?
=======================================================================

  test_pagamentos.py       →  TESTE UNITÁRIO
  ─────────────────────       ─────────────────────────────────────────
  • Testa funções puras       • Sem banco de dados real
  • Usa Stubs/Mocks            • Sem rede, sem arquivo externo
  • Rápido: < 1ms por teste   • Isola a LÓGICA de negócio

  test_carrinho_integracao.py →  TESTE DE INTEGRAÇÃO
  ────────────────────────────   ──────────────────────────────────────
  • Testa módulo + banco real  • SQLite real (em memória)
  • Sem Mocks — toca o banco!  • Verifica PERSISTÊNCIA dos dados
  • Um pouco mais lento        • Isola via fixture (banco novo p/ cada teste)

=======================================================================
"""

import sqlite3
import pytest
from app.carrinho_db import (
    criar_tabela,
    adicionar_item,
    listar_itens,
    calcular_total,
    limpar_carrinho
)
 
 
@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")  # banco vive só na RAM
    criar_tabela(conn)                  # cria a estrutura
    yield conn                          # entrega para o teste
    conn.close()                        # destrói o banco ao fim
 
 
# ============================================================
# Missão 1 — Inserção e persistência
# ============================================================
 
def test_item_persiste_no_banco(db):
    # Arrange
    nome = "Notebook"
    preco = 3500.00
    quantidade = 1
 
    # Act
    adicionar_item(db, nome, preco, quantidade)
    itens = listar_itens(db)
 
    # Assert
    assert len(itens) == 1
    assert itens[0]["nome"] == "Notebook"
    assert itens[0]["preco"] == 3500.00
    assert itens[0]["quantidade"] == 1
 
 
def test_multiplos_itens_persistem(db):
    # Arrange
    adicionar_item(db, "Notebook", 3500.00, 1)
    adicionar_item(db, "Mouse Gamer", 250.00, 2)
    adicionar_item(db, "Teclado Mecânico", 450.00, 1)
 
    # Act
    itens = listar_itens(db)
 
    # Assert
    assert len(itens) == 3
 
 
def test_preco_negativo_lanca_value_error(db):
    # Arrange
    nome = "Produto Inválido"
    preco_invalido = -10.00
    quantidade = 1
 
    # Act / Assert
    with pytest.raises(ValueError):
        adicionar_item(db, nome, preco_invalido, quantidade)
 
 
# ============================================================
# Missão 2 — Cálculo de total
# ============================================================
 
def test_carrinho_vazio_retorna_zero(db):
    # Arrange: banco vazio, nenhum insert realizado
 
    # Act
    total = calcular_total(db)
 
    # Assert
    assert total == 0.0
 
 
def test_total_considera_quantidade(db):
    # Arrange
    adicionar_item(db, "Fone de Ouvido", 50.00, 3)
 
    # Act
    total = calcular_total(db)
 
    # Assert
    assert total == 150.0  # 50.00 × 3
 
 
def test_total_multiplos_itens(db):
    # Arrange
    adicionar_item(db, "Notebook", 3500.00, 1)   # 3500.00
    adicionar_item(db, "Mouse Gamer", 250.00, 2)  # 500.00
    adicionar_item(db, "Teclado", 450.00, 1)      # 450.00
 
    # Act
    total = calcular_total(db)
 
    # Assert
    assert total == 4450.00  # 3500 + 500 + 450
 
 
# ============================================================
# Missão 3 — Limpeza do carrinho
# ============================================================
 
def test_limpar_remove_todos_os_itens(db):
    # Arrange
    adicionar_item(db, "Notebook", 3500.00, 1)
    adicionar_item(db, "Mouse Gamer", 250.00, 2)
 
    # Act
    limpar_carrinho(db)
 
    # Assert
    assert listar_itens(db) == []
    assert calcular_total(db) == 0.0
 
 
def test_pode_adicionar_apos_limpar(db):
    # Arrange
    adicionar_item(db, "Produto Antigo", 100.00, 1)
    limpar_carrinho(db)
 
    # Act
    adicionar_item(db, "Produto Novo", 200.00, 1)
    itens = listar_itens(db)
 
    # Assert
    assert len(itens) == 1
    assert itens[0]["nome"] == "Produto Novo"