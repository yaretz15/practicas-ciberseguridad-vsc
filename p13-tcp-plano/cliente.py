import socket
HOST = '127.0.0.1'
PUERTO = 6000

def main():
    mensaje = input("Ingresa el mensaje para enviar al servidor: ")
    with socket.create_connection((HOST, PUERTO), timeout=10) as cliente:
        cliente.sendall((mensaje + '\n').encode('utf-8'))
    print(f"Mensaje enviado al servidor. {mensaje}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")