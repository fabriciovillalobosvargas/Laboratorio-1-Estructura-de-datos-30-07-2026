class Node:
    def __init__(self, contenido):
        self.data = contenido
        self.next = None #none ==NULL


class ListaSimplementeEnlazada: #Que la cabeza vea al nulo
    def __init__(self):
        self.head = None

    def InsertarAlFinal(self, contenido):
        nuevoNodo = Node(contenido)     #Genera el nodo con el dato
        if self.head is None: #Si la lista está vacia
            self.head = nuevoNodo #El nodo creado se convierte en el primer nodo de la lista
        else:
            actual = self.head #se crea un nodo temporal para recorrer la lista 
            while actual.next is not None: #mientras el siguiente nodo sea nulo
                actual = actual.next #Se recorre la lista  
            actual.next = nuevoNodo #Se agrega el nuevo nodo al final de la lista


    def InsertarAlInicio(self,contenido):
        nuevoNodo = Node(contenido)
        nuevoNodo.next = self.head
        self.head = nuevoNodo


    def InsertarEnPosicion(self, contenido, posicion):
        nuevoNodo=Node(contenido)

        if posicion == 0:
            nuevoNodo.next = self.head
            self.head = nuevoNodo
            return
        actual  =self.head

        for i in range(posicion -1):
            if actual is None: 
                print("La posicion no existe")
                return
            actual = actual.next

        if actual is None:
            print("La posicion no existe")
            return

        nuevoNodo.next = actual.next
        actual.next = nuevoNodo

    def eliminarEnPosicion(self, posicion):
        if self.head is None:
            print("La lista está vacia")
            return

        if posicion == 0:
            self.head = self.head.next
            return

        actual = self.head

        for i in range(posicion - 1):
            if actual is None or actual.next is None:
                print("La posicion no existe")
                return
            actual = actual.next

            if actual.next is None:
                print("La posicion no existe")
                return

            actual.next = actual.next.next


    def eliminarAlInicio(self):
        if self.head is None:
            print("La lista está vacia")
            return
        self.head = self.head.next

    def eliminarAlFinal(self): #Elimina el ultimo nodo de la lista
        if self.head is None:
            print("La lista esta vacia")
            return

        if self.head.next is None:
            self.head = None
            return

        actual = self.head

        while actual.next.next is not None:
            actual = actual.next

        actual.next = None

    def ListaVacia(self):
        return self.head is None

    def BuscarElemento(self, contenido):
        actual = self.head
        posicion = 0

        while actual is not None:
            if actual.data == contenido:
                print("El elemento", contenido, "Se encuentra en la posicion", posicion)
                return
            actual = actual.next

            posicion += 1

        print("El elemento no se encuentra en la lista")


    
    def display(self):
        actual = self.head
        while actual:
            print(actual.data, end=" -> ")
            actual = actual.next
        print("None")

Lista1  = ListaSimplementeEnlazada()
while  True:
    print("\n--------- MENÚ ---------")

    print("1. Insertar al inicio")

    print("2. Insertar al final")

    print("3. Insertar en una posición")

    print("4. Eliminar al inicio")

    print("5. Eliminar al final")

    print("6. Eliminar en una posición")

    print("7. Mostrar la lista")

    print("8. Verificar si la lista está vacía")

    print("9. Buscar un elemento")

    print("0. Salir")


    opcion = int(input("\nSeleccione una opción: "))


    if opcion == 1:

        contenido = int(input("Digite el elemento: "))

        Lista1.InsertarAlInicio(contenido)

        print("Elemento insertado al inicio")


    elif opcion == 2:

        contenido = int(input("Digite el elemento: "))

        Lista1.InsertarAlFinal(contenido)

        print("Elemento insertado al final")


    elif opcion == 3:

        contenido = int(input("Digite el elemento: "))

        posicion = int(input("Digite la posición: "))

        Lista1.InsertarEnPosicion(contenido, posicion)


    elif opcion == 4:

        Lista1.eliminarAlInicio()

        print("Se eliminó el primer elemento")


    elif opcion == 5:

        Lista1.eliminarAlFinal()

        print("Se eliminó el último elemento")


    elif opcion == 6:

        posicion = int(input("Digite la posición: "))

        Lista1.eliminarEnPosicion(posicion)


    elif opcion == 7:

        print("\nLista actual:")

        Lista1.display()


    elif opcion == 8:

        if Lista1.ListaVacia():

            print("La lista está vacía")

        else:

            print("La lista tiene elementos")


    elif opcion == 9:

        contenido = int(input("Digite el elemento que desea buscar: "))

        Lista1.BuscarElemento(contenido)


    elif opcion == 0:

        print("Programa finalizado")

        break


    else:

        print("Opción inválida")
