import heapq

class lobo:
    def __init__(self, nome, pais, forca):
        self.nome = nome
        self.pais = pais
        self.forca = forca

    def __lt__(self, outro):
        return self.forca < outro.forca

    def __repr__(self):
        return f"Lobo({self.nome}, {self.pais}, {self.forca})"
    
    
class FilaDePrioridade:
    def __init__(self):
        self.heap = []

    def inserir(self, lobo):
        heapq.heappush(self.heap, lobo)

    def remover(self):
        return heapq.heappop(self.heap)

    def esta_vazia(self):
        return len(self.heap) == 0

    def tamanho(self):
        return len(self.heap)
    
if __name__ == "__main__":
    fila = FilaDePrioridade()

    # Inserindo lobos na fila de prioridade
    fila.inserir(lobo("Lobo A", "Brasil", 5))
    fila.inserir(lobo("Lobo B", "Argentina", 2))
    fila.inserir(lobo("Lobo C", "Chile", 8))
    fila.inserir(lobo("Lobo D", "Uruguai", 1))

    # Removendo lobos da fila de prioridade e imprimindo-os
    while not fila.esta_vazia():
        lobo_removido = fila.remover()
        print(f"Lobo: {lobo_removido.nome}, País: {lobo_removido.pais}, Força: {lobo_removido.forca}")