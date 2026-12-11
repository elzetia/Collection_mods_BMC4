"""Régénère index.toml et pack.toml à partir des fichiers du dépôt.

À lancer après CHAQUE changement dans mods/, resourcepacks/, etc. (ajout, mise à jour, suppression) :

    python outils/generer_index.py

packwiz-installer (chez chaque joueur) lit pack.toml, puis index.toml, puis télécharge chaque fichier listé
dont l'empreinte a changé. Un fichier retiré d'index.toml est supprimé chez les joueurs (seulement s'il avait
été installé par packwiz).
"""
from __future__ import annotations

import datetime
import hashlib
import re
import sys
import zipfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
# Seuls ces dossiers sont envoyés aux joueurs (ils correspondent aux dossiers de l'instance Minecraft).
DOSSIERS = ["mods", "resourcepacks", "shaderpacks", "config", "defaultconfigs", "kubejs"]
IGNORES = {"desktop.ini", "thumbs.db", ".ds_store"}

NOM_PACK = "BMC4 - ajouts du serveur"
MINECRAFT = "1.20.1"
FORGE = "47.4.20"


def empreinte(chemin: Path) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def chaine_toml(texte: str) -> str:
    return '"' + texte.replace("\\", "\\\\").replace('"', '\\"') + '"'


def mod_ids(jar: Path) -> list[str]:
    """Les identifiants de mod déclarés dans un jar Forge (pour repérer deux versions du même mod)."""
    try:
        with zipfile.ZipFile(jar) as z:
            texte = z.read("META-INF/mods.toml").decode("utf-8", "replace")
    except (KeyError, zipfile.BadZipFile, OSError):
        return []
    ids, section = [], ""
    for ligne in texte.splitlines():
        ligne = ligne.strip()
        if ligne.startswith("["):
            section = ligne.split("#")[0].strip()
            continue
        # Seuls les modId de la section [[mods]] comptent ; ceux de [[dependencies.x]] sont des dépendances.
        m = re.match(r'modId\s*=\s*"([^"]+)"', ligne)
        if m and section == "[[mods]]":
            ids.append(m.group(1))
    return ids


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    fichiers: list[Path] = []
    for dossier in DOSSIERS:
        base = RACINE / dossier
        if base.is_dir():
            fichiers += [p for p in base.rglob("*") if p.is_file() and p.name.lower() not in IGNORES]
    fichiers.sort(key=lambda p: p.relative_to(RACINE).as_posix().lower())

    # Garde-fou : deux jars qui déclarent le même mod feraient planter le jeu des joueurs.
    vus: dict[str, str] = {}
    erreurs = []
    for jar in (RACINE / "mods").glob("*.jar"):
        for mid in mod_ids(jar):
            if mid == "forge" or mid == "minecraft":
                continue
            if mid in vus:
                erreurs.append(f"le mod « {mid} » est dans {vus[mid]} ET dans {jar.name} : retire l'ancienne version")
            vus[mid] = jar.name
    if erreurs:
        for e in erreurs:
            print("ERREUR :", e)
        return 1

    lignes = ['hash-format = "sha256"', ""]
    for f in fichiers:
        lignes += ["[[files]]", f"file = {chaine_toml(f.relative_to(RACINE).as_posix())}",
                   f"hash = {chaine_toml(empreinte(f))}", ""]
    index = "\n".join(lignes)
    (RACINE / "index.toml").write_bytes(index.encode("utf-8"))

    version = datetime.datetime.now().strftime("%Y.%m.%d-%H%M")
    pack = "\n".join([
        f"name = {chaine_toml(NOM_PACK)}",
        f"version = {chaine_toml(version)}",
        'pack-format = "packwiz:1.1.0"',
        "",
        "[index]",
        'file = "index.toml"',
        'hash-format = "sha256"',
        f"hash = {chaine_toml(hashlib.sha256(index.encode('utf-8')).hexdigest())}",
        "",
        "[versions]",
        f"minecraft = {chaine_toml(MINECRAFT)}",
        f"forge = {chaine_toml(FORGE)}",
        "",
    ])
    (RACINE / "pack.toml").write_bytes(pack.encode("utf-8"))

    print(f"index.toml : {len(fichiers)} fichiers. pack.toml : version {version}.")
    print("Pense à envoyer le tout sur GitHub (git add -A, git commit, git push).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
