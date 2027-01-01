# Audit de tropixory.com

Réalisé le 1er janvier 2027, sur les pages Accueil, Activités, Hébergements, Concept et Contact, sur ordinateur (1440 px) et mobile (390 px). Mesures prises depuis un serveur cloud : les temps de chargement sont indicatifs, les tailles et nombres de fichiers sont fiables.

## Ce qu'est le site

Une place de marché de tourisme en Guyane, pas un simple site vitrine :

- catalogue de 49 offres (activités et hébergements) avec réservation et paiement en ligne (WooCommerce, WooCommerce Bookings) ;
- espace prestataires : inscription des guides et hébergeurs, tableau de bord vendeur (WCFM, pages `inscription-vendeur` et `store-manager`) ;
- comptes clients, favoris, cartes cadeaux (`offrir`), blog (4 articles), newsletter, WhatsApp.

Technique : WordPress 7.1, thème Hello Elementor (thème enfant), Elementor Pro, suite JetEngine / JetElements / JetMenu / JetPopup, JetFormBuilder, Site Kit by Google, bandeau cookies WebToffee.

## Points forts à conserver

- **Une vraie identité** : logo, vert forêt, orange, jaune, titres en capitales condensées. Ce n'est pas un site générique.
- **Recherche en tête de page** (activité, lieu, date, voyageurs) : le bon réflexe pour une place de marché.
- **Photos réelles** des activités et des lieux.
- **Réassurance** : guides certifiés, paiement sécurisé, annulation flexible, assistance, partenaires (Hiscox, APST, Atout France), témoignage.

## Problèmes constatés

### Vitesse (priorité haute)

| Page | Requêtes | Poids transféré | Scripts | Feuilles de style | Attente serveur |
|---|---|---|---|---|---|
| Accueil, ordinateur | 306 | ~21 Mo | 168 | 81 | 0,7 s |
| Accueil, mobile | 297 | ~15 Mo | 167 | 81 | 0,5 s |
| Activités, ordinateur | 269 | ~14 Mo | 168 | 79 | 3,0 s |
| Hébergements, ordinateur | 252 | ~13 Mo | 167 | 73 | 2,6 s |

Un site rapide pèse en général moins de 2 Mo et charge quelques dizaines de fichiers. Chaque page charge ici près de 170 scripts, même la page Contact. C'est la cause principale de la lenteur, et Google en tient compte dans le classement.

### Référencement Google (priorité haute)

- `/activites/` n'a **aucun titre principal (H1)**.
- Les **descriptions des pages internes sont générées automatiquement et illisibles**, par exemple « Accueil Découvrez toutes nos activités Liste - Cat - Activités Toutes les activités Art &… ». C'est le texte que Google affiche sous le lien.
- Titres de pages génériques : « Activités - Tropixory », « Contact - Tropixory ».
- Accueil : 57 images sur 222 sans texte alternatif ; le titre « NOUVEAUTÉS » est répété 7 fois comme sous-titre.
- Une page de test (`/resultat-recherche-test/`) est déclarée dans le plan du site envoyé à Google.
- Blog peu fourni (4 articles) alors que c'est un levier majeur pour le tourisme.

### Contacts (priorité haute pour votre objectif)

- **Pas de lien Contact dans le menu principal** : seulement Activités, Hébergement, Concept, Blog. Le contact n'apparaît qu'en pied de page.
- Page Contact : ni téléphone ni e-mail affichés, uniquement un formulaire ; exemples « Doe / John » dans les champs.
- WhatsApp relégué tout en bas du pied de page.
- Le bandeau cookies couvre une partie du premier écran et du formulaire de contact.

### Expérience et interface (priorité moyenne)

- **Accueil très long** : environ 11 400 px sur ordinateur et 12 600 px sur mobile, une dizaine de sections et de carrousels, et le titre « L'expérience guyanaise en toute authenticité » répété en bas de page.
- Presque tout le texte est en **capitales condensées**, y compris les paragraphes de la page Concept : fort en titre, fatigant à lire en texte courant.
- Des contenus n'apparaissent qu'avec une animation au défilement : sans défilement, de grandes zones restent vides.
- Titres d'offres hétérogènes, avec emojis et majuscules aléatoires (« chûtes », « 2Jours et 1 nuit »).

## Captures

- [Accueil, ordinateur](accueil-ordinateur.jpg)
- [Accueil, mobile](accueil-mobile.jpg)
- [Accueil, page entière](accueil-page-entiere.jpg)
- [Cartes d'offres](accueil-cartes.jpg)
- [Contact, page entière](contact-page-entiere.jpg)

## Non vérifié

- Le parcours de réservation et de paiement, l'espace client et l'espace prestataire (nécessitent un compte).
- Les scores Google PageSpeed et les données Search Console (nécessitent l'accès au compte Google du site).
- Les 49 fiches d'offres une par une.
