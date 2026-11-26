# Règles du repo `marketing-kb`

Base de connaissances marketing destinée à devenir publique. Elle explique **comment faire**.
Ce qui a été décidé et mesuré pour un business réel vit ailleurs, dans un repo privé.

Ces règles s'appliquent à tout agent (Claude Code, Codex, Kimi, agents maison) et à tout humain.

## Règle n°1 : rien de privé ici

Ce repo peut être publié à tout moment. Il ne contient **jamais** :

- de chiffres réels d'un business (CA, MRR, nombre de clients, prix pratiqués, conversions) ;
- de nom de client, de prospect, de partenaire ou de fournisseur ;
- de nom de produit ou d'entreprise de l'auteur, sauf dans `cas/` une fois anonymisé et validé ;
- de transcript ou d'extrait long d'une œuvre protégée (podcast, livre, article).

Un exemple chiffré est autorisé s'il est marqué `illustratif` (voir `pratique/checklists/qualite-des-preuves.md`).
En cas de doute, l'information va dans le repo privé, pas ici.

## Les trois couches

| Dossier | Contient | Question à laquelle il répond |
| --- | --- | --- |
| `theorie/` | un concept par fichier | « Pourquoi ça marche ? » |
| `sources/` | une fiche par épisode, livre ou article | « Qui le dit, et où ? » |
| `pratique/` | une méthode par fichier, classée par levier | « Que dois-je faire cette semaine ? » |

Les liens vont dans un seul sens : une méthode cite les concepts sur lesquels elle s'appuie,
un concept cite les sources qui en parlent. Une source ne cite rien.

## Les trois fronts

Chaque méthode indique à quels fronts elle s'applique :

- `agence-base` : vendre plus à une base de clients existante (upsell, rétention, parrainage, réactivation) ;
- `agence-acquisition` : faire entrer de nouveaux clients PME ou commerces locaux, en vente accompagnée ;
- `saas` : trafic et conversion en self-serve, petit ticket.

## Ordre de lecture pour un agent

1. La méthode de `pratique/` qui correspond à la tâche (`pratique/matrice.md` pour la trouver).
2. Les concepts de `theorie/` cités dans son en-tête.
3. Les `sources/` seulement si la réponse n'est pas dans les deux premiers.
4. Les données réelles dans le repo privé, jamais recopiées ici.

## Format

- En-tête YAML obligatoire (voir `_templates/`).
- Un fichier = un sujet. 120 lignes maximum pour une méthode ou un concept.
- Français, phrases courtes, pas de tirets cadratins.
- Nom de fichier en `kebab-case`, sans date pour `theorie/` et `pratique/`, avec date pour `sources/`.
- Toute affirmation externe qui peut changer (prix d'un outil, règle d'une plateforme, loi) porte une date de vérification.

## Ajouter une source

1. Fiche dans `sources/<type>/<nom>/AAAA-MM-JJ-slug.md`, réécrite avec ses propres mots, lien vers l'original.
2. Pas de citation de plus de 15 mots, une citation maximum par fiche.
3. Mettre à jour le champ `sources` des concepts concernés.

## Ajouter une méthode

1. Copier `_templates/methode.md` dans le bon levier de `pratique/`.
2. Remplir les fronts, les concepts et l'action de 1 à 2 h.
3. Ajouter la ligne dans `pratique/matrice.md`.
