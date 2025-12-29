def remise(prix, taux):
    return round(prix * (1 - taux), 2)


def total(prix_unitaire, quantite):
    return round(prix_unitaire * quantite, 2)
