import os, socket, threading

def verificar_nota(nota):
    try:
        nota_format = float(nota)
    except ValueError:
        return False, "Error: Formato inválido. La nota debe ser un número."
    if nota_format < 0 or nota_format > 10:
        return False, "Error: La nota debe estar entre 0 y 10."
    return True, "Formato aprobado."

def verificar_nombre(nombre):
    if not nombre.strip():
        return False, "Error: El nombre no puede estar vacío."
    if not nombre.replace(" ", "").isalpha():
        return False, "Error: El nombre solo puede contener letras y espacios."
    return True, "Nombre válido."

def conexion_servidor(mensaje):
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(("localhost", 5001))
    cliente.sendall(mensaje.encode())
    respuesta = cliente.recv(4096).decode()
    cliente.close()
    return respuesta

def manejar_cliente(conexion, direccion):
    while True:
        data = conexion.recv(1024).decode().strip()
        if not data:
            break
        partes = data.split("|")
        modo = partes[0]
        if modo == "MODO1":
            nombre, nota = partes[1], partes[2]
            #formato nombre
            valido_nombre, msg_nombre = verificar_nombre(nombre)
            if not valido_nombre:
                respuesta = msg_nombre
            else:
                #formato nota
                valido_nota, msg_nota = verificar_nota(nota)
                if not valido_nota:
                    respuesta = msg_nota
                else:
                    respuesta = conexion_servidor(f"MODO1|{nombre}|{nota}\n")
        elif modo == "MODO2":
            nombre = partes[1]
            #formato nombre
            valido_nombre, msg_nombre = verificar_nombre(nombre)
            if not valido_nombre:
                respuesta = msg_nombre
            else:
                respuesta = conexion_servidor(f"MODO2|{nombre}\n")
        elif modo == "MODO3":
            respuesta = conexion_servidor("MODO3\n")
        else:
            respuesta = "Conexión finalizada."
            conexion.sendall(respuesta.encode())
            break
        conexion.sendall((respuesta + "\n").encode())

    conexion.close()

def servidor(host="localhost", port=5000):
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((host, port))
    servidor.listen(5)
    print(f"Servidor A escuchando en {host}:{port}")
    while True:
        conexion, direccion = servidor.accept()
        threading.Thread(target=manejar_cliente, args=(conexion, direccion), daemon=True).start()

servidor()
os.system("pause")
