# Práctica 11: Comunicación Segura Cliente-Servidor con TLS

Scripts `servidortls.py` y `clientestls.py` para establecer comunicación segura con sockets SSL/TLS e inspeccionar el tráfico cifrado en Wireshark.

## Requisitos
* Python 3.x (módulos estándar `socket` y `ssl`)
* Certificado y llave (`certificado.pem` y `private1.pem`)

## Ejecución
    cd p11-tls-basico
    python servidortls.py
    python clientestls.py
