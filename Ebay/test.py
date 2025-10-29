import requests
from requests.auth import HTTPBasicAuth

CLIENT_ID = "manelnou-scraping-SBX-3c58f86bd-bf177418"


url = "https://api.sandbox.ebay.com/identity/v1/oauth2/token"
headers = {"Content-Type": "application/x-www-form-urlencoded"}
data = {
    "grant_type": "client_credentials",
    "scope": "https://api.ebay.com/oauth/api_scope"
}

response = requests.post(url, headers=headers, data=data,
                         auth=HTTPBasicAuth(CLIENT_ID, CLIENT_SECRET))

print(response.json())
