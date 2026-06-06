class CuentaBancaria:
    """Clase que representa una cuenta bancaria del mundo real."""

    def __init__(self, titular: str, numero_cuenta: str, saldo_inicial: float):
        # Tres atributos requeridos
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    # Método 1: Depositar dinero
    def depositar(self, monto: float) -> None:
        if monto > 0:
            self.saldo += monto
            print(f"Depósito exitoso de ${monto:.2f} realizado por {self.titular}.")
        else:
            print("El monto a depositar debe ser mayor a cero.")

    # Método 2: Mostrar el estado actual de la cuenta
    def mostrar_informacion(self) -> None:
        print(f"\n--- Información de la Cuenta ---")
        print(f"Titular: {self.titular}")
        print(f"Nímero de Cuenta: {self.numero_cuenta}")
        print(f"Saldo Actual: ${self.saldo:.2f}")


# --- Ejecución y verificación del programa ---
if __name__ == "__main__":
    print("Iniciando simulación bancaria...")

    # Creación del Objeto 1
    cuenta1 = CuentaBancaria("Ana López", "001-987654", 500.00)
    cuenta1.mostrar_informacion()
    cuenta1.depositar(150.50)
    cuenta1.mostrar_informacion()

    # Creación del Objeto 2
    cuenta2 = CuentaBancaria("Carlos Pérez", "002-123456", 1000.00)
    cuenta2.mostrar_informacion()
    cuenta2.depositar(200.00)
    cuenta2.mostrar_informacion()
