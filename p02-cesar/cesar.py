mensaje = input ("Ingrese el mensaje a encriptar: ")
llave = input ("Ingrese la llave de encriptamiento: ")
texto_encriptado = ""
for letra in mensaje:
    codigo_letra = ord(letra)
    nuevo_codigo = codigo_letra + int(llave)
    texto_encriptado += chr(nuevo_codigo)
print(texto_encriptado)


#DESENCRIPTAMIENTO
mensaje_encriptado = input("Ingrese el mensaje encriptado: ")
llave = input("Ingrese la llave de encriptamiento: ")
texto_desencriptado = ""

for letra in mensaje_encriptado:
    codigo_letra = ord(letra)
    nuevo_codigo = codigo_letra - int(llave) 
    texto_desencriptado += chr(nuevo_codigo)

print(texto_desencriptado)