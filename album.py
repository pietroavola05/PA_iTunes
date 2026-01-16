from dataclasses import dataclass

@dataclass
class Album:
    id: int
    title: str
    artist_id: int
    durata: int

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"{self.title} : {self.durata}"