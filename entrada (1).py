from abc import ABC, abstractmethod

#  Clase base abstracta
class Persona(ABC):
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar(self):
        pass


#  Clase Cliente
class Cliente(Persona):
    def __init__(self, nombre, documento):
        super().__init__(nombre, documento)
        self.validar()

    def validar(self):
        if not self.nombre:
            raise ValueError("El nombre no puede estar vacío")
        if not self.documento:
            raise ValueError("El documento no puede estar vacío")
        
    def mostrar(self):
        print(f"Nombre: {self.nombre}")
        print(f"Documento: {self.documento}")


#  Lista de clientes
clientes = []


#  Función para registrar cliente
def registrar_cliente():
    try:
        nombre = input("Ingrese nombre: ")
        documento = input("Ingrese documento: ")

        cliente = Cliente(nombre, documento)
        clientes.append(cliente)

        print(" Cliente registrado correctamente")

    except ValueError as e:
        print(" Error:", e)


#  Función para mostrar clientes
def mostrar_clientes():
    if not clientes:
        print("No hay clientes registrados")
    else:
        print("\n Lista de clientes:")
        for cliente in clientes:
            cliente.mostrar()
            print("-----")


#  Inicio del sistema (tu parte también)
def menu():
    while True:
        print("\n--- SISTEMA ---")
        print("1. Registrar cliente")
        print("2. Mostrar clientes")
        print("3. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            mostrar_clientes()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")


# Ejecutar
menu()