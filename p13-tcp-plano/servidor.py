import socket

HOST = '127.0.0.1'
PUERTO = 6000


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PUERTO))
        servidor.listen()
        print(f"Servidor escuchando en {HOST}:{PUERTO}")
        conexion, direccion = servidor.accept()
        with conexion:
            conexion.settimeout(10)
            print(f"Conexión establecida desde {direccion}")
            with conexion.makefile('r', encoding='utf-8') as ingreso:
                linea = ingreso.readline().strip()
                print(f"Mensaje recibido: {linea}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
