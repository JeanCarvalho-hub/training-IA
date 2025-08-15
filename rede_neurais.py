import math
import random

# Função de ativação Sigmoid
def sigmoid(x):
    return 1 / (1 + math.exp(-x))

# Classe da Rede Neural
class RedeNeural:
    def __init__(self, num_entradas, num_neuronios_ocultos):
        self.num_entradas = num_entradas
        self.num_neuronios_ocultos = num_neuronios_ocultos

        # Inicializa os pesos e bias para a camada oculta
        self.pesos_ocultos = [[random.uniform(-1, 1) for _ in range(num_entradas)] for _ in range(num_neuronios_ocultos)]
        self.bias_ocultos = [random.uniform(-1, 1) for _ in range(num_neuronios_ocultos)]

        # Inicializa os pesos e bias para a camada de saída
        self.pesos_saida = [random.uniform(-1, 1) for _ in range(num_neuronios_ocultos)]
        self.bias_saida = random.uniform(-1, 1)

    def feedforward(self, entrada):
        # Processa a camada oculta
        self.saidas_ocultas = [sigmoid(sum(entrada[j] * self.pesos_ocultos[i][j] for j in range(self.num_entradas)) + self.bias_ocultos[i]) for i in range(self.num_neuronios_ocultos)]
        
        # Processa a saída final
        saida_final = sigmoid(sum(self.saidas_ocultas[i] * self.pesos_saida[i] for i in range(self.num_neuronios_ocultos)) + self.bias_saida)

        return saida_final

# Criando a rede neural para análise de notas (4 notas)
rede = RedeNeural(num_entradas=4, num_neuronios_ocultos=3)

# Testando com suas notas
notas = [10, 8, 6, 9]  # Substitua pelas suas notas
saida = rede.feedforward(notas)

# Definindo aprovação ou reprovação
if saida >= 0.5:
    print(f"Saída da rede: {saida:.5f} ✅ Você passou de ano! 🎉")
else:
    print(f"Saída da rede: {saida:.5f} ❌ Infelizmente, você foi reprovado. 😞")
