import heapq

class Planeta:
    def __init__(self, nome, distancia):
        self.nome = nome
        self.distancia = distancia

    def __lt__(self, other):
        return self.distancia < other.distancia




class FilaDePrioridade:
    def __init__(self):
        self.heap = []

    def inserir(self, planeta):
        heapq.heappush(self.heap, planeta)

    def remover(self):
        return heapq.heappop(self.heap)

    def esta_vazia(self):
        return len(self.heap) == 0

    def tamanho(self):
        return len(self.heap)
    
    
    
if __name__ == "__main__":
    fila = FilaDePrioridade()

    # Inserindo planetas na fila de prioridade
    fila.inserir(Planeta("Mercúrio", 57.9))
    fila.inserir(Planeta("Vênus", 108.2))
    fila.inserir(Planeta("Terra", 149.6))
    fila.inserir(Planeta("Marte", 227.9))
    fila.inserir(Planeta("Júpiter", 778.3))
    fila.inserir(Planeta("Saturno", 1427.0))
    fila.inserir(Planeta("Urano", 2871.0))
    fila.inserir(Planeta("Netuno", 4497.1))

    # Removendo planetas da fila de prioridade e imprimindo-os
    while not fila.esta_vazia():
        planeta = fila.remover()
        print(f"Planeta: {planeta.nome}, Distância: {planeta.distancia} milhões de km")