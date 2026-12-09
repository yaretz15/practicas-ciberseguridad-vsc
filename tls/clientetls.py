import socket, ssl

HOST = '192.168.6.6'
PORT = 4001

contexto = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE 

with socket.create_connection((HOST, PORT)) as sock:
    with contexto.wrap_socket(sock, server_hostname=HOST) as cliente:
        print("Conectado con versión:", cliente.version())
        cliente.sendall(b"Hola Servidor de compañerita!\n")