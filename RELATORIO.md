# Relatório Técnico — Sistema Inteligente de Gerenciamento da Colônia

Este relatório explica, de forma objetiva, as decisões de projeto do sistema
implementado em `sistema_colonia.py`.

---

## 1. Como os dados foram organizados

Os dados foram modelados com **estruturas básicas de Python**, escolhidas conforme
a natureza de cada informação:

- **Dicionários (chave → valor)** para o **estado atual** da colônia:
  `{"energia": 40, "consumo": 70, "reserva": 100, "geracao": 60}`.
  O acesso por chave deixa o código legível e direto.

- **Listas** para **séries temporais** (histórico que varia no tempo):
  histórico de vento `[8, 10, 12]`, energia eólica `[20, 25, 30]` e consumo.
  A ordem dos índices representa a sequência das medições.

- **Dicionários aninhados** para a **hierarquia dos sistemas**:
  `sistema_energetico → {solar, eólico}`, `suporte_a_vida → {oxigênio, água}`,
  `conforto → {iluminação, entretenimento}`. Cada subsistema-folha guarda os
  atributos `essencial`, `ativo` e `consumo`.

A função `navegar_hierarquia()` percorre essa árvore **recursivamente** e a exibe
de forma **indentada e legível**, distinguindo grupos de subsistemas concretos.

---

## 2. Quais regras de decisão foram usadas

O **motor de regras** (`aplicar_regras_decisao`) converte o estado em ações claras:

- **Regra simples:** `energia < 50` → `"ALERTA: reduzir consumo"`.
- **Regra combinada (E):** `energia < 50` **E** `consumo > 65` → `"ativar modo economia"`.
- **Regra combinada (OU):** `energia < 20` **OU** `consumo > 90` → alerta crítico de emergência.
- **Caso padrão:** se nada dispara → `"OK: operação normal"`.

Os limites ficam centralizados em constantes (`LIMITE_ENERGIA_BAIXA`,
`LIMITE_CONSUMO_ALTO`), facilitando ajustes.

A **priorização** (`priorizar_desligamentos`) garante a regra de ouro:
**sistemas essenciais (suporte à vida) nunca são desligados**. Em caso de escassez,
os sistemas **não essenciais** são desligados primeiro — do **maior consumo para o
menor** — até que o consumo total caiba na energia disponível.

---

## 3. Qual modelo de previsão foi aplicado e como funciona

Foi aplicada **regressão linear simples**, implementada **do zero** pelo método dos
**mínimos quadrados**, sem bibliotecas externas. O objetivo é prever a energia gerada
a partir da velocidade do vento, ajustando a reta `y = a·x + b`:

```
a (inclinação) = (n·Σxy − Σx·Σy) / (n·Σx² − (Σx)²)
b (intercepto) = (Σy − a·Σx) / n
```

Com os dados históricos `vento = [8, 10, 12]` e `energia = [20, 25, 30]`, obtêm-se
`a = 2,5` e `b = 0`, ou seja, `energia = 2,5 · vento`. A função `prever_valor()`
aplica a reta a uma nova entrada — por exemplo, **vento = 11 → previsão ≈ 27,5**,
consistente com o valor de validação esperado (≈ 27).

---

## 4. Como o sistema ajuda a melhorar o uso de energia

- **Detecta déficits e excedentes** (`analisar_uso_energia`): quando o consumo supera
  a geração, sugere usar a reserva; quando há excedente, sugere **armazená-lo**,
  evitando desperdício.
- **Antecipa a geração** via previsão de energia eólica, permitindo planejar o consumo
  antes que falte energia.
- **Protege funções vitais** com a priorização: cortes de energia recaem apenas sobre
  sistemas não essenciais, mantendo oxigênio e água sempre operando.
- **Automatiza decisões** com o motor de regras, reduzindo a necessidade de intervenção
  manual e tornando a resposta a alertas imediata e consistente.

---

## 5. Repositório

🔗 Link do repositório GitHub: `__________________________________________`
