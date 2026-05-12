from abc import ABC, abstractmethod


# Clase abstracta
class MetodoPago(ABC):

    @abstractmethod
    def procesar_pago(self, monto):
        pass


# Subclase TarjetaCredito
class TarjetaCredito(MetodoPago):

    def __init__(self, numero_tarjeta, fecha_expiracion, codigo_seguridad):
        self.numero_tarjeta = numero_tarjeta
        self.fecha_expiracion = fecha_expiracion
        self.codigo_seguridad = codigo_seguridad

    def validar_tarjeta(self):
        if len(self.numero_tarjeta) != 16:
            raise ValueError("Número de tarjeta inválido.")

        if len(self.codigo_seguridad) != 3:
            raise ValueError("Código de seguridad inválido.")

        return True

    def procesar_pago(self, monto):
        try:
            self.validar_tarjeta()
            print("=== Pago con Tarjeta de Crédito ===")
            print(f"Procesando pago de ${monto:.2f}")
            print("Pago realizado correctamente.\n")

        except ValueError as error:
            print(f"Error en el pago: {error}\n")


# Subclase Paypal
class Paypal(MetodoPago):

    def __init__(self, correo_electronico, saldo):
        self.correo_electronico = correo_electronico
        self.saldo = saldo

    def procesar_pago(self, monto):
        try:
            print("=== Pago con PayPal ===")

            if monto > self.saldo:
                raise ValueError("Saldo insuficiente en PayPal.")

            self.saldo -= monto

            print(f"Pago de ${monto:.2f} realizado correctamente.")
            print(f"Saldo restante: ${self.saldo:.2f}\n")

        except ValueError as error:
            print(f"Error en el pago: {error}\n")


# Programa principal

# Tarjeta válida
tarjeta1 = TarjetaCredito(
    "1234567812345678",
    "12/28",
    "123"
)

# Tarjeta inválida
tarjeta2 = TarjetaCredito(
    "12345",
    "10/25",
    "12"
)

# Cuenta PayPal
paypal1 = Paypal(
    "usuario@gmail.com",
    500
)

# Pruebas de pagos
tarjeta1.procesar_pago(150)

tarjeta2.procesar_pago(200)

paypal1.procesar_pago(100)

paypal1.procesar_pago(450)