# Práctica 15: Aplicación Web de Firma Digital RSA con Flask

Aplicación web en Flask (`app.py`, `llaves.py` y `templates/index.html`) para firmar archivos descargando `firma_documento.bin` y verificar la integridad de documentos desde el navegador usando `public_key1.pem` y `private_key1.pem`.

## Requisitos
* Python 3.x
* `flask`
* `rsa`

## Ejecución
    cd p15-flask-firma
    python app.py