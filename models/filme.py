from dataclasses import dataclass

@dataclass
class Filme:
    nome: str
    rating: float
    duracao: int
    ano: int
    genero: str = "Drama" | "Comédia" | "Ação" | "Terror" | "Ficção Científica" | "Romance" | "Animação" | "Documentário"

    def __post_init__(self) -> None:
        if not self.nome:
            raise ValueError("O nome: " + self.nome + " do filme não pode ser vazio.")
        
        if not len(self.nome) < 100:
            raise ValueError("O nome: " + self.nome + " do filme deve ter menos de 100 caracteres.")
        
        if not (0 <= self.rating <= 10):
            raise ValueError("O rating: " + str(self.rating) + " do filme deve ser entre 0 e 10.")
        
        if not (self.duracao > 0):
            raise ValueError("A duração: " + str(self.duracao) + " do filme deve ser um número positivo.")
        
        if not (1888 <= self.ano <= 2024):
            raise ValueError("O ano: " + str(self.ano) + " do filme deve ser entre 1888 e 2024.")