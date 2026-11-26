---
type: methode
titre: Diagnostic marketing en 90 minutes
levier: pilotage
fronts: [agence-base, agence-acquisition, saas]
concepts: [trois-systemes]
duree_action: 90 min
chiffre_a_suivre: le goulot retenu et sa métrique principale
---

# Diagnostic marketing en 90 minutes

Trouver **le** goulot de croissance avant de lancer quoi que ce soit. À faire au début de chaque trimestre, ou quand les ventes stagnent.

**Entrées** : trafic, leads, ventes, revenu, coûts, rétention, tickets de support.
**Sortie** : une décision écrite et trois hypothèses classées.

## 0 à 15 min : les données sont-elles fiables ?
1. Pour chaque chiffre : la source, la période, le fuseau horaire.
2. Rapprocher paiements réussis, remboursements et revenu. Ne pas confondre encaissé, récurrent (MRR) et chiffre d'affaires.
3. Repérer les doublons, les changements de tracking, les trous de consentement.
4. Toute donnée non rapprochée est marquée `NON FIABLE` et n'est pas utilisée.

## 15 à 30 min : l'économie
- Contribution = revenu net - coûts variables - coûts directs attribuables.
- Coût d'acquisition : séparer le coût média et le coût complet (temps compris).
- Délai de remboursement (payback) = coût d'acquisition / contribution mensuelle. Ne pas extrapoler une durée de vie client sur quelques semaines de recul.

## 30 à 45 min : l'acquisition
Par canal : volume, taux d'activation, revenu, coût, contribution, tendance. Ne jamais classer les canaux sur les sessions ou les clics seuls.

## 45 à 60 min : activation et rétention
- Définir le premier résultat utile pour le client (premier export, premier appel reçu, premier site en ligne).
- Taux d'activation sur les inscrits éligibles, délai médian pour l'atteindre.
- Rétention par cohorte, au rythme naturel du produit (mensuel pour un abonnement).
- Distinguer : pas de besoin, friction, bug.

## 60 à 75 min : les goulots possibles
Lister trois candidats parmi : volume qualifié, activation, paiement, rétention, marge, capacité de livraison. Pour chacun : la preuve, une explication concurrente, le coût d'une correction.

## 75 à 90 min : décider
Une seule hypothèse prioritaire, avec :
- un responsable ;
- une métrique principale et un garde-fou (ce qui ne doit pas se dégrader) ;
- une durée d'observation et un budget maximum ;
- une condition d'arrêt.

```yaml
date: AAAA-MM-JJ
front: saas
fiabilite_donnees: verifiee | partielle | non_fiable
goulot: activation
hypothese: la friction au premier usage freine le passage au payant
metrique: taux_premier_resultat
garde_fou: cout_par_utilisateur_active
responsable:
revue_le:
decision: tester
```

**Critère de réussite** : quelqu'un d'autre peut retracer les données, le raisonnement et la décision.

*Repris et réécrit d'un brouillon de formation interne.*
