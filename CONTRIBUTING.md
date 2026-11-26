# Contribuer

Merci de vouloir améliorer la base. Quelques règles, pour qu'elle reste fiable et publiable.

## Ce qui est bienvenu

- Une correction (lien cassé, erreur factuelle, formulation confuse).
- Une nouvelle méthode dans `pratique/`, à partir de [`_templates/methode.md`](_templates/methode.md).
- Un nouveau concept dans `theorie/`, à partir de [`_templates/concept.md`](_templates/concept.md).
- Une fiche de source (épisode, livre, article) au format des fiches existantes.
- Une étude de cas anonymisée.

## Règles impératives

1. **Rien de privé** : aucun chiffre réel d'une entreprise identifiable, aucun nom de client ou de prospect.
2. **Pas de reproduction** : jamais de transcript ni de long extrait. Une fiche paraphrase, avec au plus une citation de moins de 15 mots.
3. **Attribution** : un chiffre ou une affirmation reste attribué à celui qui le dit (« selon Hormozi... »). Un exemple inventé est marqué `illustratif`.
4. **Format** : frontmatter YAML complet, 120 lignes maximum par fichier, français clair, pas de tiret cadratin.
5. **Liens** : une méthode cite au moins un concept ; lance `python3 scripts/verifier.py` avant d'ouvrir la pull request.

Le détail est dans [`AGENTS.md`](AGENTS.md).

## Processus

1. Fork, branche nommée d'après le changement (`methode/relance-devis`, `fix/lien-matrice`).
2. Une pull request par sujet, avec une phrase sur la source ou l'expérience qui justifie l'ajout.
3. Les contributions sont publiées sous la licence du repo (CC BY-SA 4.0).
