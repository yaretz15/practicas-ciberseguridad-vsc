# Práctica 12: Comunicación Segura TLS con Llave RSA de 4096 Bits

Incluye `certificado4096.py` (genera `certificado1.crt` y `llave.key` con RSA de 4096 bits), `servidor4096.py` (servidor TLS persistente) y `cliente4096.py` (envío interactivo de mensajes).

## Requisitos
* Python 3.x
* `cryptography`

## Ejecución
    cd p12-tls-4096
    python certificado4096.py
    python servidor4096.py
    python cliente4096.py