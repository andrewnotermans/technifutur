import requests
resp = requests.get("https://restcountries.com/v3.1/name/inconnu")
resp.raise_for_status()