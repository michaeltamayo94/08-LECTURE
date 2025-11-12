"""Lecture de listes depuis un fichier CSV et affichage de statistiques simples.

Ce module fournit des fonctions utilitaires pour lire des listes d'entiers
depuis un fichier séparé par des points-virgules et afficher des statistiques
(First, Last, Min, Max, Sum) pour des indices demandés.
"""

from typing import List, Optional, Sequence
import argparse

FILENAME = "listes.csv"

def read_data(filename: str) -> List[List[int]]:
    """Retourne le contenu du fichier `filename` comme une liste de listes d'entiers.

    Chaque ligne du fichier doit contenir des entiers séparés par ';'.
    Lignes vides ignorées.
    """
    l: List[List[int]] = []
    with open(filename, mode="r", encoding="utf8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            parts = [p.strip() for p in s.split(';') if p.strip() != ""]
            nums = [int(p) for p in parts]
            l.append(nums)
    return l

def get_list_k(data: Sequence[Sequence[int]], k: int) -> List[int]:
    """Renvoie la k-ième liste de `data` (lève IndexError si hors bornes)."""
    return list(data[k])

def get_first(l: Sequence[int]) -> Optional[int]:
    """Renvoie le premier élément de la liste ou None si la liste est vide."""
    return l[0] if l else None

def get_last(l: Sequence[int]) -> Optional[int]:
    """Renvoie le dernier élément de la liste ou None si la liste est vide."""
    return l[-1] if l else None

def get_max(l: Sequence[int]) -> Optional[int]:
    """Renvoie la valeur maximale de la liste ou None si vide."""
    return max(l) if l else None

def get_min(l: Sequence[int]) -> Optional[int]:
    """Renvoie la valeur minimale de la liste ou None si vide."""
    return min(l) if l else None

def get_sum(l: Sequence[int]) -> int:
    """Renvoie la somme des éléments de la liste (0 si vide)."""
    return sum(l) if l else 0

def main() -> None:
    """Point d'entrée : parse les arguments et affiche les statistiques demandées."""
    parser = argparse.ArgumentParser(
        description="Afficher des statistiques sur les listes dans listes.csv"
    )
    parser.add_argument(
        "indices", nargs="*", type=int,
        help="indices des lignes à afficher (ex: 0 1 2)"
    )
    parser.add_argument("--all", action="store_true",
                        help="afficher toutes les lignes")
    args = parser.parse_args()

    data = read_data(FILENAME)
    print(f"Lignes lues: {len(data)}")

    if args.all:
        indices = range(len(data))
    elif args.indices:
        indices = args.indices
    else:
        indices = (0, 1, 2, 16, 99)

    for k in indices:
        try:
            lst = get_list_k(data, k)
        except IndexError:
            print(f"{k}: indice hors de portée")
            continue

        first = get_first(lst)
        last = get_last(lst)
        mn = get_min(lst)
        mx = get_max(lst)
        s = get_sum(lst)
        print(f"{k}: first={first} last={last} min={mn} max={mx} sum={s}")

if __name__ == "__main__":
    main()
