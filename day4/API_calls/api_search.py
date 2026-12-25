from museum.artists import get_artists
from museum.artworks import get_artworks


def main():
    work = input("Artworks: ")
    artwork = get_artworks(query=work,limit=5)
    for art in artwork:
        print(f"*{art}")
    
    artist = input("Artists: ")
    artists = get_artists(query=artist,limit=5)
    for art in artists:
        print(f"*{art}")
    




main()