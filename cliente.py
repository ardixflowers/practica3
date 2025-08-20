import os, socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(("localhost", 5000))

print("Bienvenido al gestor de alumnos.")

while True:
    print("Opciones:")
    print(" 1. Registrar/Actualizar nota")
    print(" 2. Consultar nota de un alumno")
    print(" 3. Listar todas las notas")
    print(" 4. Salir")
    opcion = input("> ").strip()
    if opcion == "1":
        print("Ingrese el nombre del alumno:")
        nombre = input("> ")
        print("Ingrese la nota del alumno:")
        nota = input("> ")
        mensaje = f"MODO1|{nombre}|{nota}\n"
        cliente.sendall(mensaje.encode())
    elif opcion == "2":
        print("Ingrese el nombre del alumno:")
        nombre = input("> ")
        mensaje = f"MODO2|{nombre}\n"
        cliente.sendall(mensaje.encode())
    elif opcion == "3":
        mensaje = "MODO3\n"
        cliente.sendall(mensaje.encode())
    elif opcion == "4":
        cliente.sendall("SALIR\n".encode())
        break
    else:
        print("Opción inválida.")
        continue
    respuesta = cliente.recv(4096).decode()
    print(respuesta)

cliente.close()
os.system("pause")
