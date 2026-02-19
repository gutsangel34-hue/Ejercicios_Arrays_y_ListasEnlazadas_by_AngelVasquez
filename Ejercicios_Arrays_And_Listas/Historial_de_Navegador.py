# Nodo para la lista doble
class Nodo:
    def __init__(self,pagina):
        self.pagina=pagina
        self.anterior=None
        self.siguiente=None
class HistorialNavegador:
    def __init__(self):
        self.actual=None
    def visitar(self,pagina):
        nuevo=Nodo(pagina)
        if self.actual:
            self.actual.siguiente=nuevo
            nuevo.anterior=self.actual
        self.actual=nuevo
        print("Visitando:" , pagina)
    def atras(self):
        if self.actual and self.actual.anterior:
            self.actual = self.actual.anterior
            print("regeresate a:", self.actual.pagina)
    def adelante(self):
        if self.actual and self.actual.siguiente:
            self.actual = self.actual.siguiente
            print("Avanzaste a: ", self.actual.pagina)
historial = HistorialNavegador()
historial.visitar("Google")
historial.visitar("YouTube")
historial.visitar("GitHub")

historial.atras()
historial.adelante()