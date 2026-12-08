class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.proximo = None
        self.anterior = None


class BibliotecaCircular:
    def __init__(self):
        self.inicio = None

    def inserir_final(self, titulo, autor):
        novo_livro = Livro(titulo, autor)

        if self.inicio is None:
            self.inicio = novo_livro
            novo_livro.proximo = novo_livro
            novo_livro.anterior = novo_livro
            return

        ultimo = self.inicio.anterior

        novo_livro.proximo = self.inicio
        self.inicio.anterior = novo_livro
        novo_livro.anterior = ultimo
        ultimo.proximo = novo_livro

    def exibir_avancando(self):
        if self.inicio is None:
            print("A biblioteca está vazia.")
            return

        print("--- Ordem Normal (Próximo) ---")
        atual = self.inicio
        while True:
            print(f"Título: {atual.titulo} | Autor: {atual.autor}")
            atual = atual.proximo
            if atual == self.inicio:
                break

    def exibir_voltando(self):
        if self.inicio is None:
            print("A biblioteca está vazia.")
            return

        print("\n--- Ordem Inversa (Anterior) ---")
        ultimo = self.inicio.anterior
        atual = ultimo
        while True:
            print(f"Título: {atual.titulo} | Autor: {atual.autor}")
            atual = atual.anterior
            if atual == ultimo:
                break


# Testando a estrutura
biblioteca = BibliotecaCircular()

biblioteca.inserir_final("Dom Casmurro", "Machado de Assis")
biblioteca.inserir_final("1984", "George Orwell")
biblioteca.inserir_final("O Senhor dos Anéis", "J.R.R. Tolkien")

biblioteca.exibir_avancando()
biblioteca.exibir_voltando()
