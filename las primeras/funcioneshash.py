import hashlib

texto = "Prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original: ", texto)
print("Hash SHA-1: ", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA-256: ", hash_fijo2)

with open("Firefly.png", "rb") as file:
    firefly = file.read()
    hash_firefly = hashlib.sha256(firefly).hexdigest()
    file.close()
print("Hash SHA-256 de Firefly.png", hash_firefly)