class Personne:
    def __init__(self, nom, age, email):
        self.nom = nom
        self.age = age
        self.email = email

personne1 = Personne('Alice', 28, 'alice@email.com')

# lecture des attributs
print(f"Nom: {personne1.nom}")
print(f"Âge: {personne1.age}")
print(f"Email: {personne1.email}")

# modification des attributs
personne1.nom = 'Alice Dubois'
personne1.age += 1
personne1.email = 'alice.dubois@email.com'


print(f"Nouveau nom: {personne1.nom}")
print(f"Nouvel âge: {personne1.age}")