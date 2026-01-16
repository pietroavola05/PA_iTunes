from dataclasses import dataclass

from model.album import Album


@dataclass
class Connessione:
    album1: Album
    album2: Album

    def __str__(self):
        return f"Connessione tra {self.album1.id} {self.album2.id}"