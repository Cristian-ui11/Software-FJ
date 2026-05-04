import logging

# Configuración del Logger
logging.basicConfig(
    filename='hotel.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class HotelError(Exception):
    """Clase base para excepciones del hotel"""
    pass

class ReservaInvalidaError(HotelError):
    """Se lanza cuando los datos de la reserva son incorrectos"""
    pass

class ServicioNoDisponibleError(HotelError):
    """Se lanza cuando un servicio ya está ocupado"""
    pass

class Reserva:
    def __init__(self, cliente, servicio, duracion_dias):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion_dias = duracion_dias
        self.estado = "Pendiente"

    def confirmar_reserva(self):
        try:
            if self.duracion_dias <= 0:
                raise ReservaInvalidaError("La duración debe ser mayor a 0 días")
            
            self.estado = "Confirmada"
            logging.info(f"Reserva Confirmada: Cliente {self.cliente.nombre} - Servicio {self.servicio.nombre}")
            print(f"Reserva para {self.cliente.nombre} confirmada con éxito.")
            
        except ReservaInvalidaError as e:
            logging.error(f"Error en validación: {e}")
            self.estado = "Fallida"
            print(f"Error: {e}")
            
        finally:
            print("Proceso de confirmación finalizado")

    def cancelar_reserva(self):
        self.estado = "Cancelada"
        logging.warning(f"Reserva Cancelada: Cliente {self.cliente.nombre}")

# Simulación de datos (Integrando lo de tus compañeros)
class MockCliente: 
    def __init__(self, nombre): self.nombre = nombre

class MockServicio: 
    def __init__(self, nombre): self.nombre = nombre

clientes = [MockCliente(f"Usuario {i}") for i in range(1, 11)]
habitacion = MockServicio("Habitación Suite")

print("-- Iniciando simulación de 10 operaciónes --")

for i in range(10):
    print(f"\nOperación #{i+1}")
    try:
        # Simulamos un error en la operación 5 para probar el sistema
        dias = 3 if i != 4 else -1 
        
        nueva_reserva = Reserva(clientes[i], habitacion, dias)
        nueva_reserva.confirmar_reserva()
        
    except Exception as e:
        logging.critical(f"Error inesperado en operación {i+1}: {e}")
        print("Sucedió un error crítico, pero el sistema sigue funcionando")

print("\n-- Simulación Finalizada. Revisa 'hotel.log' para ver el historial --")