import requests
import json

def get_artists(query,limit):
    headers = {"AIC-User-Agent": "learning-project (you@example.com)"}
    try:
        response=requests.get("https://api.artic.edu/api/v1/agents/search", params={"q":query,"limit":limit}, headers=headers)
        response.raise_for_status()
    except requests.HTTPError:
        return []
    
    content = response.json()
    return [artist["title"] for artist in content["data"]]