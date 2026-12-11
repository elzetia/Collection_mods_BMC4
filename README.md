# Pack BMC4 du serveur

Ce dépôt contient ce que les joueurs du serveur ont **en plus** du modpack BMC4 v63hf :

- les mods faits maison ;
- la traduction française ;
- le pack de ressources des recettes.

Avec Prism Launcher, ces fichiers se mettent à jour **tout seuls à chaque lancement du jeu**. Plus besoin de
s'échanger des fichiers sur Discord.

Adresse du pack (à copier dans Prism, étape 4) :

```
https://raw.githubusercontent.com/elzetia/Collection_mods_BMC4/main/pack.toml
```

---

## Pour les joueurs : installation (une seule fois)

### 1. Installer Prism Launcher

Télécharge-le sur [prismlauncher.org](https://prismlauncher.org) (version Windows), installe-le, puis ajoute ton
compte Microsoft (en haut à droite : **Comptes**).

### 2. Créer l'instance BMC4

**A. Tu as déjà BMC4 dans l'appli CurseForge (le plus rapide)**

1. Dans Prism : **Ajouter une instance** → **Personnalisé** → Minecraft **1.20.1**, chargeur **Forge 47.4.20**.
   Appelle-la « BMC4 » → **OK**.
2. Sélectionne l'instance → **Dossier**. Ouvre le sous-dossier `minecraft` (ou `.minecraft`). Crée-le s'il
   n'existe pas.
3. Ouvre ton ancien dossier `curseforge\minecraft\Instances\Better MC [FORGE] BMC4`. Copie **tout son contenu**
   dans ce dossier `minecraft`, sauf `saves`, `logs` et `crash-reports`.
4. Dans le `mods` copié, supprime les mods maison que tu avais reçus sur Discord (`livrereseau`,
   `marmitereseau`, `fastrecipebook`, `bmc4_filets`, `atelier-des-golems`, `journalbmc`). La mise à jour
   automatique les remettra dans la bonne version.

**B. Tu n'as pas BMC4**

1. Dans Prism : **Ajouter une instance** → **CurseForge**, cherche « BMC4 ». Choisis la version **v63hf**, la même
   que le serveur.
2. Prism affiche une liste de mods « bloqués » : leurs auteurs interdisent le téléchargement en dehors de
   CurseForge. Clique chaque lien et télécharge le fichier : Prism le récupère dans ton dossier Téléchargements.
3. Une fois l'instance créée : **Modifier** → **Mods**. Désactive **Aether Delight** et
   **Explore Ruins: The Aether**, qui sont désactivés dans la version de référence.

### 3. Donner assez de mémoire

**Modifier** → **Paramètres** → **Java** : coche « Mémoire », puis mets la mémoire maximale à **8192 Mo** au moins
(10 à 12 Go si ton PC a 16 Go de RAM ou plus).

### 4. Brancher la mise à jour automatique

1. Télécharge
   [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar)
   (99 Ko).
2. Mets-le dans le dossier `minecraft` de l'instance (le même qu'à l'étape 2).
3. **Modifier** → **Paramètres** → onglet **Commandes personnalisées** : coche la case, puis colle ceci dans
   **Commande de pré-lancement** :

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/elzetia/Collection_mods_BMC4/main/pack.toml
   ```

### 5. Premier lancement

Lance l'instance. Une petite fenêtre télécharge les ajouts, puis le jeu démarre. Ensuite :

- **Options** → **Packs de ressources** : active **BMC4 Traduction FR** (tout en haut de la liste) et
  **BMC4-recettes** ;
- **Options** → **Langue** : Français.

C'est fini. À chaque lancement, Prism vérifie le pack et ne télécharge que ce qui a changé (une seconde quand il
n'y a rien de neuf).

---

## Tu restes sur CurseForge ?

C'est possible, par exemple si Prism n'arrive pas à connecter ton compte Microsoft. Les mises à jour du pack ne
sont alors pas automatiques : il faut lancer un raccourci avant de jouer.

1. Télécharge [Mettre-a-jour-BMC4.bat](pour-curseforge/Mettre-a-jour-BMC4.bat) : sur la page qui s'ouvre, clique
   sur l'icône **Télécharger** (« Download raw file »). Range-le sur ton bureau.
2. **Avant chaque partie**, double-clique dessus. Une fenêtre vérifie le pack, télécharge ce qui a changé, puis se
   ferme toute seule. Lance ensuite BMC4 depuis CurseForge.
3. La première fois, Windows peut afficher « Windows a protégé votre ordinateur » : clique sur **Informations
   complémentaires**, puis **Exécuter quand même**. Au premier passage, le raccourci retire aussi les mods maison
   que tu avais reçus sur Discord : il remet les bonnes versions.
4. Active les packs de ressources **BMC4 Traduction FR** (tout en haut) et **BMC4-recettes**, comme à l'étape 5.

Le raccourci trouve tout seul l'instance BMC4 dans le dossier CurseForge habituel. S'il dit « Je ne trouve pas ton
instance BMC4 », mets-le dans le dossier de l'instance (dans CurseForge : les trois points de BMC4 → **Ouvrir le
dossier**) et lance-le depuis là.

---

## Pour ceux qui mettent le pack à jour

Il faut Python 3 et Git.

1. Mets le nouveau fichier dans `mods/` (ou `resourcepacks/`) et **supprime l'ancienne version**.
2. Régénère la liste :

   ```
   python outils/generer_index.py
   ```

   Le script refuse de continuer si deux jars déclarent le même mod : deux versions du même mod feraient planter
   le jeu.
3. Envoie sur GitHub :

   ```
   git add -A
   git commit -m "Livre réseau 1.0.1"
   git push
   ```

Les joueurs reçoivent le changement à leur prochain lancement. GitHub peut mettre jusqu'à 5 minutes à servir la
nouvelle version.

### Règles

- **Seulement des fichiers que vous avez le droit de partager** : vos mods maison, vos packs. Les mods d'autres
  auteurs viennent de BMC4 ou de CurseForge, pas de ce dépôt (il est public).
- **Un mod qui ajoute du contenu** (blocs, objets, recettes) doit aussi être installé sur le serveur.
- **Un mod qui ne sert qu'au serveur** (comme Golem Trieur) n'a rien à faire ici.
- **Rien de privé** : ni l'adresse du serveur, ni mot de passe, ni information personnelle. Le dépôt est public.

### Donner l'accès à quelqu'un

Sur GitHub, dans le dépôt : **Settings** → **Collaborators** → **Add people**.

### Comment ça marche

- `pack.toml` donne la version du pack et l'empreinte de `index.toml`.
- `index.toml` liste chaque fichier avec son empreinte SHA-256.
- Chez chaque joueur, `packwiz-installer` télécharge ce qui manque ou a changé, et supprime ce qu'il avait installé
  puis qui a été retiré de la liste. Il ne touche jamais aux autres fichiers (les mods de BMC4, tes réglages).
- `.gitattributes` empêche Git de modifier les fins de ligne. Sinon, les empreintes ne correspondraient plus aux
  fichiers servis par GitHub.
