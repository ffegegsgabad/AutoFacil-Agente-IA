# ==============================================================
#  ETAPA 2 - Testar a IA
#  Envia "Olá" para o modelo e mostra a resposta na tela.
#  Se aparecer uma resposta, o Ollama e o modelo estão funcionando.
# ==============================================================

import ollama

resposta = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "Olá"}],
)

print("Resposta do modelo:")
print(resposta["message"]["content"])
