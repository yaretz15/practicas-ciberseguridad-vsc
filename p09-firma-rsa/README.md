# Práctica 09: Firma Digital y Verificación de Documentos

Herramienta por consola (`encriptamientoAsimetrico.py`) que calcula el hash SHA-256 por bloques de un archivo, genera `firma_documento.bin` con llave privada RSA y verifica si el documento fue alterado.

## Requisitos
* Python 3.x
* `rsa`
* Archivos `public_key1.pem` y `private_key1.pem` en el directorio de ejecución

## Ejecución
    cd p09-firma-rsa
    python encriptamientoAsimetrico.py
