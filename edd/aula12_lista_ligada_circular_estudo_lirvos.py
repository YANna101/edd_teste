from no3 import no
from aula12_lista_circular import ListaLigadaCircularOrdenada
class lirvos:
    def __init__(self, nome, autor, genero, proximo=None):
        self.nome = nome
        self.autor = autor
        self.genero = genero
        self.proximo = proximo

    def __str__(self):
        return f"{self.nome} ({self.autor}, {self.genero})" 
    
    
    
    
class no:
    def __init__(self, data):
        self.data = data
        self.next = None
        
        
        
        
        
        
        class ListaLigadaCircular:
            def __init__(self):
                self.head = None

            def is_empty(self):
                return self.head is None

            def append(self, data):
                new_node = no(data)
                if self.is_empty():
                    self.head = new_node
                    new_node.next = self.head
                else:
                    current = self.head
                    while current.next != self.head:
                        current = current.next
                    current.next = new_node
                    new_node.next = self.head

            def display(self):
                if self.is_empty():
                    print("A lista está vazia.")
                else:
                    current = self.head
                    while True:
                        print(current.data, end=" -> ")
                        current = current.next
                        if current == self.head:
                            break
                    print("(voltando ao início)")
        
        
        
        if __name__ == "__main__":
            lista_lirvos = ListaLigadaCircular()
            lirvo1 = lirvos("O Senhor dos Anéis", "J.R.R. Tolkien", "Fantasia")
            lirvo2 = lirvos("1984", "George Orwell", "Distopia")
            lirvo3 = lirvos("O Pequeno Príncipe", "Antoine de Saint-Exupéry", "Infantil")  
            
            lista_lirvos.append(lirvo1)
            lista_lirvos.append(lirvo2)
            lista_lirvos.append(lirvo3)
            
                
                
                
                
                #fazer uma lista duplamente ligada circular de lirvos, com os atributos nome, autor e genero.
            
           
        class no:
            def __init__(self, data):
                self.data = data
                self.next = None
                self.prev = None
                
                
                
                
                
                
class ListaLigadaCircularDupla:
            def __init__(self):
                self.head = None

            def is_empty(self):
                return self.head is None

            def append(self, data):
                new_node = no(data)
                if self.is_empty():
                    self.head = new_node
                    new_node.next = self.head
                    new_node.prev = self.head
                else:
                    current = self.head
                    while current.next != self.head:
                        current = current.next
                    current.next = new_node
                    new_node.prev = current
                    new_node.next = self.head
                    self.head.prev = new_node

            def display(self):
                if self.is_empty():
                    print("A lista está vazia.")
                else:
                    current = self.head
                    while True:
                        print(current.data, end=" <-> ")
                        current = current.next
                        if current == self.head:
                            break
                    print("(voltando ao início)")  
                    
                    
                    
class lirvos:
    def __init__(self, nome, autor, genero):
        self.nome = nome
        self.autor = autor
        self.genero = genero

    def __str__(self):
        return f"{self.nome} ({self.autor}, {self.genero})"
    
    
    
    
    
    
    if __name__ == "__main__":
        lista_lirvos_dupla = ListaLigadaCircularDupla()
        lirvo1 = lirvos("O Senhor dos Anéis", "J.R.R. Tolkien", "Fantasia")
        lirvo2 = lirvos("1984", "George Orwell", "Distopia")
        lirvo3 = lirvos("O Pequeno Príncipe", "Antoine de Saint-Exupéry", "Infantil")  
        
        lista_lirvos_dupla.append(lirvo1)
        lista_lirvos_dupla.append(lirvo2)
        lista_lirvos_dupla.append(lirvo3)
        
        lista_lirvos_dupla.display()
                                         