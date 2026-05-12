import httpx

resposta = httpx.get('https://www.portalseibahia.saeb.ba.gov.br')
print(resposta.status_code)
print(resposta.headers)
print(resposta.content)






