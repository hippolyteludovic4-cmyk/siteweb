# Accueil : 5 modèles à comparer

Version claire : fond blanc ou brume en haut de page, le bleu reste pour l'en-tête, le pied de page et le tableau du modèle 2. Même barre de recherche partout (celle du modèle 3).

Chaque modèle change le haut de page et ajoute une section signature. La suite de la page (départs, rayons, nuits, blog) reste la même.

| Modèle | Idée | Section signature |
|---|---|---|
| 1. Plein cadre | Grande photo de la Guyane, la recherche posée dessus dans une carte blanche | Six images, six départs |
| 2. Tableau des départs | Un tableau d'aéroport : heure, destination, porte, statut, prix | Trois décors : fleuve, forêt, océan |
| 3. Photo et billet (validé, reporté dans `../accueil/`) | Titre et barre de recherche à gauche, grande photo à droite avec un billet posé dessus ; photo et billet changent toutes les secondes (Kaw, îles du Salut, la Comté, Yiyi, Wapa), avec un bouton pause. Le diaporama s'arrête au survol et quand le visiteur a demandé moins d'animations. La carte de la Guyane a été écartée le 2 janvier 2027 : elle laissait de côté les autres communes | — |
| 4. Par envie | On choisit ses envies (dormir en nature, voir des animaux…) et on voit les départs qui vont avec | — |
| 5. Le carnet de voyage | Titre éditorial et bande de photos, puis une semaine type jour par jour | Ta semaine en Guyane |

Sources : `v1.html` à `v5.html`. Construction : `python3 -I ../accueil/build.py && python3 -I build.py`.
Le contour de la Guyane vient du fichier public france-geojson (département 973).
Captures : `captures/`.
