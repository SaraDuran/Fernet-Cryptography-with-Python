<div align="center">

# 🔐 Simulador Fernet em Python

*Exercício prático de criptografia simétrica em arquivos locais com `cryptography`.*

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Crypto](https://img.shields.io/badge/Cryptography-Fernet-009688?style=flat-square)
![Purpose](https://img.shields.io/badge/Uso-Educacional-E05D44?style=flat-square)

</div>

> ⚠️ **Aviso de uso:** Apenas para estudo local em pasta isolada ou VM com arquivos de teste. Nunca rode em pastas importantes ou sem autorização.

---

## 📌 Como funciona

O laboratório separa **criptografia** e **recuperação** em dois scripts:

* `Voldemort.py` — gera a chave em `thekey.key` e criptografa os arquivos da pasta atual (pulando os próprios scripts e a chave).
* `decrypt.py` — lê `thekey.key`, pede a senha (`cafezin`) e restaura os arquivos se bater.

---

## 🚀 Rodando o laboratório

```bash
pip install cryptography

# 1. Entre em uma pasta de teste com arquivos descartáveis

# 2. Criptografa os arquivos e cria thekey.key
python Voldemort.py

# 3. Descriptografa usando a palavra-passe
python decrypt.py

# 4. Rode quantas vezes quiser para entender como funciona! <3
```

* A chave fica salva localmente ao lado dos arquivos no exemplo.

* Varre apenas o diretório atual (os.listdir()), sem entrar em subpastas.

* Ainda não há tratamento de erros caso algum arquivo esteja em uso ou sem permissão.
