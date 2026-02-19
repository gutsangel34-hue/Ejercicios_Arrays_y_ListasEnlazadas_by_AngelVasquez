class Nodo:
    def __init__(self, palabra):
        self.palabra = palabra
        self.siguiente = None


class EditorTexto:
    def __init__(self):
        self.inicio = None

    # Crear el párrafo inicial
    def crear_parrafo(self, texto):
        palabras = texto.split()
        for palabra in reversed(palabras):
            self.insertar_inicio(palabra)

    # Insertar al inicio
    def insertar_inicio(self, palabra):
        nuevo = Nodo(palabra)
        nuevo.siguiente = self.inicio
        self.inicio = nuevo

    # Insertar en una posición específica (simula el cursor)
    def insertar_en_posicion(self, palabra, posicion):
        nuevo = Nodo(palabra)

        if posicion == 0:
            self.insertar_inicio(palabra)
            return

        actual = self.inicio
        contador = 0

        while actual and contador < posicion - 1:
            actual = actual.siguiente
            contador += 1

        if actual:
            nuevo.siguiente = actual.siguiente
            actual.siguiente = nuevo

    # Mostrar texto
    def mostrar(self):
        actual = self.inicio
        while actual:
            print(actual.palabra, end=" ")
            actual = actual.siguiente
        print()
editor = EditorTexto()
editor.crear_parrafo("Hola mundo hermoso")
editor.mostrar()
editor.insertar_inicio("saludos")
editor.mostrar()
editor.insertar_en_posicion("querido", 1)
editor.mostrar()

