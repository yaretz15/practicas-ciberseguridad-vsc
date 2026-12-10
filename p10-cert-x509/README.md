# Práctica 10: Generación de Certificado Digital X.509 Autofirmado

Script en Python (`certificado.py`) que genera una llave privada RSA de 2048 bits (`private1.pem`) y un certificado X.509 autofirmado (`certificado.pem`) con vigencia de 365 días y firma SHA-256.

## Requisitos
* Python 3.x
* `cryptography`

## Ejecución
    cd p10-cert-x509
    python certificado.py