# Clase Base: Aplicando Encapsulación
class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        # Atributo encapsulado (con guion bajo) para proteger el dato
        self._sueldo = sueldo

    def mostrar_informacion(self):
        return f"Nombre: {self.nombre} | Sueldo Base: {self._sueldo}"

    def calcular_pago(self):
        # Este método se usará para el polimorfismo después
        return self._sueldo
