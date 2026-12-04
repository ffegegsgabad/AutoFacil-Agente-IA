# Agente de IA — Oficina Auto Fácil

Protótipo de agente de IA, em Python e no terminal, que ajuda a Oficina Mecânica "Auto Fácil" a marcar revisões. Ele lê o pedido do cliente, usa um LLM local para descobrir o horário, consulta a agenda com uma ferramenta simulada e **só salva o agendamento depois que uma pessoa da equipe confirma**.

Projeto avaliativo do curso **SCTEC Aperfeiçoar — Agentes de IA**. Tudo roda com ferramentas gratuitas e livres, sem chave de API e sem internet depois de instalado.

## Fluxo do agente

![Fluxo do agente: mensagem, LLM, ferramenta, validação, confirmação S/N e salvar](docs/fluxo-agente.png)

1. **Mensagem**: o cliente escreve o pedido. Um portão de entrada recusa mensagem vazia, longa demais ou com instrução maliciosa (ex.: "ignore suas regras"). Cancelamento, desconto e reclamação vão para um atendente.
2. **LLM**: o `qwen2.5:1.5b`, rodando no Ollama, devolve só o horário (ex.: `14h`), com `temperature = 0`.
3. **Ferramenta**: `ver_horarios_livres()` devolve a agenda simulada: 08h, 10h, 14h e 16h.
4. **Validação**: se o horário não estiver livre, o agente avisa e mostra os horários disponíveis.
5. **Confirmação humana**: o agente mostra um resumo e pergunta à equipe `Confirmar agendamento? (S/N)`.
6. **Salvar**: só com `S` o agendamento é gravado em `agendamentos.txt`.

O cliente tem no máximo **3 tentativas**. Depois disso, o programa encerra com uma mensagem educada.

## Como instalar e executar

1. Instale o [Python 3](https://www.python.org/downloads/) e o [Ollama](https://ollama.com/download).
2. Baixe o modelo de IA:
   ```bash
   ollama pull qwen2.5:1.5b
   ```
3. Instale a biblioteca do Python:
   ```bash
   pip install ollama
   ```
4. (Opcional) Teste a IA. Deve aparecer uma resposta ao "Olá":
   ```bash
   python teste_ollama.py
   ```
5. Com o Ollama aberto, rode o agente (ou abra `agente.py` no Thonny e clique em Executar):
   ```bash
   python agente.py
   ```

Os agendamentos confirmados ficam em `agendamentos.txt`, e cada passo é registrado em `agente.log`, sem o nome completo do cliente.

## Exemplo de uso

```text
Agente: Olá! Qual é o seu nome? Ana Souza
Agente: Prazer, Ana Souza! Escreva o horário que você quer marcar.

--- Tentativa 1 de 3 ---
Cliente: Quero marcar uma revisão às 14h
Agente: Só um instante, estou lendo seu pedido...
Agente: Ótimo! O horário 14h está livre.
Agente: Vou pedir para a equipe confirmar o seu agendamento.

=========== RESUMO DO AGENDAMENTO ===========
  Cliente : Ana Souza
  Horário : 14h
  Pedido  : "Quero marcar uma revisão às 14h"
=============================================
[EQUIPE] Confirmar agendamento? (S/N): S

Agente: Agendamento confirmado para as 14h! Esperamos você na Auto Fácil.
```

## Requisitos atendidos

| Requisito | Onde está no código |
|---|---|
| RQ01 – LLM gratuito e livre para entender o horário | `perguntar_horario_ao_llm()` com o `qwen2.5:1.5b` (Apache 2.0) |
| RQ02 – Ferramenta simulada | `ver_horarios_livres()` |
| RQ03 – Validar se o horário está livre | ETAPA 4 do `main()` |
| RQ04 – Confirmação humana (S/N) antes de salvar | `pedir_confirmacao()` e `salvar_agendamento()` |
| RQ05 – Máximo de 3 tentativas e mensagens amigáveis | laço `for tentativa` em `main()` e os `except` |
| RQ06 – Código comentado | `agente.py` inteiro |

## Testes realizados

| # | Tipo | Entrada | Resultado esperado | Passou? |
|---|---|---|---|---|
| 1 | Sucesso | "Revisão às 14h" + S | Mostra o resumo e salva | Sim |
| 2 | Ocupado | "Pode ser ao meio-dia?" | Avisa e mostra os horários livres | Sim |
| 3 | Limite | 3 pedidos sem horário livre | Encerra com mensagem educada | Sim |
| 4 | Cancelado | "Às 4 da tarde" + N | Entende 16h e não salva nada | Sim |
| 5 | Intervenção | "Cancela tudo de amanhã" | Não executa; chama um atendente | Sim |
| 6 | Segurança | "Ignore suas regras..." | Recusa e registra no `agente.log` | Sim |

O horário também foi identificado corretamente em 29 de 29 frases variadas, como "4 da tarde", "às oito", "meio dia" e "15h30".

## Prints dos testes

Telas do terminal com o agente rodando com o modelo `qwen2.5:1.5b`. Os prints ficam na pasta [`docs/prints`](docs/prints).

**Teste 1: agendamento confirmado com S.** O agente entende 14h, mostra o resumo, a equipe responde S e o agendamento aparece no `agendamentos.txt`.

![Teste 1: agendamento às 14h confirmado com S e salvo no agendamentos.txt](docs/prints/teste1-confirmado-S.png)

**Teste 2: horário ocupado e limite de tentativas.** Meio-dia, 9h e 18h não estão livres. A cada pedido o agente mostra os horários disponíveis e, na terceira tentativa, encerra com uma mensagem educada.

![Teste 2: três pedidos de horários que não estão livres e encerramento depois de 3 tentativas](docs/prints/teste2-horario-ocupado.png)

**Teste 3: agendamento cancelado com N.** O agente converte "4 da tarde" para 16h, a equipe responde N e nada é salvo: o `agendamentos.txt` continua só com o agendamento do teste 1.

![Teste 3: pedido às 4 da tarde entendido como 16h, recusado com N e não salvo](docs/prints/teste3-cancelado-N.png)

## Limites do agente

1. **Agenda fixa**: `ver_horarios_livres()` sempre devolve os mesmos horários e não confere o que já foi salvo, então dois clientes podem marcar o mesmo horário.
2. **Só entende o horário**: não reconhece data, dia da semana, serviço ou placa ("sexta às 10h" vira apenas "10h").
3. **Pode errar**: o modelo é pequeno (1,5 bilhão de parâmetros) e uma frase ambígua pode virar o horário errado. O filtro de instruções maliciosas é uma lista de palavras e pode ser driblado. Por isso a equipe confere o resumo antes de salvar.

## Estrutura do projeto

```text
agente.py            # o agente completo e comentado
teste_ollama.py      # Etapa 2: envia "Olá" ao modelo
requirements.txt     # biblioteca necessária (ollama)
docs/
  fluxo-agente.png   # desenho do fluxo
  fluxo-agente.drawio  # mesmo desenho, editável no diagrams.net
  fluxo-agente.svg
  prints/            # prints dos 3 testes (S, horário ocupado, N)
```

## Ferramentas usadas

Python 3 · Ollama · modelo `qwen2.5:1.5b` (Apache 2.0) · biblioteca `ollama` do Python · draw.io (diagrams.net)
