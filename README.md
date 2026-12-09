# Prácticas de Ciberseguridad (Visual Studio Code)

Repositorio con los scripts y proyectos desarrollados en Python y Flask para las prácticas de laboratorio de Ciberseguridad.

## Índice de Prácticas
* [Práctica 01: Criptoanálisis por Análisis de Frecuencias](#práctica-01-criptoanálisis-por-análisis-de-frecuencias)
* [Práctica 02: Cifrado y Descifrado César por Código de Carácter](#práctica-02-cifrado-y-descifrado-césar-por-código-de-carácter)
* [Práctica 03: Cifrado y Descifrado Polialfabético Vigenère](#práctica-03-cifrado-y-descifrado-polialfabético-vigenère)
* [Práctica 04: Repetición y Ajuste de Clave para Cifrado Polialfabético](#práctica-04-repetición-y-ajuste-de-clave-para-cifrado-polialfabético)
* [Práctica 05: Funciones Hash e Integridad de Datos (SHA-1 y SHA-256)](#práctica-05-funciones-hash-e-integridad-de-datos-sha-1-y-sha-256)
* [Práctica 06: Cifrado Simétrico con AES-256 (Modo CBC)](#práctica-06-cifrado-simétrico-con-aes-256-modo-cbc)
* [Práctica 07: Cifrado Simétrico por Flujo con ChaCha20](#práctica-07-cifrado-simétrico-por-flujo-con-chacha20)
* [Práctica 08: Generación de Llaves Asimétricas RSA (`generarLlaves.py`)](#práctica-08-generación-de-llaves-asimétricas-rsa-generarllavespy)
* [Práctica 09: Firma Digital y Verificación de Documentos](#práctica-09-firma-digital-y-verificación-de-documentos)
* [Práctica 10: Generación de Certificado Digital X.509 Autofirmado](#práctica-10-generación-de-certificado-digital-x509-autofirmado)
* [Práctica 11: Comunicación Segura Cliente-Servidor con TLS](#práctica-11-comunicación-segura-cliente-servidor-con-tls)
* [Práctica 12: Comunicación Segura TLS con Llave RSA de 4096 Bits](#práctica-12-comunicación-segura-tls-con-llave-rsa-de-4096-bits)
* [Práctica 13: Comunicación Cliente-Servidor con Sockets TCP (Sin Cifrado)](#práctica-13-comunicación-cliente-servidor-con-sockets-tcp-sin-cifrado)
* [Práctica 14: Generación de Llaves Asimétricas RSA (`llavesAsimetricas.py`)](#práctica-14-generación-de-llaves-asimétricas-rsa-llavesasimetricaspy)
* [Práctica 15: Aplicación Web de Firma Digital RSA con Flask](#práctica-15-aplicación-web-de-firma-digital-rsa-con-flask)

---

## Práctica 01: Criptoanálisis por Análisis de Frecuencias
* **Ruta:** `Criptografia/analisis.py`
* **Descripción:** Lee un archivo de texto, normaliza caracteres y acentos, calcula la frecuencia de cada letra, genera una gráfica de barras con `matplotlib`, identifica la letra moda y prueba posibles llaves de desplazamiento César asumiendo letras frecuentes (`'a'` y `'e'`).
* **Ejecución:**
  ```bash
  python Criptografia/analisis.py

  Práctica 02: Cifrado y Descifrado César por Código de Carácter
Ruta: Criptografia/cesar.py

Descripción: Cifra y descifra mensajes sumando o restando una llave numérica entera directamente sobre el código de carácter (ord() y chr()).

Ejecución:

Bash
python Criptografia/cesar.py
Práctica 03: Cifrado y Descifrado Polialfabético Vigenère
Ruta: Criptografia/polialfabetico.py

Descripción: Implementa cifrado y descifrado tipo Vigenère con menú interactivo (1. Encriptar, 2. Desencriptar, 3. Salir), conservando mayúsculas/minúsculas y caracteres no alfabéticos.

Ejecución:

Bash
python Criptografia/polialfabetico.py
Práctica 04: Repetición y Ajuste de Clave para Cifrado Polialfabético
Ruta: Criptografia/pruebas.py

Descripción: Repite y recorta una clave corta ("perro") hasta igualar exactamente la longitud del mensaje ("holii merry cristmas") y muestra las longitudes resultantes.

Ejecución:

Bash
python Criptografia/pruebas.py
Práctica 05: Funciones Hash e Integridad de Datos (SHA-1 y SHA-256)
Ruta: las primeras/funcioneshash.py

Descripción: Calcula resúmenes SHA-1 y SHA-256 de una cadena de texto y obtiene la huella digital SHA-256 de un archivo binario (Firefly.png).

Ejecución:

Bash
python "las primeras/funcioneshash.py"
Práctica 06: Cifrado Simétrico con AES-256 (Modo CBC)
Ruta: las primeras/simetricoAES2.py

Descripción: Cifra y descifra un mensaje en bytes usando AES-256 en modo CBC con vector de inicialización aleatorio e implementando relleno y desrelleno ANSI X.923.

Ejecución:

Bash
python "las primeras/simetricoAES2.py"
Práctica 07: Cifrado Simétrico por Flujo con ChaCha20
Ruta: las primeras/simetricochacha.py

Descripción: Cifra y descifra un mensaje mediante el cifrado de flujo ChaCha20 con llave de 256 bits y nonce aleatorio de 128 bits sin necesidad de relleno de bloques.

Ejecución:

Bash
python "las primeras/simetricochacha.py"
Práctica 08: Generación de Llaves Asimétricas RSA (generarLlaves.py)
Ruta: las primeras/generarLlaves.py

Descripción: Genera un par de llaves RSA de 2048 bits y las guarda en formato PKCS#1 PEM (public_key1.pem y private_key1.pem).

Ejecución:

Bash
python "las primeras/generarLlaves.py"
Práctica 09: Firma Digital y Verificación de Documentos
Ruta: las primeras/encriptamientoAsimetrico.py

Descripción: Menú por consola para firmar archivos calculando su hash SHA-256 por bloques y generando firma_documento.bin, o verificar si un documento fue alterado.

Ejecución:

Bash
python "las primeras/encriptamientoAsimetrico.py"
Práctica 10: Generación de Certificado Digital X.509 Autofirmado
Ruta: tls/certificado.py

Descripción: Genera una llave privada RSA de 2048 bits (private1.pem) y un certificado X.509 autofirmado (certificado.pem) con vigencia de 365 días y firma SHA-256.

Ejecución:

Bash
python tls/certificado.py
Práctica 11: Comunicación Segura Cliente-Servidor con TLS
Ruta: tls/servidortls.py y tls/clientestls.py

Descripción: Establece un canal seguro con sockets SSL/TLS entre servidor y cliente para transmitir un mensaje cifrado y observar el tráfico en Wireshark.

Ejecución:

Bash
python tls/servidortls.py
python tls/clientestls.py
Práctica 12: Comunicación Segura TLS con Llave RSA de 4096 Bits
Ruta: tls/certificado4096.py, tls/servidor4096.py y tls/cliente4096.py

Descripción: Variante con llave RSA de 4096 bits (certificado1.crt y llave.key), servidor en bucle continuo (while True) y envío de mensajes interactivos por consola.

Ejecución:

Bash
python tls/certificado4096.py
python tls/servidor4096.py
python tls/cliente4096.py
Práctica 13: Comunicación Cliente-Servidor con Sockets TCP (Sin Cifrado)
Ruta: tls/servidor.py y tls/cliente.py

Descripción: Envío y recepción de mensajes mediante sockets TCP (SOCK_STREAM) en el puerto 6000 sin cifrado TLS para contrastar el tráfico en texto plano en Wireshark.

Ejecución:

Bash
python tls/servidor.py
python tls/cliente.py
Práctica 14: Generación de Llaves Asimétricas RSA (llavesAsimetricas.py)
Ruta: las primeras/llavesAsimetricas.py

Descripción: Script de generación y exportación de llaves RSA en formato PEM (public_key.pem y private_key.pem).

Ejecución:

Bash
python "las primeras/llavesAsimetricas.py"
Práctica 15: Aplicación Web de Firma Digital RSA con Flask
Ruta: proyectoFLASK/llaves.py, proyectoFLASK/app.py y proyectoFLASK/templates/index.html

Descripción: Aplicación web en Flask que permite subir un archivo para firmar y descargar firma_documento.bin, o verificar un documento junto con su firma .bin desde el navegador.

Ejecución:

Bash
python proyectoFLASK/app.py