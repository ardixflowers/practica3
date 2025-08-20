import os, socket, threading

basededatos = [
    {"nombre": "Luciano Ayala", "nota": 3.75},
    {"nombre": "Geremias Romero", "nota": 9.50},
    {"nombre": "Valentin Giglio", "nota": 5.99},
    {"nombre": "Sebastian Bueno", "nota": 7.00},
]

def modificar_nota(nombre, nota):
    for p in basededatos:
        if p["nombre"] == nombre:
            p["nota"] = float(nota)
            return None
    basededatos.append({"nombre": nombre, "nota": float(nota)})

def obtener_nota(nombre):
    for p in basededatos:
        if p["nombre"] == nombre:
            return p["nota"]
    return None

def procesar_mensaje(mensaje):
    partes = mensaje.split("|")
    modo = partes[0]
    if modo == "MODO1":
        nombre, nota = partes[1], partes[2]
        modificar_nota(nombre, nota)
        return f"Nota actualizada: {nombre} -> {nota}"
    elif modo == "MODO2":
        nombre = partes[1]
        nota = obtener_nota(nombre)
        if nota is not None:
            return f"La nota del alumno {nombre} es {nota}"
        else:
            return "Alumno no encontrado."
    elif modo == "MODO3":
        listado = "\n".join([f"{p['nombre']}: {p['nota']}" for p in basededatos])
        return "Listado de alumnos:\n" + listado
    else:
        return "Conexión finalizada."

def manejar_cliente(conexion, direccion):
    while True:
        data = conexion.recv(1024).decode().strip()
        if not data:
            break
        respuesta = procesar_mensaje(data)
        conexion.sendall((respuesta + "\n").encode())
        if data.startswith("SALIR"):
            break
    conexion.close()

def servidor(host="localhost", port=5001):
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((host, port))
    servidor.listen(5)
    print(f"Servidor B escuchando en {host}:{port}")
    while True:
        conexion, direccion = servidor.accept()
        threading.Thread(target=manejar_cliente, args=(conexion, direccion), daemon=True).start()

servidor()
os.system("pause")
