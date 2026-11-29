---
type: série
titre: "{{title}}"
auteur: "[[]]"
univers: "[[]]"
nb-tomes: 
série-terminée: oui
statut: à commencer
édition-souhaitée: 
genre: []
ajouté: {{date}}
tags: [lecture, série]
---

# {{title}}

> [!info] En bref
> **Auteur :** 
> **Univers :** *(si la série fait partie d'un univers plus grand)*
> **Nombre de tomes :** 

## Résumé
*(le point de départ, sans spoiler)*


## Édition que je collectionne
- **Éditeur / collection :** 
- **Format :** 
- **Pourquoi celle-ci :** 
- **Disponible pour tous les tomes ?** oui / non / à vérifier
- **Coffret ou intégrale existant :** 

## Autres éditions repérées
| Édition | Format | Points forts | Prix | Lien |
|---|---|---|---|---|
|  |  |  |  |  |

## Ordre de lecture conseillé
*(si différent de l'ordre de parution, l'expliquer ici)*

1. [[]]
2. [[]]
3. [[]]

## Tomes (automatique)
```dataview
TABLE WITHOUT ID file.link AS "Tome", tome AS "N°", statut AS "Statut", possession AS "Possédé", note AS "Note"
WHERE type = "livre" AND série = this.file.link
SORT tome ASC
```

## Progression
```dataview
TABLE WITHOUT ID
  length(filter(rows, (r) => r.statut = "lu")) + " / " + length(rows) AS "Lus"
WHERE type = "livre" AND série = this.file.link
GROUP BY true
```

## Mon avis sur la série

