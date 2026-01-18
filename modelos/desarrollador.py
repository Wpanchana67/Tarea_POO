from modelos.empleado import Empleado

# Clase Derivada: Aplicando Herencia
class Desarrollador(Empleado):
    def __init__(self, nombre, sueldo, lenguaje):
        # Heredamos atributos del padre
        super().__init__(nombre, sueldo)
        self.lenguaje = lenguaje

    # Polimorfismo: Sobrescribimos el método para que se comporte diferente
    def calcular_pago(self):
        bono = 200
        return self._sueldo + bono

    def mostrar_informacion(self):
        return f"Desarrollador: {self.nombre} | Lenguaje: {self.lenguaje} | Pago Total: {self.calcular_pago()}"
