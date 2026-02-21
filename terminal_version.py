import requests, re, os

tamanho = input("digite o tamanho da senha: ")

def gerar_senha(tamanho):
    api_senha = requests.get(f"https://api.genratr.com/?length={tamanho}&uppercase&numbers&special", timeout=8)
    senha_gerada = api_senha.json()["password"]
    return senha_gerada

def verificar_forca(gerar):
    tem_simbolo = bool(re.search(r'[^a-zA-Z0-9]', gerar))
    if tem_simbolo:
        forca = True
    else:
        forca = False
    return forca

def forca_d(tamanho):
    gerar = gerar_senha(tamanho)
    teste_senha = verificar_forca(gerar)
    print(f"Senha: {gerar} | Força: {teste_senha}")

os.system("cls")
forca_d(tamanho)
