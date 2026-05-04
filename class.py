from datetime import datetime

# Clase base para todos los errores relacionados con clientes
class ErrorCliente(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)  # Llama al constructor de Exception
        self.mensaje = mensaje     # Guarda el mensaje del error


# Excepción específica para errores en el ID
class ErrorIdInvalido(ErrorCliente):
    pass


# Excepción específica para errores en el nombre
class ErrorNombreInvalido(ErrorCliente):
    pass


# Excepción específica para errores en la edad
class ErrorEdadInvalida(ErrorCliente):
    pass

class Cliente:
    def __init__(self,id, nombre, edad):
        if not isinstance(id, int): #Isinstance: para pedir el dato especifico INT/SRT/FLOOT
            raise ErrorIdInvalido("El ID solo permite números enteros")
        if id <= 0:
            raise ErrorIdInvalido("El ID no es válido")
    
        if not isinstance(nombre, str):
            raise ErrorNombreInvalido("El nombre solo debe contener letras")
        if nombre.strip() == "": #.strip: nos ayuda a eliminar los espacios en blanco
            raise ErrorNombreInvalido("El nombre no es válido")
        if not nombre.replace(" ", "").isalpha(): #.isalpha: para validar si todos los caracteres son letras
            #.Replace: Reemplaza los espacios por vacío para validar solo letras
            raise ErrorNombreInvalido(f"El nombre no es válido") 
        
        if not isinstance(edad, int):
            raise ErrorEdadInvalida("La edad solo permite números enteros")
        if edad < 18:
            raise ErrorEdadInvalida("La edad debe ser mayor o igual a 18")
        
        self._id = id
        self._nombre = nombre
        self._edad = edad
        
    @property #convierte los metodos de la clase en atributos
    def id(self):
        return self._id
    @property
    def nombre(self):
        return self._nombre
    @property
    def edad(self):
        return self._edad
    

    @id.setter #Para definir un meotodo que modificar un atributo privado
    def id(self, nuevo_id):
        if not isinstance(nuevo_id, int):
            raise ErrorIdInvalido("El ID solo permite números enteros")
        if nuevo_id <= 0:
            raise ErrorIdInvalido("El ID no es válido")
        self._id = nuevo_id
        
    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not isinstance(nuevo_nombre, str):
            raise ErrorNombreInvalido("El nombre solo debe contener letras")
        if nuevo_nombre.strip() == "": 
            raise ErrorNombreInvalido("El nombre no es válido")
        if not nuevo_nombre.replace(" ", "").isalpha():
            raise ErrorNombreInvalido("El nombre no es válido") 
        self._nombre = nuevo_nombre
        
    @edad.setter
    def edad(self, nueva_edad):
        if not isinstance(nueva_edad, int):
            raise ErrorEdadInvalida("La edad solo permite números enteros")
        if nueva_edad < 18:
            raise ErrorEdadInvalida("La edad debe ser mayor o igual a 18")
        self._edad = nueva_edad
        


clientes_validos = []
while True:
    print("\n--- MENÚ ---")
    print("1. Registrar cliente")
    print("2. Modificar cliente")
    print("3. Ver clientes")
    print("4. Salir")
    
    while True:
        opcion = input("Seleccione una opción (1-4): ")
        if opcion.isdigit() and opcion in ["1", "2", "3", "4"]:
            break
        else:
            print("Error: debe ingresar un número del 1 al 4")

    if opcion == "1":
        while True:
            try:
                id = int(input("Ingrese ID: "))       
                for c in clientes_validos:
                    if c.id == id:
                        raise ErrorCliente("El ID ya está registrado")
                    
                nombre = input("Ingrese nombre: ")
                edad = int(input("Ingrese edad: "))
                
                cliente = Cliente(id, nombre, edad)
            
                
            except ValueError:
                print("Error: ID y edad deben ser números enteros")
                
            except ErrorCliente as error:
                # Captura cualquier error personalizado
                hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"Error: {error.mensaje}")
                
                with open("log.txt","a") as archivo:
                    archivo.write(f"[ERROR] {hora} - {error.mensaje}\n")
                    
            else:
                # SOLO se ejecuta si NO hubo error
                hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print("Cliente registrado correctamente")
                
                with open("log.txt","a") as archivo:
                    archivo.write(f"[INFO] {hora} - Cliente creado: {nombre} (ID: {id})\n")
                    
                clientes_validos.append(cliente)
                break
            
            finally:
                # SIEMPRE se ejecuta (haya error o no)
                print("Intento de registro procesado")
                
    elif opcion == "2":
        while True:
            try:
                if not clientes_validos:
                    print("No hay clientes registrados para modificar")
                    break
                
                id_buscar = int(input("Ingrese el ID del cliente a modificar: "))

                cliente_encontrado = None
                for cliente in clientes_validos:
                    if cliente.id == id_buscar:
                        cliente_encontrado = cliente
                        break

                if not cliente_encontrado:
                    print("Cliente no encontrado")
                    break #vuelve al menu

                print("Cliente encontrado")

                campo = input("¿Qué desea modificar? (nombre/edad): ")
                # 
                if campo.lower() == "nombre":
                    nuevo_nombre = input("Ingrese nuevo nombre: ")
                    cliente_encontrado.nombre = nuevo_nombre
                    
                elif campo.lower() == "edad":
                    nueva_edad = int(input("Ingresa la nueva edad: "))
                    cliente_encontrado.edad = nueva_edad
                
                else:
                    raise ErrorCliente("Opcion inválida")
            except ValueError:
                print("Error: ID o edad inválido")
            
            except ErrorCliente as error:
                print(f"Error: {error.mensaje}")

                hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("log.txt", "a") as archivo:
                    archivo.write(f"[ERROR] {hora} - {error.mensaje}\n")

            else:
                print("Datos actualizados correctamente")

                hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("log.txt", "a") as archivo:
                    archivo.write(f"[INFO] {hora} - Cliente modificado: {cliente_encontrado.nombre}\n")
                    break  #sale cuando todo sale bien
            finally:
                print("Intento de modificación procesado\n")
                
    elif opcion == "3":
        if not clientes_validos:
            print("No hay clientes registrados")
        else:
            print("\n--- LISTA DE CLIENTES ---")
            for cliente in clientes_validos:
                print(f"ID: {cliente.id} | Nombre: {cliente.nombre} | Edad: {cliente.edad}")
                
    elif opcion == "4":
        print("Saliendo del sistema...")
        break