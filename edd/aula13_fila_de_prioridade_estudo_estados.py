import heapq


class Estado:
    def __init__(self, nome, custo):
        self.nome = nome
        self.custo = custo

    def __lt__(self, outro):
        return self.custo < outro.custo

    def __repr__(self):
        return f"Estado({self.nome}, {self.custo})"
    
    
    
class FilaDePrioridade:
    def __init__(self):
        self.heap = []

    def inserir(self, estado):
        heapq.heappush(self.heap, estado)

    def remover(self):
        return heapq.heappop(self.heap)

    def esta_vazia(self):
        return len(self.heap) == 0

    def tamanho(self):
        return len(self.heap)
    
    
if __name__ == "__main__":
    fila = FilaDePrioridade()

    # Inserindo estados na fila de prioridade
    fila.inserir(Estado("A", 5))
    fila.inserir(Estado("B", 2))
    fila.inserir(Estado("C", 8))
    fila.inserir(Estado("D", 1))

    # Removendo estados da fila de prioridade e imprimindo-os
    while not fila.esta_vazia():
        estado = fila.remover()
        print(f"Estado: {estado.nome}, Custo: {estado.custo}")