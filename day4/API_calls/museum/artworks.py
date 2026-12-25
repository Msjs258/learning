import requests
import json

def get_artworks(query,limit):
    headers = {"AIC-User-Agent": "learning-project (you@example.com)"}
    try:
        response=requests.get("https://api.artic.edu/api/v1/artworks/search", params={"q":query,"limit":limit}, headers=headers)
        response.raise_for_status()
    except requests.HTTPError:
        return []
    
    content = response.json()
    return [work["title"] for work in content["data"]]
  


