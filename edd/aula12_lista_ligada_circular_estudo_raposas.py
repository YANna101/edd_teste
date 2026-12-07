from aula12_lista_circular import ListaLigadaCircularOrdenada
from no3 import no

class raposa:
    def __init__(self, nome , especie):
        self.nome = nome
        self.especie = especie
        self.proximo = None
        
        
        
        
        
class no:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
        
        
        
        
        
        
        
        
class raposa:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def __str__(self):
        return f"{self.nome} ({self.especie})"
class lisstaligadacicular:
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
                    
                    
            
                                
if __name__ == "__main__":
    lista_raposas = lisstaligadacicular()
    raposa1 = raposa("Raposa Vermelha", "Vulpes vulpes")
    raposa2 = raposa("Raposa do Ártico", "Vulpes lagopus")
    raposa3 = raposa("Raposa Cinzenta", "Urocyon cinereoargenteus")  
    
    lista_raposas.append(raposa1)
    lista_raposas.append(raposa2)
    lista_raposas.append(raposa3)
    lista_raposas.display()
        
     
                
        
             