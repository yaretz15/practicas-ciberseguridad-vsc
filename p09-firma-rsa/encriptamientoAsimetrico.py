import hashlib
import os
import rsa


def obtener_llave_publica():
    with open("public_key1.pem", "rb") as file:
        data = file.read()
    try:
        return rsa.PublicKey.load_pkcs1(data)
    except ValueError:
        return rsa.PublicKey.load_pkcs1_openssl_pem(data)


def obtener_llave_privada():
    with open("private_key1.pem", "rb") as file:
        data = file.read()
    try:
        return rsa.PrivateKey.load_pkcs1(data)
    except ValueError:
        return rsa.PrivateKey.load_pkcs1_openssl_pem(data)


def hash_documento(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for bloque in iter((lambda: file.read(2048)), b""):
            sha.update(bloque)
    return sha.hexdigest().encode("utf-8")


def firmar_documento(documento_path, priv_key):
    if not os.path.exists(documento_path):
        print(f"Error: El archivo '{documento_path}' no existe.\n")
        return

    contenido_hash = hash_documento(documento_path)
    print(f"[DEBUG] Hash al firmar: {contenido_hash}")
    firma = rsa.sign(contenido_hash, priv_key, "SHA-256")

    with open("firma_documento.bin", "wb") as f:
        f.write(firma)
    print("Documento firmado exitosamente. Archivo generado: firma_documento.bin\n")


def verificar_firma(documento_path, pub_key):
    if not os.path.exists(documento_path):
        print(f"Error: El archivo '{documento_path}' no existe.\n")
        return

    if not os.path.exists("firma_documento.bin"):
        print("Error: No se encontró el archivo 'firma_documento.bin'. Debe firmarlo primero.\n")
        return

    contenido_hash = hash_documento(documento_path)
    print(f"[DEBUG] Hash al verificar: {contenido_hash}")

    try:
        with open("firma_documento.bin", "rb") as f:
            firma_documento = f.read()

        rsa.verify(contenido_hash, firma_documento, pub_key)
        print("La firma es VÁLIDA. El documento no ha sido alterado.\n")
    except rsa.VerificationError as e:
        print(f"La firma NO ES VÁLIDA. El documento ha sido modificado. ({e})\n")
    except Exception as e:
        print(f"Error al verificar la firma ({type(e).__name__}): {e}\n")


def mostrar_menu():
    try:
        pub_key = obtener_llave_publica()
        priv_key = obtener_llave_privada()
    except FileNotFoundError as e:
        print(f"Error al cargar las llaves: {e}")
        return
    except Exception as e:
        print(f"Error al parsear las llaves ({type(e).__name__}): {e}")
        return

    while True:
        print("===== MENÚ DE FIRMA DIGITAL =====")
        print("1. Verificar documento")
        print("2. Firmar documento")
        print("3. Salir")
        print("================================")

        opcion = input("Selecciona una opción (1-3): ").strip()

        if opcion == "1":
            ruta = input("Ingresa la ruta o nombre del archivo a verificar: ").strip().strip('"')
            verificar_firma(ruta, pub_key)
        elif opcion == "2":
            ruta = input("Ingresa la ruta o nombre del archivo a firmar: ").strip().strip('"')
            firmar_documento(ruta, priv_key)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor ingresa 1, 2 o 3.\n")


if __name__ == "__main__":
    mostrar_menu()
