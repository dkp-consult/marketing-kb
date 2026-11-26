# marketing-kb

**Une base de connaissances marketing en français, pour ceux qui savent construire mais plafonnent en ventes.**

Développeurs, petites agences web, indépendants, fondateurs de petits SaaS : tu sais livrer, mais les clients n'arrivent pas assez vite, ou ne restent pas assez longtemps. Cette base rassemble ce que disent les meilleurs praticiens (Alex Hormozi, April Dunford, Elena Verna, Geoffrey Moore, Stan Leloup et des dizaines d'invités de Lenny's Podcast), réécrit, trié et relié à des actions de une à deux heures.

> Commence ici : **[PAR-OU-COMMENCER.md](PAR-OU-COMMENCER.md)**. L'équation qui fixe le plafond de toute entreprise à abonnement, les 10 leviers à actionner en premier, et le parcours selon ton modèle.

---

## Ce qu'il y a dedans

| Couche | Contenu | Question |
| --- | --- | --- |
| [`theorie/`](theorie/) | 19 concepts, un par fichier | Pourquoi ça marche ? |
| [`pratique/`](pratique/) | 38 méthodes classées par levier, avec une action de la semaine et un chiffre à suivre | Que faire cette semaine ? |
| [`sources/`](sources/) | 195 fiches d'épisodes de podcasts, paraphrasées et reliées aux concepts | Qui le dit, et où ? |

Les liens vont dans un seul sens : une méthode cite les concepts qui la fondent, un concept cite les sources qui en parlent.

### Les sept leviers de `pratique/`

| Levier | Exemples de méthodes |
| --- | --- |
| **Offre** | [grille à trois formules](pratique/offre/grille-trois-formules.md), [garantie](pratique/offre/garantie.md), [productiser un service](pratique/offre/productiser-un-service.md), [thermomètre du prix](pratique/offre/thermometre-du-prix.md) |
| **Positionnement** | [phrase de positionnement](pratique/positionnement/phrase-de-positionnement.md) |
| **Copywriting** | [étude de cas avant / après](pratique/copywriting/etude-de-cas-avant-apres.md) |
| **Acquisition** | [partenaires prescripteurs](pratique/acquisition/partenaires-prescripteurs.md), [email à froid](pratique/acquisition/email-a-froid.md), [pages « alternative à »](pratique/acquisition/pages-alternative-a.md), [outils gratuits aimants](pratique/acquisition/outils-gratuits-aimant.md) |
| **Conversion** | [appel de découverte en 35 minutes](pratique/conversion/appel-de-decouverte-35-minutes.md), [vidéo avant rendez-vous](pratique/conversion/video-avant-rendez-vous.md), [débloquer l'indécision](pratique/conversion/debloquer-l-indecision.md) |
| **Rétention** | [onboarding en 48 heures](pratique/retention/onboarding-48-heures.md), [parrainage supérieur au churn](pratique/retention/parrainage-superieur-au-churn.md), [hausse de prix de la base](pratique/retention/hausse-de-prix-base-existante.md) |
| **Pilotage** | [plafond et économie unitaire](pratique/pilotage/plafond-et-economie-unitaire.md), [interview de changement](pratique/pilotage/interview-de-changement.md), [cadence hebdomadaire](pratique/pilotage/cadence-hebdomadaire.md) |

La vue complète, méthode par front : [`pratique/matrice.md`](pratique/matrice.md).

### Trois profils, trois fronts

Chaque méthode dit à qui elle s'applique :

| Front | Pour qui |
| --- | --- |
| `agence-base` | Vendre plus aux clients que tu as déjà : rétention, montée en gamme, parrainage |
| `agence-acquisition` | Faire entrer de nouveaux clients PME ou commerces locaux, en vente accompagnée |
| `saas` | Trafic et conversion en libre-service, petit ticket |

## Sources couvertes

| Source | Fiches |
| --- | --- |
| Marketing Mania (Stan Leloup) | [35 épisodes](sources/podcasts/marketing-mania/) |
| Alex Hormozi | [72 épisodes](sources/podcasts/hormozi/) |
| Lenny's Podcast | [88 épisodes](sources/podcasts/lenny/) |

Plus de 1 000 épisodes ont été passés en revue. Seuls ceux encore actuels et utiles au public visé ont une fiche. Chaque fiche dit ce qui a vieilli et ses limites.

## Pour les agents IA

La base est pensée pour être lue par des agents autant que par des humains : frontmatter YAML sur chaque fichier (`type`, `levier`, `fronts`, `concepts`), fiches courtes, liens explicites entre couches, ordre de lecture et règles dans [`AGENTS.md`](AGENTS.md). Branche-la comme contexte d'un agent marketing ou de contenu, et laisse ses décisions chiffrées dans un repo privé à part.

## Vérifier

```bash
python3 scripts/verifier.py
```

Contrôle les liens entre couches, relie les sources aux concepts et régénère la matrice.

## Feuille de route

- **Fiches** : copywriting (accroches, landing page, séquences email), objections et relances, fiche Google et avis, communautés.
- **Sources** : livres (Dunford, Moore, Hormozi, Fitzpatrick, Weinberg, Cialdini), podcasts francophones.
- **Cas** : études de cas anonymisées proposées par la communauté.
- **Site** : version web navigable générée depuis le repo, avec des parcours guidés par profil.

## Contribuer

Les contributions sont bienvenues : correction, nouvelle méthode, fiche de source, cas anonymisé. Lis [`CONTRIBUTING.md`](CONTRIBUTING.md) et [`AGENTS.md`](AGENTS.md) avant d'ouvrir une pull request.

## Droits et limites

- Les fiches de sources sont des **résumés rédigés avec nos propres mots**. Aucun transcript n'est publié. Les chiffres cités restent attribués à leur auteur.
- Ce repo n'est affilié à aucun des podcasts ou auteurs cités. Pour le propos complet, écoute l'épisode d'origine : chaque fiche donne le lien.
- Rien ici n'est un conseil juridique, fiscal ou financier.

## Licence

Texte sous [CC BY-SA 4.0](LICENSE) : tu peux le partager et l'adapter, en citant la source et en gardant la même licence. Le script `scripts/verifier.py` est sous licence MIT.
