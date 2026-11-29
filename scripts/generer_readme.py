#!/usr/bin/env python3
"""Génère le README.md de la bibliothèque à partir des fiches Obsidian.

Lit les propriétés (frontmatter YAML) de chaque fiche et produit un README
lisible sur GitHub : lectures en cours, prochaines lectures, livres lus,
séries, univers et listes de lecture.

Usage : python scripts/generer_readme.py [dossier_du_coffre]
"""

import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote

import yaml

DOSSIERS_IGNORES = {"Templates", "scripts", ".github", ".obsidian", ".trash", ".git"}
FICHIERS_IGNORES = {"README.md"}
LIEN_WIKI = re.compile(r"^\[\[([^\]|#]*)(?:[|#][^\]]*)?\]\]$")


def lire_fiche(chemin):
    """Renvoie le frontmatter (dict) et le corps d'une fiche."""
    texte = chemin.read_text(encoding="utf-8")
    if not texte.startswith("---"):
        return {}, texte
    morceaux = texte.split("---", 2)
    if len(morceaux) < 3:
        return {}, texte
    try:
        proprietes = yaml.safe_load(morceaux[1]) or {}
    except yaml.YAMLError as erreur:
        print(f"Propriétés illisibles dans {chemin} : {erreur}", file=sys.stderr)
        proprietes = {}
    if not isinstance(proprietes, dict):
        proprietes = {}
    return proprietes, morceaux[2]


def nom_cible(valeur):
    """Extrait le nom de la fiche visée par une valeur du type "[[Nom]]"."""
    if valeur is None:
        return ""
    if isinstance(valeur, list):
        valeur = valeur[0] if valeur else ""
        # YAML lit [[Nom]] non guillemeté comme une liste imbriquée
        if isinstance(valeur, list):
            valeur = valeur[0] if valeur else ""
    texte = str(valeur).strip()
    correspondance = LIEN_WIKI.match(texte)
    if correspondance:
        return correspondance.group(1).strip()
    return texte


def texte_cellule(valeur):
    """Met une valeur en forme pour une cellule de tableau Markdown."""
    if valeur is None or valeur == "":
        return ""
    if isinstance(valeur, (date, datetime)):
        return valeur.strftime("%d/%m/%Y")
    if isinstance(valeur, list):
        return ", ".join(texte_cellule(v) for v in valeur if v)
    return str(valeur).replace("|", "\\|").replace("\n", " ").strip()


def cle_date(valeur):
    if isinstance(valeur, datetime):
        return valeur.date()
    if isinstance(valeur, date):
        return valeur
    if isinstance(valeur, str):
        try:
            return date.fromisoformat(valeur.strip())
        except ValueError:
            pass
    return date.min


def nombre(valeur):
    try:
        return float(valeur)
    except (TypeError, ValueError):
        return None


class Bibliotheque:
    def __init__(self, racine):
        self.racine = racine
        self.fiches = []
        self.par_nom = {}
        for chemin in sorted(racine.rglob("*.md")):
            relatif = chemin.relative_to(racine)
            if relatif.parts[0] in DOSSIERS_IGNORES or relatif.name in FICHIERS_IGNORES:
                continue
            proprietes, corps = lire_fiche(chemin)
            fiche = {"nom": chemin.stem, "chemin": relatif, "props": proprietes, "corps": corps}
            self.fiches.append(fiche)
            self.par_nom[chemin.stem.lower()] = fiche

    def lien(self, nom):
        """Lien Markdown vers une fiche, ou texte simple si elle n'existe pas."""
        if not nom:
            return ""
        fiche = self.par_nom.get(nom.lower())
        if fiche is None:
            return texte_cellule(nom)
        url = "/".join(quote(partie) for partie in fiche["chemin"].parts)
        return f"[{texte_cellule(fiche['nom'])}]({url})"

    def lien_fiche(self, fiche):
        return self.lien(fiche["nom"])

    def lien_propriete(self, fiche, cle):
        return self.lien(nom_cible(fiche["props"].get(cle)))

    def de_type(self, *types):
        return [f for f in self.fiches if f["props"].get("type") in types]


def tableau(entetes, lignes):
    if not lignes:
        return "*Rien pour le moment.*\n"
    sortie = ["| " + " | ".join(entetes) + " |", "|" + "|".join("---" for _ in entetes) + "|"]
    for ligne in lignes:
        sortie.append("| " + " | ".join(ligne) + " |")
    return "\n".join(sortie) + "\n"


def note_sur_dix(valeur):
    n = nombre(valeur)
    if n is None:
        return ""
    return f"{n:g}/10"


def generer(racine):
    biblio = Bibliotheque(racine)
    livres = biblio.de_type("livre", "compagnon")

    en_cours = [f for f in livres if f["props"].get("statut") == "en cours"]
    a_lire = [f for f in livres if f["props"].get("statut") in ("à lire", "wishlist")]
    lus = [f for f in livres if f["props"].get("statut") == "lu"]
    lus.sort(key=lambda f: cle_date(f["props"].get("date-fin")), reverse=True)
    a_lire.sort(key=lambda f: cle_date(f["props"].get("ajouté")), reverse=True)

    parties = []
    parties.append("# Ma bibliothèque\n")
    parties.append(
        "Mes lectures, mes envies et mes avis, tenus dans Obsidian. "
        "Ce fichier est généré automatiquement à partir des fiches : ne pas le modifier à la main. "
        "Le fonctionnement du système est décrit dans [LISEZ-MOI](LISEZ-MOI.md).\n"
    )
    parties.append(f"Dernière mise à jour : {date.today().strftime('%d/%m/%Y')}.\n")

    parties.append("## En chiffres\n")
    parties.append(
        f"- Livres lus : {len(lus)}\n"
        f"- En cours : {len(en_cours)}\n"
        f"- À lire : {len(a_lire)}\n"
        f"- Séries suivies : {len(biblio.de_type('série'))}\n"
    )

    parties.append("## En cours de lecture\n")
    parties.append(tableau(
        ["Livre", "Auteur", "Série", "Commencé le"],
        [[biblio.lien_fiche(f), biblio.lien_propriete(f, "auteur"),
          biblio.lien_propriete(f, "série"), texte_cellule(f["props"].get("date-début"))]
         for f in en_cours],
    ))

    parties.append("## Prochaines lectures\n")
    lignes = []
    for f in a_lire:
        p = f["props"]
        edition = texte_cellule(p.get("édition-souhaitée"))
        lien_achat = p.get("lien-achat")
        if lien_achat:
            edition = f"{edition} ([acheter]({lien_achat}))" if edition else f"[acheter]({lien_achat})"
        lignes.append([
            biblio.lien_fiche(f),
            biblio.lien_propriete(f, "auteur"),
            biblio.lien_propriete(f, "série") or biblio.lien_propriete(f, "univers"),
            edition,
        ])
    parties.append(tableau(["Livre", "Auteur", "Série ou univers", "Édition souhaitée"], lignes))

    parties.append("## Lus\n")
    parties.append(tableau(
        ["Livre", "Auteur", "Note", "Fini le"],
        [[biblio.lien_fiche(f), biblio.lien_propriete(f, "auteur"),
          note_sur_dix(f["props"].get("note")), texte_cellule(f["props"].get("date-fin"))]
         for f in lus],
    ))

    parties.append("## Séries\n")
    lignes = []
    for serie in sorted(biblio.de_type("série"), key=lambda f: f["nom"].lower()):
        tomes = [f for f in livres if nom_cible(f["props"].get("série")).lower() == serie["nom"].lower()]
        nb_lus = sum(1 for t in tomes if t["props"].get("statut") == "lu")
        total = serie["props"].get("nb-tomes") or len(tomes)
        lignes.append([
            biblio.lien_fiche(serie),
            biblio.lien_propriete(serie, "auteur"),
            f"{nb_lus} / {total}",
            texte_cellule(serie["props"].get("statut")),
            texte_cellule(serie["props"].get("édition-souhaitée")),
        ])
    parties.append(tableau(["Série", "Auteur", "Lus", "Statut", "Édition collectionnée"], lignes))

    parties.append("## Univers\n")
    lignes = []
    for univers in sorted(biblio.de_type("univers"), key=lambda f: f["nom"].lower()):
        nom = univers["nom"].lower()
        lies = [f for f in livres if nom_cible(f["props"].get("univers")).lower() == nom]
        series = [f for f in biblio.de_type("série") if nom_cible(f["props"].get("univers")).lower() == nom]
        lignes.append([
            biblio.lien_fiche(univers),
            biblio.lien_propriete(univers, "auteur"),
            str(len(series)),
            str(len(lies)),
        ])
    parties.append(tableau(["Univers", "Auteur", "Séries", "Livres"], lignes))

    parties.append("## Listes de lecture\n")
    lignes = []
    for liste in sorted(biblio.de_type("liste"), key=lambda f: f["nom"].lower()):
        faits = len(re.findall(r"^\s*- \[[xX]\]", liste["corps"], re.MULTILINE))
        total = len(re.findall(r"^\s*- \[[ xX]\]", liste["corps"], re.MULTILINE))
        lignes.append([biblio.lien_fiche(liste), f"{faits} / {total}"])
    parties.append(tableau(["Liste", "Avancement"], lignes))

    return "\n".join(parties)


def main():
    racine = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    contenu = generer(racine)
    (racine / "README.md").write_text(contenu, encoding="utf-8")
    print(f"README.md généré dans {racine}")


if __name__ == "__main__":
    main()
