# Importar el elemento Node
from s02t0201_Linked_list import Node

# Empezar la definicion de stack
class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0

    # Verifica si esta vacia
    # Si el stack esta vacio debe retornar verdadero
    def is_empty(self):
        return self.size == 0

    # Metodo Push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Metodo Pop
    def pop(self):
        # Si esta vacio el stack, retorna None
        if self.is_empty():
            return None
        # Tomo el dato del nodo superior, muevo el top al siguiente nodo y disminuyo el tamaño
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value 

    # Metodo Peek
    # La operacion peek retorna el valor del nodo superior sin eliminarlo del stack
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data
    
    # Borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    # Retornamos el tamaño del la pila
    def get_size(self):
        return self.size

    # Metodo para imprimir la pila
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)
        
# Crear una funcion para probar la clase Stack
def main():
    #Creo el stack
    book_stack = Stack()
    # Agrego elementos al stack
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño cerdo capitalista")
    book_stack.push("Money Coach")
    book_stack.push("Padre rico, padre pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales") 
    print("debes leer los siguientes libros en el siguiente orden:") 
    while not book_stack.is_empty():
        print(book_stack.pop())

#    
if __name__ == "__main__":
    main()