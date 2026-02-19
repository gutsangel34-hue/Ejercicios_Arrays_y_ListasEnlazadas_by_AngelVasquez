class Nodo:
   def __init__(self,nombre):
      self.nombre = nombre
      self.siguiente = None
class Fila:
   def __init__(self):
      self.inicio=None
      self.fin=None
   def llegar_cliente(self,nombre):
      nuevo = Nodo(nombre)
      if self.fin:
         self.fin.siguiente=nuevo
      else:
         self.inicio = nuevo
      
      self.fin = nuevo
      print(nombre, "se unio a la fila")
   def atender_cliente(self):
      if self.inicio:
         print("Atendiendo a:", self.inicio.nombre)
         self.inicio = self.inicio.siguiente
         if self.inicio is None:
            self.fin = None
fila=Fila()
fila.llegar_cliente("Ana")
fila.llegar_cliente("Luis")
fila.llegar_cliente("carlos")
fila.atender_cliente()      
      
    