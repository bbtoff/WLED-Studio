# WLED Studio

**Une seule page web, hébergée chez vous, pour piloter, composer et programmer vos lampes [WLED](https://github.com/wled/WLED).**

![Démonstration simulée de WLED Studio](docs/demo.webp)

⬇️ [Télécharger la vidéo en meilleure qualité (MP4, 7 Mo)](https://github.com/bbtoff/WLED-Studio/raw/main/docs/demo.mp4)

> Démonstration **simulée** : les lampes et les valeurs de Home Assistant sont fictives. Les effets sont calculés par le vrai moteur de WLED, embarqué dans la page.

*English summary: a self-hosted, single-page studio for WLED lamps. Live room view, animated effect previews, GIF studio, weekly planner and Home Assistant text overlays. The interface is in French only for now.*

## Ce que vous pouvez faire

| | |
|---|---|
| ![Scène](docs/scene.jpg) **Voir votre pièce.** Placez chaque lampe avec sa forme réelle, sur une photo si vous voulez, et regardez la lumière en direct. | ![Animations](docs/animations.jpg) **Jouer des animations.** 50 animations prêtes, classées par type, ou vos images, vidéos, textes et dessins. |
| ![Home Assistant](docs/home-assistant.jpg) **Afficher des infos de Home Assistant.** Heure, températures, consommation… dans le segment de votre choix. | ![Planning](docs/planning.jpg) **Programmer à la souris.** Glissez une ambiance ou un GIF sur la semaine, puis étirez le créneau. |

Et aussi :

- **Effets** : tous les effets de votre WLED, en vignettes animées avec vos couleurs.
- **Segments** : découpage à la souris, puis « Enregistrer dans la lampe », avec vérification et reprise au démarrage.
- **Animations** : nature, espace, jeux, drôles, fêtes, voyage et motifs, dessinées pour les petits panneaux et bouclées sans saut.
- **GIF** : recherche par format (GifCities et Wikimedia Commons), adaptation à la taille du panneau.
- **Streaming par le serveur** : la boucle continue quand la page est fermée.
- **Synchro** : ambiances, groupes, extinction différée.
- **Simulateur** : créez des lampes virtuelles pour essayer sans matériel.
- **Téléphone** : la page s'adapte aux petits écrans et s'installe comme une application.

## Installer

Il faut au moins une lampe WLED sur votre réseau local. Rien n'est à installer dans la lampe.

### Unraid

Téléchargez [`wled-studio-install.sh`](wled-studio-install.sh), copiez-le sur votre serveur, puis lancez dans le terminal Unraid :

```bash
bash wled-studio-install.sh
```

Le script crée le conteneur, choisit un port libre et affiche le mot de passe. Relancez une version plus récente pour mettre à jour : le mot de passe, le port et vos réglages sont conservés.

### Docker Compose

```bash
git clone https://github.com/bbtoff/WLED-Studio.git
cd WLED-Studio
PASSWORD=un-long-mot-de-passe SUBNETS=192.168.1 docker compose up -d
```

Ouvrez ensuite `http://adresse-du-serveur:8788`.

### Python seul

Python 3.13 suffit, sans aucune dépendance :

```bash
PASSWORD=un-long-mot-de-passe SUBNETS=192.168.1 DATA=./data python app/server.py
```

La page est alors sur le port 8080.

### Réglages

| Variable | Rôle |
|---|---|
| `PASSWORD` | Mot de passe de la page, 8 caractères au moins |
| `SUBNETS` | Trois premiers nombres de l'adresse des lampes, séparés par des virgules |
| `PORT` | Port d'écoute, 8080 par défaut |
| `DATA` | Dossier des réglages, `/data` par défaut |
| `FUSEAU` | Fuseau horaire au format POSIX, heure de Paris par défaut |

## Relier Home Assistant

1. Dans Home Assistant : votre profil › Sécurité › Jetons d'accès longue durée › Créer un jeton.
2. Dans WLED Studio : onglet **Home Assistant**, collez l'adresse et le jeton.
3. Dans **Contrôle**, choisissez un segment, puis **Afficher des infos**.

Le jeton reste sur votre serveur et n'est jamais renvoyé à la page. Les valeurs sont relues au moins toutes les 30 secondes.

## Sécurité et vie privée

- Tout passe par votre serveur, protégé par mot de passe. Pour y accéder depuis l'extérieur, placez-le derrière un proxy en HTTPS.
- Le serveur ne contacte Internet que pour la recherche de GIF : les mots cherchés sont envoyés à GifCities et à Wikimedia Commons. GifCities n'est pas filtré et les droits de ses images sont inconnus.
- Aucune statistique, aucun compte, aucun service en ligne obligatoire.

## Limites connues

- Interface en français uniquement.
- Le texte défilant de WLED n'affiche ni les accents ni le signe °.
- WLED range ce texte dans le nom du segment : renommer le segment remplace donc le texte.

## Développer

```
app/        la page, le serveur et le modèle Unraid
outils/     construction de l'installateur
tests/      tests du serveur, avec une fausse lampe et un faux Home Assistant
docs/       images et vidéo de présentation
```

```bash
python tests/test_flux.py app              # streaming par le serveur
python tests/test_gif_planning.py app      # recherche de GIF et planning (Internet requis)
python tests/test_home_assistant.py app    # infos Home Assistant
python outils/construire.py                # refait wled-studio-install.sh
```

La fausse lampe écoute sur le port 80 d'adresses `127.0.0.x`, ce qui peut demander des droits d'administrateur sous Linux.

## Licence

[EUPL-1.2](LICENSE), comme WLED. La page embarque un moteur d'effets compilé en WebAssembly depuis [WLED 16.1.0](https://github.com/wled/WLED/tree/v16.1.0), © 2016 – aujourd'hui Christian Schwinne et les contributeurs de WLED.

Le moteur est fourni compilé, dans `app/index.html`. Le code des effets est celui de WLED 16.1.0, lié ci-dessus ; la petite enveloppe C++ qui a servi à le compiler n'est pas encore dans ce dépôt.

Projet indépendant, sans lien officiel avec WLED ni Home Assistant.
