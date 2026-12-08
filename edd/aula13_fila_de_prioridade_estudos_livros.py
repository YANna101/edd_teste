import heapq


class FilaDePrioridade:
    def __init__(self):
        self.fila = []

    
    def inserir(self, prioridade, item):
        heapq.heappush(self.fila, (prioridade, item))
        
        
        
                      
class livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def __lt__(self, other):
        return self.titulo < other.titulo  # Comparação baseada no título do livro
    
    
    
    
if __name__ == "__main__":
    fila = FilaDePrioridade()

    # Inserindo livros na fila de prioridade
    fila.inserir(2, livro("Dom Casmurro", "Machado de Assis"))
    fila.inserir(1, livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry"))
    fila.inserir(3, livro("1984", "George Orwell"))

    # Exibindo os livros na ordem de prioridade
    print("Livros na fila de prioridade:")
    while fila.fila:
        prioridade, livro_atual = heapq.heappop(fila.fila)
        print(f"Prioridade: {prioridade}, Título: {livro_atual.titulo}, Autor: {livro_atual.autor}")

