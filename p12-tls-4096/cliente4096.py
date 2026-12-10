import socket
import ssl

HOST = '127.0.0.1'
PORT = 4001

contexto = ssl._create_unverified_context()

try:
    mensaje_usuario = input("Escribe el mensaje a enviar: ")
    mensaje = mensaje_usuario + "\n"

    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(conexion, server_hostname=HOST) as cliente:
            print("Conexión realizada con servidor TLS")
            cliente.sendall(mensaje.encode("utf-8"))
            print("Mensaje enviado al servidor TLS")

            respuesta = cliente.recv(1024)
            print("Respuesta del servidor:", respuesta.decode("utf-8").strip())

except Exception as e:
    print("Error al conectar con el servidor TLS:", e)
