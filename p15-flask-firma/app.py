import hashlib
import io
import os
import rsa
from flask import Flask, flash, redirect, render_template, request, send_file, url_for

app = Flask(__name__)
app.secret_key = "clave_secreta_para_sesiones"

# Cargar llaves generadas
def cargar_llaves():
    with open("public_key1.pem", "rb") as f:
        pub_key = rsa.PublicKey.load_pkcs1(f.read())
    with open("private_key1.pem", "rb") as f:
        priv_key = rsa.PrivateKey.load_pkcs1(f.read())
    return pub_key, priv_key

def calcular_hash_stream(archivo_stream):
    sha = hashlib.sha256()
    while bloque := archivo_stream.read(2048):
        sha.update(bloque)
    archivo_stream.seek(0)
    return sha.hexdigest().encode("utf-8")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/firmar", methods=["POST"])
def firmar():
    archivo = request.files.get("documento")
    if not archivo or archivo.filename == "":
        flash("Debes seleccionar un archivo para firmar.", "danger")
        return redirect(url_for("index"))

    try:
        _, priv_key = cargar_llaves()
        contenido_hash = calcular_hash_stream(archivo.stream)
        firma = rsa.sign(contenido_hash, priv_key, "SHA-256")

        # Descargar la firma generada directamente en el navegador
        return send_file(
            io.BytesIO(firma),
            as_attachment=True,
            download_name="firma_documento.bin",
            mimetype="application/octet-stream",
        )
    except Exception as e:
        flash(f"Error al firmar: {str(e)}", "danger")
        return redirect(url_for("index"))

@app.route("/verificar", methods=["POST"])
def verificar():
    archivo = request.files.get("documento")
    firma_file = request.files.get("firma")

    if not archivo or not firma_file or archivo.filename == "" or firma_file.filename == "":
        flash("Debes subir tanto el documento como el archivo de firma (.bin).", "danger")
        return redirect(url_for("index"))

    try:
        pub_key, _ = cargar_llaves()
        contenido_hash = calcular_hash_stream(archivo.stream)
        firma_bytes = firma_file.read()

        rsa.verify(contenido_hash, firma_bytes, pub_key)
        flash(" La firma es VÁLIDA. El documento no ha sido alterado.", "success")
    except rsa.VerificationError:
        flash(" La firma NO ES VÁLIDA. El documento o la firma han sido modificados.", "danger")
    except Exception as e:
        flash(f"Error durante la verificación: {str(e)}", "danger")

    return redirect(url_for("index"))

if __name__ == "__main__":
    # Generar llaves si aún no existen
    if not os.path.exists("public_key1.pem") or not os.path.exists("private_key1.pem"):
        import llaves
    app.run(debug=True)