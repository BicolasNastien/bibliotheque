---
type: univers
titre: Vieux Royaume
auteur: "[[Jean-Phillipe Jaworski]]"
ajouté: 2026-11-29
tags:
  - lecture
  - univers
---

# Vieux Royaume

> [!abstract] L'univers
> Un univers regroupe plusieurs séries (ou cycles), des one-shots et des livres compagnons qui se passent dans le même monde.

## Présentation


## Par où commencer


## Séries / cycles de cet univers
```dataview
TABLE WITHOUT ID file.link AS "Série", nb-tomes AS "Tomes", statut AS "Statut"
WHERE type = "série" AND univers = this.file.link
SORT file.name ASC
```

## Romans indépendants (one-shots)
```dataview
TABLE WITHOUT ID file.link AS "Livre", statut AS "Statut", note AS "Note"
WHERE type = "livre" AND format = "one-shot" AND univers = this.file.link
SORT file.name ASC
```

## Livres compagnons (hors histoire)
```dataview
TABLE WITHOUT ID file.link AS "Livre", catégorie AS "Type", statut AS "Statut"
WHERE type = "compagnon" AND univers = this.file.link
SORT catégorie ASC
```

## Listes de lecture liées
- [[]]
