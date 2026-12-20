"""
Tarea Semana 2 - Programación Orientada a Objetos
Programa básico que representa un objeto del mundo real: una cuenta bancaria.
"""


class CuentaBancaria:
    """Representa una cuenta bancaria con titular, número y saldo."""

    def __init__(self, titular, numero_cuenta, saldo_inicial=0.0):
        # Atributos de la clase
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, monto):
        """Suma un monto al saldo si es válido."""
        if monto > 0:
            self.saldo += monto
            print(f"Depósito de ${monto:.2f} realizado con éxito.")
        else:
            print("Error: el monto a depositar debe ser mayor que cero.")

    def retirar(self, monto):
        """Resta un monto del saldo si es válido y hay fondos suficientes."""
        if monto <= 0:
            print("Error: el monto a retirar debe ser mayor que cero.")
        elif monto > self.saldo:
            print("Error: fondos insuficientes.")
        else:
            self.saldo -= monto
            print(f"Retiro de ${monto:.2f} realizado con éxito.")

    def mostrar_informacion(self):
        """Muestra los datos actuales de la cuenta."""
        print("-" * 35)
        print(f"Titular:       {self.titular}")
        print(f"N.º de cuenta: {self.numero_cuenta}")
        print(f"Saldo actual:  ${self.saldo:.2f}")
        print("-" * 35)


# Programa principal
if __name__ == "__main__":
    # Creación de dos objetos diferentes a partir de la misma clase
    cuenta1 = CuentaBancaria("Ana Torres", "001-2345", 500.00)
    cuenta2 = CuentaBancaria("Luis Mendoza", "002-6789")

    print("=== Estado inicial ===")
    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()

    print("\n=== Operaciones de la cuenta 1 ===")
    cuenta1.depositar(250.50)
    cuenta1.retirar(100)
    cuenta1.retirar(1000)  # Prueba de fondos insuficientes

    print("\n=== Operaciones de la cuenta 2 ===")
    cuenta2.depositar(300)
    cuenta2.retirar(50)

    print("\n=== Estado final ===")
    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()
