class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def afficher_infos(self):
        print(f"Nom: {self.nom}, Age: {self.age}")


class Etudiant(Personne):
    def __init__(self, nom, age, cne_etudiant, notes):
        Personne.__init__(self, nom, age)
        self.cne_etudiant = cne_etudiant
        self.notes = notes

    def afficher_infos(self):
        Personne.afficher_infos(self)
        print(f"CNE: {self.cne_etudiant}, Notes: {self.notes}")

    def calculer_moyenne(self):
        return sum(self.notes) / len(self.notes)


class Salarie(Personne):
    def __init__(self, nom, age, numero_somme, salaire):
        Personne.__init__(self, nom, age)
        self.numero_somme = numero_somme
        self.salaire = salaire

    def afficher_infos(self):
        Personne.afficher_infos(self)
        print(f"Numero: {self.numero_somme}, Salaire: {self.salaire}")

    def calculer_salaire(self):
        return self.salaire


class Doctorant(Etudiant, Salarie):
    def __init__(self, nom, age, cne_etudiant, notes, numero_somme, salaire, departement, annee_inscription):
        Etudiant.__init__(self, nom, age, cne_etudiant, notes)
        Salarie.__init__(self, nom, age, numero_somme, salaire)
        self.departement = departement
        self.annee_inscription = annee_inscription

    def afficher_infos(self):
        Etudiant.afficher_infos(self)
        print(f"Numero: {self.numero_somme}, Salaire: {self.salaire}")
        print(f"Departement: {self.departement}, Annee: {self.annee_inscription}")


# Test
d = Doctorant("Ahmed", 28, "CNE456", [15, 17, 14], "S123", 5000, "Informatique", 2022)
d.afficher_infos()
print("Moyenne:", d.calculer_moyenne())
print("Salaire:", d.calculer_salaire())


