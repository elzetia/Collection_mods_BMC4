# Instructions pour Claude : dépôt du pack BMC4

Ce dépôt est un pack **packwiz** servi en brut par GitHub. Les joueurs d'un serveur Minecraft privé
(Forge 1.20.1, Forge 47.4.20, modpack CurseForge « Better MC [FORGE] BMC4 » v63hf) l'utilisent avec
Prism Launcher : une commande de pré-lancement lance `packwiz-installer-bootstrap.jar` sur
`https://raw.githubusercontent.com/<compte>/<dépôt>/main/pack.toml`. Le dépôt ne contient que ce qui s'ajoute
à BMC4 : mods maison, traduction française, pack de ressources des recettes.

Les personnes qui maintiennent ce dépôt parlent français : réponds-leur en français.

## Procédure pour toute modification

1. Ajoute, remplace ou supprime les fichiers dans `mods/`, `resourcepacks/`, `shaderpacks/`, `config/`,
   `defaultconfigs/` ou `kubejs/`. Ce sont les seuls dossiers envoyés aux joueurs (voir `DOSSIERS` dans
   `outils/generer_index.py`).
2. Quand un mod change de version, **supprime l'ancien jar**. Sinon, les joueurs auraient deux fois le même mod et
   le jeu planterait. Le script vérifie les `modId` de la section `[[mods]]` et refuse les doublons.
3. Lance `python outils/generer_index.py`. Il régénère `index.toml` (empreintes SHA-256) et `pack.toml` (version
   datée, empreinte de l'index). Ne modifie jamais ces deux fichiers à la main.
4. Commit, puis push sur `main`. Pousse seulement si l'utilisateur l'a demandé : le push publie pour tous les
   joueurs.

## Règles

- Le dépôt est **public** : ni adresse de serveur, ni identifiant, ni information personnelle.
- Ne mets que des fichiers que les mainteneurs ont le droit de redistribuer (mods et packs faits maison). Les mods
  d'autres auteurs viennent de BMC4 ou de CurseForge, jamais d'ici.
- Un mod doit être compatible Forge 1.20.1 / 47.4.20 et utile côté client. Un mod uniquement serveur (Golem
  Trieur, par exemple) n'a rien à faire ici. Un mod qui ajoute du contenu (blocs, objets) doit aussi être
  installé sur le serveur : préviens l'utilisateur.
- Ne retire pas `.gitattributes` (`* -text`). Sinon Git convertit les fins de ligne sous Windows, les empreintes de
  `index.toml` ne correspondent plus aux fichiers servis, et l'installation échoue chez les joueurs.
- Garde les noms de fichiers des jars avec leur version (`monmod-1.2.0.jar`).
- `pour-curseforge/Mettre-a-jour-BMC4.bat` sert aux joueurs restés sur CurseForge. Il lance la même mise à jour à
  la main, et packwiz ne le distribue pas. Au premier passage, il supprime les jars maison reçus à la main, d'après
  une liste de préfixes (`livrereseau`, `marmitereseau`…). Si un nouveau mod maison a circulé à la main avant
  d'entrer dans le pack, ajoute son préfixe à cette liste. Garde le fichier en UTF-8 avec des fins de ligne CRLF.

## Tester avant de pousser

Sers le dépôt en local, puis lance l'installateur dans un dossier vide :

```
python -m http.server 8765 --bind 127.0.0.1
java -jar packwiz-installer-bootstrap.jar -g -s client http://127.0.0.1:8765/pack.toml
```

Le petit serveur de Python refuse parfois des connexions quand l'installateur télécharge en parallèle (« Connection
refused »). C'est le serveur de test qui sature, pas le pack : relance, ou utilise un `ThreadingHTTPServer` avec
`request_queue_size` plus grand. `Finished successfully!` et les empreintes qui correspondent à `index.toml` valent
validation.
