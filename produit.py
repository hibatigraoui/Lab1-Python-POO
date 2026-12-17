from dataclasses import dataclass, field
from typing import List


@dataclass
class Produit:

    nom: str
    prix: float
    quantite: int = 0
    tags: List[str] = field(default_factory=list)

    # Calculer la valeur totale
    def valeur_totale(self) -> float:
        return self.prix * self.quantite
