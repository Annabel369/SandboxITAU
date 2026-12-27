import requests

# Desativamos o SSL do lado do Python pois o túnel já é seguro
res = requests.post(
    "http://127.0.0.1:8443/as/token.oauth2", # Nota: mudei para http se o stunnel estiver convertendo
    data={
        'grant_type': 'client_credentials',
        'client_id': 'SUA_CHAVE_AQUI',
        'client_secret': 'SUA_CHAVE_AQUI'
    },
    timeout=20
)
print(res.json())
