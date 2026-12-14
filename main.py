#Diccionario para guardar los cliente del concecionario
clientes = {}

def registrar_cliente():
    cedula = input(str("Ingresa tu N. de cedula: "))

#Condicion para evitar doblre registro de clientes

    if cedula in clientes:
        print("El cliente ya está registrado.")
        return

    if clientes == {0}:
        print("No hay clientes registrados.")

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

def ver_clientes():
    cedula = input("Ingrese el Numero de cédula del cliente: ")
    if cedula not in clientes:
        print("El cliente solicitado no se encunetra registrado.")
        return

    cliente = clientes[cedula]

    print("Información del cliente:\n")
    print(f"Nombre: {cliente['nombre']}")
    print(f"Teléfono: {cliente['telefono']}")
    print(f"Cantidad de créditos: {len(cliente['credito'])}")


    # Función para consultar los créditos de un cliente

def ver_creditos():
    cedula = input("Ingrese el N. de cédula del cliente: ")

    if cedula not in clientes:
        print("El cliente no se encuentra registrado.")
        return

    # se declara la variable creditos para almacenar los creditos del cliente consultado
    creditos = clientes[cedula]["credito"]

    #la funcion len cuenta la cantidad de creditos que tiene el cliente, si es 0 imprime un mensaje y retorna a la funcion principal
    if len(creditos) == 0:  
        print("El cliente no tiene créditos registrados.")
        return

    print("\n=== CRÉDITOS DEL CLIENTE ===\n")

    #se declara la variable total para almacenar el valor total en caso de querer mostrarlo al final el monto total
    total = 0

    for credito in creditos:
        print(f"Vehículo: {credito['vehiculo_comprado']}")
        print(f"Fecha: {credito['fecha']}")
        print(f"Valor: ${credito['valor_credito']}")

        total = total + credito["valor_credito"]

    print(f"\nTotal financiado: ${total}")

#     ======================================================================

# # Menú principal del concesionario

while True:

    print("\n====== CONCESIONARIO ======\n")
    print("1. Registrar cliente")
    print("2. Registrar crédito")
    print("3. Ver cliente")
    print("4. Ver créditos")
    print("5. Salir\n")

    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            registrar_cliente()

        case "2":
            registrar_credito()

        case "3":
            ver_clientes()

        case "4":
            ver_creditos()

        case "5":
            print("Hasta luego")
            break

        case _:
            print("Opción inválida")


