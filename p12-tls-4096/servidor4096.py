import socket
import ssl

HOST = '127.0.0.1'
PORT = 4001

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('certificado1.crt', 'llave.key')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print("Esperando conexion segura del cliente TLS")

    while True:
        conexion, _ = servidor.accept()
        with conexion:
            try:
                with contexto.wrap_socket(conexion, server_side=True) as cliente:
                    print("conexion segura", cliente.version())

                    datos = b""
                    while not datos.endswith(b"\n"):
                        parte = cliente.recv(1024)
                        if not parte:
                            break
                        datos += parte

                    mensaje = datos.decode("utf-8").removesuffix("\n")
                    print("Mensaje del cliente:", mensaje)

                    cliente.sendall(b"OK\n")
            except (ConnectionResetError, ssl.SSLError) as e:
                print("Error durante la comunicación TLS:", e)
