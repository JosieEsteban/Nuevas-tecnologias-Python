#Diccionario para guardar los cliente del concecionario
clientes = {}

def registrar_cliente():
    cedula = input(str("Ingresa tu N. de cedula"))

#Condicion para evitar doblre registro de clientes

    if cedula in clientes:
        print("El cliente ya está registrado.")
        return

    nombre = input("Ingrese el nombre del cliente: ")
    telefono = input("Ingrese el número de teléfono del cliente: ")

    clientes[cedula] = {
        "nombre": nombre,
        "telefono": telefono,
        "credito": []
    }

    print("Cliente registrado exitosamente.")


#Funcion para registrar un credito a un cliente

def registrar_credito():
    cedula = input("Ingrese el N. de cédula del cliente: ")

    if cedula not in clientes:
        print("El cliente no se encuentra registrado.")
        return

    valor_credito = float(input("Ingrese el monto del crédito: "))
    fecha = input("Ingrese la fecha del crédito (dd/mm/aaaa): ")
    vehiculo_comprado = input("Ingrese la marca y modelo del vehículo: ")

    credito = {
        "valor_credito": valor_credito,
        "fecha": fecha,
        "vehiculo_comprado": vehiculo_comprado
    }

    clientes[cedula]["credito"].append(credito)

    print("El crédito del vehículo fue registrado exitosamente para el cliente con el numero de cedula:", cedula)