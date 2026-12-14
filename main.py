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

def ver_clientes():
    cedula = input("Ingrese el Numero de cédula del cliente: ")
    if cedula not in clientes:
        print("El cliente solicitado no se encunetra registrado.")
        return

    cliente = clientes[cedula]

    print("Información del cliente:")
    


    # def ver_creditos():
    # documento = input("Ingrese el documento del cliente: ")

    # if documento not in clientes:
    #     print("Cliente no encontrado")
    #     return

    # creditos = clientes[documento]["creditos"]

    # if len(creditos) == 0:
    #     print("El cliente no tiene créditos")
    #     return

    # print("\n=== CRÉDITOS DEL CLIENTE ===")

    # total = 0

    # for credito in creditos:
    #     print(f"Vehículo: {credito['vehiculo']}")
    #     print(f"Valor: ${credito['valor']}")

    #     total += credito["valor"]

    # print(f"Total financiado: ${total}")

#     ======================================================================

# while True:

#     print("\n====== CONCESIONARIO ======")
#     print("1. Registrar cliente")
#     print("2. Registrar crédito")
#     print("3. Ver cliente")
#     print("4. Ver créditos")
#     print("5. Salir")

#     opcion = input("Seleccione una opción: ")

#     match opcion:
#         case "1":
#             registrar_cliente()

#         case "2":
#             registrar_credito()

#         case "3":
#             ver_cliente()

#         case "4":
#             ver_creditos()

#         case "5":
#             print("Hasta luego")
#             break

#         case _:
#             print("Opción inválida")

