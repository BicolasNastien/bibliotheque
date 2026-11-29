---
type: accueil
tags: [lecture]
---

# Mes lectures

## En cours
```dataview
TABLE WITHOUT ID file.link AS "Livre", auteur AS "Auteur", série AS "Série", date-début AS "Commencé le"
WHERE type = "livre" AND statut = "en cours"
```

## Prochaines lectures
```dataview
TABLE WITHOUT ID file.link AS "Livre", auteur AS "Auteur", format AS "Format", possession AS "Possédé"
WHERE (type = "livre" OR type = "compagnon") AND statut = "à lire"
SORT ajouté DESC
LIMIT 15
```

## À acheter
```dataview
TABLE WITHOUT ID file.link AS "Livre", édition-souhaitée AS "Édition voulue", prix AS "Prix", lien-achat AS "Lien"
WHERE (type = "livre" OR type = "compagnon") AND possession = "à acheter"
SORT file.name ASC
```

## Séries en cours
```dataview
TABLE WITHOUT ID file.link AS "Série", auteur AS "Auteur", nb-tomes AS "Tomes"
WHERE type = "série" AND statut = "en cours"
```

## Univers
```dataview
LIST
WHERE type = "univers"
SORT file.name ASC
```

## Listes de lecture
```dataview
LIST
WHERE type = "liste"
SORT file.name ASC
```

## Lus récemment
```dataview
TABLE WITHOUT ID file.link AS "Livre", note AS "Note", date-fin AS "Fini le"
WHERE type = "livre" AND statut = "lu"
SORT date-fin DESC
LIMIT 10
```
