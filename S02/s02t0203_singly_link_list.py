# Importando clase node
from s02t0201_linkend_list import Node


# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Constructor de la clase de una lista enlazada
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Método de inserción de nodo en la lista
    def append(self, data):
        # Creo el nodo
        new_node = Node(data)

        # Si hay un tail, el nuevo nodo
        # pasa a ser el nuevo tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        # Si no hay un tail
        else:
            self.tail = new_node
            self.head = new_node
        # Se incrementa size en 1
        self.size += 1

    # Insertando en posición intermedia
    # [A->B->C] 0 4
    # [1  2  3]
    # size= 3
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"índice {index} fuera de rango")

        # crear un nuevo nodo
        new_node = Node(data)

        # insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node
            self.size += 1

        # creando variables de control
        # paralas inserciones intermedias
        current = self.head
        prev = None

        # traversal (recorrido)
        while current in not None and position < index:
            prev = current 
            current = current.next
            position += 1
        # llegando a la posicion
        # estoy al final? 
        if current in None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return 
        
        # si llegamos a una posicion intermedia
        #🚧 TODO: pediente de terminar 🚧
            
# 1 Creo función principal
def main():
    # Creando una instancia de una lista enlazada
    my_list = SinglyLinkedList()
    # Agregar elementos a la lista
    my_list.append(30)
    my_list.append(59)
    my_list.append(80)
    my_list.append(100)

    # Recorrer la lista
    current_node = my_list.head
    while current_node:
        print(f"{current_node.data},", end="")
        current_node = current_node.next
    print()


# Evalúo el valor de __name__
if __name__ == "__main__":
    main()