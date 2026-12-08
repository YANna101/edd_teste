class FilaDePrioridade:
    def __init__(self):
        self.itens = []

    def esta_vazia(self):
        return len(self.itens) == 0

    def inserir(self, item):
        self.itens.append(item)

    def remover(self):
        if self.esta_vazia():
            raise Exception("A fila está vazia.")
        else:
            # Encontrar o item com a maior prioridade (menor valor)
            maior_prioridade = min(self.itens, key=lambda x: x[1])
            self.itens.remove(maior_prioridade)
            return maior_prioridade[0]

    def tamanho(self):
        return len(self.itens)

    def mostrar_fila(self):
        return [item[0] for item in sorted(self.itens, key=lambda x: x[1])]
    
    
if __name__ == "__main__":
    fila = FilaDePrioridade()
    fila.inserir(("Tarefa 1", 3))
    fila.inserir(("Tarefa 2", 1))
    fila.inserir(("Tarefa 3", 2))

    print("Fila de Prioridade:", fila.mostrar_fila())
    print("Removendo item com maior prioridade:", fila.remover())
    print("Fila de Prioridade após remoção:", fila.mostrar_fila())  
    