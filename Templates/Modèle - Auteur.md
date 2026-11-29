---
type: auteur
nom: "{{title}}"
nationalité: 
tags: [lecture, auteur]
---

# {{title}}

## Présentation


## Univers
```dataview
LIST
WHERE type = "univers" AND auteur = this.file.link
```

## Séries
```dataview
TABLE WITHOUT ID file.link AS "Série", nb-tomes AS "Tomes", statut AS "Statut"
WHERE type = "série" AND auteur = this.file.link
```

## Livres
```dataview
TABLE WITHOUT ID file.link AS "Livre", format AS "Format", statut AS "Statut", note AS "Note"
WHERE (type = "livre" OR type = "compagnon") AND auteur = this.file.link
SORT statut ASC
```
