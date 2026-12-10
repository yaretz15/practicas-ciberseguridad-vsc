import os 
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chaca=os.urandom(32)  # Generate a random 256-bit key for ChaCha20
nonce_chaca=os.urandom(16)  # Generate a random 128-bit nonce for ChaCha20
data="Mensaje a encriptar"
data2=data.encode("utf-8")  # Convert the data to bytes

chiper_chaca = Cipher(algorithms.ChaCha20(key_chaca, nonce_chaca), mode=None)  # Create a ChaCha20 cipher object
encriptador_chacha=chiper_chaca.encryptor()  
cifrado_chaca = encriptador_chacha.update(data2)+encriptador_chacha.finalize()  # Encrypt the data
desencriptador_chacha=chiper_chaca.decryptor()
descifrado_chaca = desencriptador_chacha.update(cifrado_chaca)+desencriptador_chacha.finalize()  # Decrypt the data

print("Llave:", key_chaca)
print("Cifrado:", cifrado_chaca)
print("Descifrado: ", descifrado_chaca.decode("UTF-8"))