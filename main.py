from modelos.empleado import Empleado
from modelos.desarrollador import Desarrollador
from servicios.gestion_nomina import procesar_pagos

if __name__ == "__main__":
    # Verificamos el funcionamiento creando instancias (objetos)
    emp = Empleado("Carlos", 1000)
    dev = Desarrollador("Maria", 1200, "Python")

    lista = [emp, dev]
    procesar_pagos(lista)
