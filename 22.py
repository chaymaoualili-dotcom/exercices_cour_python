class Voiture:
    def __init__(self,marque,modele,annee):
        self.marque = marque
        self.modele = modele
        self.annee = annee
        self.kilometre = 0 #valeur par defaut

#creation d'un objet
ma_voiture = Voiture("Toyota","canry",2023)

#affichage des informations
print("marque:", ma_voiture.marque)
print("modele:", ma_voiture.modele)
print("annee:", ma_voiture.annee)
print("kilometrage:",ma_voiture.kilometre)