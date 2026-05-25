"""
Projeto: PyInvest - Simulador de Investimentos
Desenvolvedores: Nícolas Kenzo Santiago Takehara e Lucas Bergamo Ciciliano
"""

# Import das bibliotecas:
import math
import random
import datetime
import statistics
import locale

# Função para calcular o CDB:


def calcular_cdb(capital, aporte, prazo, cdi_mensal, percentual_cdi):
    taxa_final = cdi_mensal * (percentual_cdi / 100)
    valor_bruto = capital * (1 + taxa_final)**prazo + \
        aporte * (((1 + taxa_final)**prazo - 1) / taxa_final)
    lucro = valor_bruto - (capital + (aporte * prazo))
    prazo_dias = prazo * 30
    if prazo_dias <= 180:
        ir = 0.225
    elif prazo_dias <= 360:
        ir = 0.20
    elif prazo_dias <= 720:
        ir = 0.175
    else:
        ir = 0.15
    valor_liquido = valor_bruto - (lucro * ir)
    return valor_liquido

# Função de conversão de taxas:


def converter_taxa(taxa_anual):
    taxa_decimal = taxa_anual / 100
    return (1 + taxa_decimal)**(1/12) - 1

# Função para calcular o LCI:


def calcular_lci(capital, aporte, prazo, cdi_mensal, percentual_cdi):
    taxa_final = cdi_mensal * (percentual_cdi / 100)
    valor_final = capital * (1 + taxa_final)**prazo + \
        aporte * (((1 + taxa_final)**prazo - 1) / taxa_final)
    return valor_final

# Função para calcular a poupança:


def calcular_poupanca(capital, aporte, prazo):
    taxa_mensal = 0.005
    valor_final = capital * (1 + taxa_mensal)**prazo + \
        aporte * (((1 + taxa_mensal)**prazo - 1) / taxa_mensal)
    return valor_final

# Função para o FII:


def simular_fii_individual(capital, aporte, prazo, taxa_esperada):
    taxa_decimal = taxa_esperada / 100
    valor_base = capital * (1 + taxa_decimal)**prazo + aporte * \
        (((1 + taxa_decimal)**prazo - 1) / taxa_decimal)
    variacao = 1 + (random.uniform(-3, 3) / 100)
    return valor_base * variacao


# Configuração para padrão brasileiro:
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

# Função para o gráfico:


def gerar_barra(valor, valor_maximo):
    tamanho = int((valor / valor_maximo) * 50)
    return "█" * tamanho

# Função para o simulador:


def rodar_simulador():
    print("="*20, "PYINVEST", "="*20)
    # Variáveis a seguir:
    cap_inicial = float(input("Capital Inicial (R$): "))
    aporte_mensal = float(input("Aporte Mensal (R$): "))
    prazo_meses = int(input("Prazo (meses): "))
    cdi_anual = float(input("CDI Anual (%): "))
    pct_cdb = float(input("Percentual CDI no CDB (%): "))
    pct_lci = float(input("Percentual CDI na LCI (%): "))
    rent_fii = float(input("Rentabilidade FII (%): "))
    meta = float(input("Meta Financeira (R$): "))
    print()
    print("="*50)
    # Caso use valores indevidos:
    if cap_inicial < 0 or aporte_mensal < 0 or prazo_meses <= 0:
        print("Erro: Capital, Aporte e Prazo devem ser positivos.")
        return
    hoje = datetime.date.today()
    data_resgate = hoje + datetime.timedelta(days=prazo_meses * 30)
    cdi_mensal = converter_taxa(cdi_anual)
    total_investido = cap_inicial + (aporte_mensal * prazo_meses)
    # Variáveis para os valores máximos:
    v_cdb = calcular_cdb(cap_inicial, aporte_mensal,
                         prazo_meses, cdi_mensal, pct_cdb)
    v_lci = calcular_lci(cap_inicial, aporte_mensal,
                         prazo_meses, cdi_mensal, pct_lci)
    v_poup = calcular_poupanca(cap_inicial, aporte_mensal, prazo_meses)
    f1 = simular_fii_individual(
        cap_inicial, aporte_mensal, prazo_meses, rent_fii)
    f2 = simular_fii_individual(
        cap_inicial, aporte_mensal, prazo_meses, rent_fii)
    f3 = simular_fii_individual(
        cap_inicial, aporte_mensal, prazo_meses, rent_fii)
    f4 = simular_fii_individual(
        cap_inicial, aporte_mensal, prazo_meses, rent_fii)
    f5 = simular_fii_individual(
        cap_inicial, aporte_mensal, prazo_meses, rent_fii)
    fii_media = statistics.mean([f1, f2, f3, f4, f5])
    fii_mediana = statistics.median([f1, f2, f3, f4, f5])
    fii_desvio = statistics.stdev([f1, f2, f3, f4, f5])
    v_max = v_cdb
    # Condicionais para novos valores máximos:
    if v_lci > v_max:
        v_max = v_lci
    if v_poup > v_max:
        v_max = v_poup
    if fii_media > v_max:
        v_max = fii_media
    # Gráfico:
    print(f"\nRELATÓRIO PYINVEST - {hoje.strftime('%d/%m/%Y')}")
    print(f"Data estimada de resgate: {data_resgate.strftime('%d/%m/%Y')}")
    print(
        f"Total investido: {locale.currency(total_investido, grouping=True)}")
    print("-"*50)
    print(f"CDB          : {locale.currency(v_cdb, grouping=True)}")
    print(f"Gráfico      : {gerar_barra(v_cdb, v_max)}")
    print(f"LCI/LCA      : {locale.currency(v_lci, grouping=True)}")
    print(f"Gráfico      : {gerar_barra(v_lci, v_max)}")
    print(f"Poupança     : {locale.currency(v_poup, grouping=True)}")
    print(f"Gráfico      : {gerar_barra(v_poup, v_max)}")
    print(f"FII (Média)  : {locale.currency(fii_media, grouping=True)}")
    print(f"Gráfico      : {gerar_barra(fii_media, v_max)}")
    print("-"*50)
    print(
        f"Estatísticas FII (Mediana): {locale.currency(fii_mediana, grouping=True)}")
    print(f"Desvio Padrão FII: {locale.currency(fii_desvio, grouping=True)}")
    if v_max >= meta:
        print("Meta atingida? Sim")
    else:
        print("Meta atingida? Não")
    print()
    if v_max == v_cdb:
        print(f"Melhor opção: CDB com {locale.currency(v_cdb, grouping=True)}")
    elif v_max == v_lci:
        print(
            f"Melhor opção: LCI/LCA com {locale.currency(v_lci, grouping=True)}")
    elif v_max == v_poup:
        print(
            f"Melhor opção: Poupança com {locale.currency(v_poup, grouping=True)}")
    else:
        print(
            f"Melhor opção: FII (Média) com {locale.currency(fii_media, grouping=True)}")


rodar_simulador()
