import heapq

class FilaDePrioridade:
    def __init__(self):
        self.fila = []

    # Aceita prioridade e o nome do planeta (evita o TypeError anterior)
    def inserir(self, prioridade, planeta):
        heapq.heappush(self.fila, (prioridade, planeta))

    def remover(self):
        if not self.esta_vazia():
            return heapq.heappop(self.fila)
        return None

    def esta_vazia(self):
        return len(self.fila) == 0

# --- Testando a fila de planetas ---
fila_planetas = FilaDePrioridade()

# Inserindo fora de ordem (prioridade = posição a partir do Sol)
fila_planetas.inserir(4, "Marte")
fila_planetas.inserir(1, "Mercúrio")
fila_planetas.inserir(6, "Saturno")
fila_planetas.inserir(3, "Terra")
fila_planetas.inserir(2, "Vênus")
fila_planetas.inserir(5, "Júpiter")

print("Ordem de estudo dos planetas (do mais próximo ao mais distante do Sol):")
while not fila_planetas.esta_vazia():
    posicao, planeta = fila_planetas.remover()
    print(f"{posicao}º lugar: {planeta}")
