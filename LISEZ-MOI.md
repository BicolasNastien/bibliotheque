# Mode d'emploi du système de lecture

## Installation
1. Ouvre le dossier `Lecture` comme un coffre (vault) à part dans Obsidian : « Ouvrir un dossier comme coffre ». Garder la bibliothèque séparée de tes notes personnelles évite de publier quoi que ce soit d'autre sur GitHub.
2. Installe le plugin communautaire **Dataview** (Paramètres → Plugins communautaires → Parcourir → « Dataview »). Il génère les tableaux automatiques.
3. Active le plugin de base **Modèles** (Paramètres → Plugins principaux → Modèles) et indique `Templates` comme dossier des modèles.
4. Pour créer une fiche : crée une note vide, puis lance la commande « Modèles : insérer un modèle » (Ctrl/Cmd + P).

## Architecture

```
Lecture/
├── 00 - Accueil lecture.md   ← tableau de bord (en cours, à lire, à acheter…)
├── Univers/    ← un monde qui regroupe plusieurs livres (Disque-monde, Vieux Royaume)
├── Séries/     ← une suite de tomes à lire dans l'ordre (La Première Loi, le Guet)
├── Livres/     ← une fiche par livre : one-shot ou tome
├── Auteurs/    ← une fiche par auteur
├── Listes/     ← listes de lecture (ordres de lecture, envies, cadeaux…)
├── Templates/  ← les modèles
├── scripts/    ← le script qui génère le README
├── .github/    ← l'automatisation GitHub
└── README.md   ← page publique générée automatiquement, ne pas modifier
```

## Les types de fiches

| Modèle | Pour quoi | Exemple |
|---|---|---|
| Livre one-shot | Une histoire complète en un livre | *Gagner la guerre* |
| Tome de série | Un livre qui fait partie d'une suite | *Premier sang* (La Première Loi, tome 1) |
| Livre compagnon | Un livre autour d'un univers, hors histoire (artbook, guide, carte, BD adaptée…) | *L'Art du Disque-monde* |
| Série | La fiche qui regroupe les tomes d'une série ou d'un cycle | *La Première Loi*, *Le Guet* |
| Univers | La fiche qui regroupe séries, one-shots et compagnons d'un même monde | *Disque-monde*, *Vieux Royaume* |
| Liste de lecture | Une liste ordonnée à cocher | *Disque-monde : ordre de lecture* |
| Auteur | Tout ce que tu as d'un auteur | *Terry Pratchett* |

## Comment tout se relie
Les liens se font **dans les propriétés** en haut de chaque fiche :
- un tome indique sa `série` et son `univers` ;
- une série indique son `univers` ;
- un one-shot ou un compagnon indique son `univers`.

Les fiches Série, Univers et Auteur affichent ensuite **automatiquement** tous les livres liés.

Exemples :
- *Gagner la guerre* → fiche **one-shot**, `univers: [[Vieux Royaume]]`
- *Au guet !* → fiche **tome**, `série: [[Le Guet]]`, `univers: [[Disque-monde]]`
- *Le Guet* → fiche **série**, `univers: [[Disque-monde]]`
- *L'Art du Disque-monde* → fiche **compagnon**, `univers: [[Disque-monde]]`

## Valeurs à utiliser (pour que les filtres marchent)
- `statut` (livre) : `à lire`, `en cours`, `lu`, `abandonné`, `wishlist`
- `statut` (série) : `à commencer`, `en cours`, `terminée`, `abandonnée`
- `possession` : `possédé`, `à acheter`, `emprunté`, `liseuse`
- `format` (livre) : `one-shot`, `tome`
- `catégorie` (compagnon) : `artbook`, `guide`, `encyclopédie`, `carte`, `nouvelles`, `BD`, `essai`

Attention : Écris-les exactement pareil, accents compris, sinon les tableaux ne les trouveront pas.

## Publier sur GitHub

### Le principe
- Le dossier `Lecture` est un repo Git.
- À chaque modification, Obsidian fait un commit et l'envoie sur GitHub.
- À chaque envoi, une GitHub Action relit toutes les fiches et régénère `README.md`, la page d'accueil publique du repo. GitHub n'affiche ni Dataview ni les liens `[[...]]` : le README les remplace par de vrais tableaux et de vrais liens.

### 1. Créer le repo
1. Sur GitHub, crée un nouveau repo (par exemple `bibliotheque`), public si tu veux partager, sans README.
2. Dans un terminal, depuis le dossier `Lecture` :

```bash
git init -b main
git add .
git commit -m "Première version de la bibliothèque"
git remote add origin https://github.com/TON-PSEUDO/bibliotheque.git
git push -u origin main
```

3. Sur GitHub, va dans **Settings > Actions > General > Workflow permissions** et coche **Read and write permissions**, pour que l'Action puisse committer le README.

### 2. Installer Obsidian Git
1. Paramètres > Plugins communautaires > Parcourir > « Git » (auteur : Vinzent03) > Installer > Activer.
2. Dans ses réglages :
   - **Auto commit-and-sync after stopping file edits** : activé.
   - **Auto commit-and-sync interval (minutes)** : 3. C'est le délai d'attente après ta dernière modification. Obsidian sauvegarde toutes les deux secondes : sans ce délai, tu aurais un commit par phrase.
   - **Pull on startup** : activé. Indispensable pour récupérer le README régénéré par GitHub avant de continuer à écrire.
   - **Commit message** : `Bibliothèque : {{numFiles}} fiche(s) modifiée(s) le {{date}}`.

### 3. Vérifier
Modifie une fiche, attends 3 minutes, puis regarde l'onglet **Actions** de ton repo : l'Action « Mettre à jour le README » doit passer au vert, et la page d'accueil du repo affiche ta bibliothèque.

Pour régénérer le README sur ton ordinateur, sans attendre GitHub :

```bash
pip install pyyaml
python scripts/generer_readme.py
```

### Ce qui est public
Tout ce qui est dans le repo est visible si le repo est public : fiches, avis, notes, citations. Si tu veux garder une fiche privée, ajoute son chemin dans `.gitignore`.
