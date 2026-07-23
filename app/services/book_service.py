
books = [
    {
        "titre": "Introduction à la Cybersécurité",
        "auteur": "Abdel Aziz Ousman",
        "annee": 2026,
        "categorie": "Sécurité Informatique"
    },
    {
        "titre": "Programmation Python Avancée",
        "auteur": "Jean Dupont",
        "annee": 2025,
        "categorie": "Développement"
    },
    {
        "titre": "Architectures Blockchain et Monétique",
        "auteur": "Marie Curie",
        "annee": 2024,
        "categorie": "Blockchain"
    }
]

def get_all_books(): #Pour récupérer tous les livres, on retourne simplement la liste des livres
    return books

def create_book(book): #Pour créer un livre, on ajoute le livre à la liste des livres et on retourne le livre créé
    books.append(book)
    return book

def get_book_by_id(book_id):#Pour récupérer un livre par son ID, on vérifie si l'ID est valide (c'est-à-dire s'il est compris entre 0 et la longueur de la liste des livres) et on retourne le livre correspondant. Si l'ID n'est pas valide, on retourne None.
    return books[book_id] if 0 <= book_id < len(books) else None

def update_book(book_id, updated_book):#Pour mettre à jour un livre, on vérifie si l'ID est valide (c'est-à-dire s'il est compris entre 0 et la longueur de la liste des livres). Si l'ID est valide, on remplace le livre correspondant par le livre mis à jour et on retourne le livre mis à jour. Si l'ID n'est pas valide, on retourne None.
    if 0 <= book_id < len(books):
        books[book_id] = updated_book
        return updated_book
    return None

def delete_book(book_id): #Pour supprimer un livre, on vérifie si l'ID est valide (c'est-à-dire s'il est compris entre 0 et la longueur de la liste des livres). Si l'ID est valide, on supprime le livre correspondant et on retourne True. Si l'ID n'est pas valide, on retourne False.
    if 0 <= book_id < len(books):
        books.pop(book_id)
        return True
    return False