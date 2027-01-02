# Espaces client et pro

Maquettes en version ordinateur et mobile. Les noms, chiffres et réservations sont des exemples, signalés en haut de chaque page.

| Page | Fichier | Contenu |
|---|---|---|
| Espace client | `client.html` | prochain départ en carte d'embarquement, propositions de date et leur statut, points de fidélité (solde, paliers, historique), bon cadeau reçu, favoris, avis à laisser |
| Pro : tableau de bord | `pro-tableau.html` | chiffres du mois, calendrier des 2 prochaines semaines, prochains départs et remplissage, propositions de date à traiter, dernières réservations, chiffre d'affaires sur 6 mois |
| Pro : calendrier | `pro-calendrier.html` | mois avec départs et places, jours fermés, propositions des clients, détail du jour, ouvrir ou bloquer des dates ; sur mobile, vue jour par jour |
| Pro : coupons | `pro-coupons.html` | liste des coupons (utilisation, fin, actif ou en pause) et création d'un coupon (% ou €, activités, dates, limites) |
| Pro : bons cadeaux | `pro-cadeaux.html` | achat d'un bon d'un montant au choix ou pour une activité, aperçu, bons achetés |

À décider : règles des points de fidélité (points par euro, paliers), qui accepte une proposition de date.

Construction : `python3 -I build.py` (reprend le CSS, l'en-tête et le pied de page de `../accueil/index.html`).
