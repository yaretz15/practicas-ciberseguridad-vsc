# Prácticas de Ciberseguridad (Visual Studio Code)

Repositorio organizado por carpetas cortas para cada práctica de laboratorio desarrollada en Python y Flask.

## Carpetas de Prácticas
* `p01-freq-cesar/` — Criptoanálisis por análisis de frecuencias sobre cifrado César (`analisis.py`)
* `p02-cesar/` — Cifrado y descifrado César por código de carácter (`cesar.py`)
* `p03-vigenere/` — Cifrado y descifrado polialfabético Vigenère (`polialfabetico.py`)
* `p04-clave-vigenere/` — Repetición y ajuste de clave para cifrado polialfabético (`pruebas.py`)
* `p05-hash/` — Funciones hash e integridad de datos con SHA-1 y SHA-256 (`funcioneshash.py`)
* `p06-aes-cbc/` — Cifrado simétrico con AES-256 en modo CBC (`simetricoAES2.py`)
* `p07-chacha20/` — Cifrado simétrico por flujo con ChaCha20 (`simetricochacha.py`)
* `p08-rsa-llaves/` — Generación de llaves asimétricas RSA (`generarLlaves.py`)
* `p09-firma-rsa/` — Firma digital y verificación de documentos (`encriptamientoAsimetrico.py`)
* `p10-cert-x509/` — Generación de certificado digital X.509 autofirmado (`certificado.py`)
* `p11-tls-basico/` — Comunicación segura cliente-servidor con TLS (`servidortls.py`, `clientestls.py`)
* `p12-tls-4096/` — Comunicación segura TLS con llave RSA de 4096 bits (`certificado4096.py`, `servidor4096.py`, `cliente4096.py`)
* `p13-tcp-plano/` — Comunicación cliente-servidor con sockets TCP sin cifrado (`servidor.py`, `cliente.py`)
* `p14-llaves-pem/` — Generación y exportación de llaves RSA en formato PEM (`llavesAsimetricas.py`)
* `p15-flask-firma/` — Aplicación web de firma digital RSA con Flask (`app.py`, `llaves.py`, `templates/index.html`)
