# Mise en place du projet

Suivi des étapes de configuration : ce qui est fait, ce qui reste à faire, et quand chaque étape devient nécessaire.

Dernière mise à jour : 1er janvier 2027

## Fait

- [x] Dépôt GitHub `siteweb` créé
- [x] Skills Claude installés dans `.claude/skills/` (28 skills, 4 agents)
  - ibelick/ui-skills : `baseline-ui`, `fixing-accessibility`, `fixing-metadata`, `fixing-motion-performance`, `improve-ui`, `create-design-md`, `component-canvas`, `ui-skills-root`
  - pbakaus/impeccable : `impeccable` et ses 4 agents (hooks automatiques non activés)
  - nextlevelbuilder/ui-ux-pro-max : `ui-ux-pro-max`, `design`, `design-system`, `brand`, `banner-design`, `slides`, `ui-styling`
  - microsoft/playwright : `playwright-cli`, `playwright-trace`, `playwright-component-testing`
  - anthropics/claude-plugins-official (claude-code-setup) : `claude-automation-recommender`
  - heydamir/unslop : `unslop` (licence CC BY 4.0 : créditer Damir Sokolovsky ; captures et vidéos « story » nécessitent Playwright et ffmpeg)
  - DietrichGebert/ponytail : `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-task-to-pr`, `ponytail-help`, `ponytail-debt`, `ponytail-gain` (hooks du plugin non installés)
- [x] Plugin google/elephant-goldfish-model (`egm`, 9 skills et 10 agents) déclaré dans `.claude/settings.json`. Il s'installe comme plugin, pas comme copie dans `.claude/skills/`. Si `/egm` est absent dans une nouvelle session : `claude plugin install egm@egm --scope project`

- [x] Refonte de tropixory.com : audit du site actuel (`docs/audit/README.md`)

## Projet en cours : refonte de tropixory.com

- Site actuel : WordPress + Elementor + WooCommerce (réservations, paiement, espace prestataires multi-vendeurs)
- Objectifs : site plus moderne et agréable, plus de demandes de contact, image plus professionnelle, plus rapide, mieux référencé
- À conserver : le logo
- [x] Approche choisie : refonte dans WordPress (on garde WooCommerce, les réservations et l'espace prestataires ; on refait le design et on allège le site)
- [x] Propriétaire du site : l'utilisateur
- [ ] **À faire par l'utilisateur** : créer une copie de test (staging) du site chez l'hébergeur, ou avec l'extension WP Staging, et indiquer le nom de l'hébergeur
- [ ] Accès de Claude à la copie de test : mot de passe d'application WordPress, ajouté via le formulaire sécurisé (jamais dans la conversation)
- [x] Cadrage produit : `PRODUCT.md` écrit avec `/impeccable init`
- [ ] Points encore ouverts dans `PRODUCT.md` : preuves réelles (avis, chiffres, partenaires), canaux de contact, qui accepte une proposition de date (prestataire, équipe ou les deux ; la proposition concerne uniquement les activités, depuis leur page)
- [x] Charte graphique v4 (bleue, janvier 2027) reçue : `docs/charte/` (PDF + résumé) ; maquettes mises à jour
- [ ] **À faire par l'utilisateur** : envoyer les fichiers du logo (dossier `02-identite-visuelle/logos/`, idéalement en SVG) et le motif des arches (`papiers-peints/`)
- [ ] Spécification de la refonte avec EGM (pages, fonctionnalités dont la proposition de date, redirections)
- [x] Billets d'activité validés par le propriétaire (2 janvier 2027) : carte d'embarquement avec talon perforé et encoches, étoiles et nombre d'avis, infos d'embarquement, ombre portée
- [ ] Maquettes espace client et espace pro livrées (`docs/maquettes/espaces/`) : en attente de validation. À fixer : règles des points de fidélité
- [x] Maquette accueil validée par le propriétaire (2 janvier 2027) : haut de page du modèle 3 (titre, barre de recherche, photo et billet qui changent toutes les secondes), fonds clairs, bleu réservé à l'en-tête, au pied de page et aux moments forts (`docs/maquettes/accueil/`, modèles comparés dans `docs/maquettes/accueil-modeles/`)
- [ ] Maquette fiche activité v1 livrée (`docs/maquettes/fiche-activite/`) : en attente de validation
- [x] Plan du site : `docs/plan-du-site.md` (41 pages et modèles, dont espace client et espace pro)
- [ ] Maquette blog « Carnet de route » v1 livrée (`docs/maquettes/blog/`, liste + article) : en attente de validation
- [ ] Maquettes ordinateur **et** mobile présentées et validées par l'utilisateur, page par page, avant toute construction

## À faire

### Maintenant (facultatif)

- [ ] Renommer la branche par défaut en `main` (GitHub → Settings → General → Default branch)

### Au démarrage du projet

- [ ] Définir le projet : type, public, pages, style → `/impeccable init` génère `PRODUCT.md`
- [ ] Choisir la technologie (Next.js pressenti si l'application a une partie serveur)
- [ ] Créer `package.json`, `.gitignore` et installer Playwright (`@playwright/test`)
- [ ] Une fois le code en place : demander « recommande des automatisations pour ce projet » (skill `claude-automation-recommender`)

### Quand l'application a besoin de données ou de comptes utilisateurs

- [ ] Créer un compte [Supabase](https://supabase.com) (connexion via GitHub)
- [ ] Ajouter les clés dans les réglages de l'environnement cloud (menu de l'environnement → Edit → Network secrets, ou variables d'environnement) :
  - `NEXT_PUBLIC_SUPABASE_URL`
  - `NEXT_PUBLIC_SUPABASE_ANON_KEY`
- [ ] Ne jamais coller une clé ou un mot de passe dans la conversation

### Quand on veut mettre le site en ligne

- [ ] Créer un compte [Vercel](https://vercel.com) (connexion via GitHub)
- [ ] Importer le dépôt `siteweb` dans Vercel (déploiement automatique à chaque push)
- [ ] Ajouter les mêmes clés Supabase dans Vercel → Settings → Environment Variables

### Plus tard, selon les besoins

- [ ] Nom de domaine : acheter (OVH, Gandi, Namecheap…) puis le brancher dans Vercel → Settings → Domains
- [ ] Paiements : compte [Stripe](https://stripe.com)
- [ ] E-mails : compte [Resend](https://resend.com)
