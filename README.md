# Sistema Integrado de Gerenciamento Inteligente de uma Colônia

Sistema em **Python puro** (sem bibliotecas externas) que simula o funcionamento
inteligente de uma colônia: transforma dados brutos de **energia, consumo e clima**
em **decisões automáticas** e **previsões**.

---

## Como funciona (explicação simples)

O sistema é dividido em camadas, cada uma com uma responsabilidade clara:

| Camada | O que faz |
|--------|-----------|
| **Dados** | Guarda o estado atual (dicionários) e o histórico (listas). Os sistemas da colônia são representados de forma **hierárquica** com dicionários aninhados. |
| **Regras** | Um *motor de regras* que analisa o estado e decide ações (ex.: reduzir consumo, ativar modo economia). |
| **Priorização** | Em caso de escassez, desliga primeiro os sistemas **não essenciais**. Sistemas de **suporte à vida nunca são desligados**. |
| **Previsão** | **Regressão linear** implementada do zero (mínimos quadrados) para prever energia a partir do vento. |
| **Análise** | Compara geração × consumo × reserva e sugere armazenar excedente ou usar reserva. |

---

## Como executar

Requer apenas **Python 3** instalado (nenhuma dependência externa).

```bash
python sistema_colonia.py
```

O programa roda automaticamente vários cenários de demonstração e imprime as
entradas e saídas de cada módulo.

---

## Exemplo de entrada e saída

**Entrada (motor de regras):**

```
energia = 40, consumo = 70
```

**Saída:**

```
ALERTA: reduzir consumo | ativar modo economia
```

**Entrada (previsão por regressão linear):**

```
histórico de vento  = [8, 10, 12]
histórico de energia = [20, 25, 30]
vento de teste = 11
```

**Saída:**

```
energia = 2.50 * vento + (0.00)
vento = 11  ->  previsão de energia ≈ 27.5
```

---

## Estrutura do projeto

```
sistema_colonia.py   # sistema completo e executável
README.md            # este arquivo
RELATORIO.md         # relatório técnico detalhado
```

---

## Repositório

🔗 Link do repositório GitHub: `__________________________________________`
