# WLED Studio

**Français** · [English](README.en.md)

**Une seule page web, hébergée chez vous, pour piloter, composer et programmer vos lampes [WLED](https://github.com/wled/WLED).**

![Démonstration simulée de WLED Studio](docs/demo.webp)

⬇️ [Télécharger la vidéo en meilleure qualité (MP4, 5 Mo)](https://github.com/bbtoff/WLED-Studio/raw/main/docs/demo.mp4)

> Démonstration **simulée** : les lampes et les valeurs de Home Assistant sont fictives. Les effets sont calculés par le vrai moteur de WLED, embarqué dans la page.

*English documentation: [README.en.md](README.en.md). The interface is available in English and French.*

## En bref

Trois onglets suffisent, avec le même principe partout : à gauche ce que vous regardez, à droite un seul panneau pour tout régler.

![Maison](docs/maison.jpg)

| Onglet | À quoi il sert |
|---|---|
| [Maison](#maison) | Voir la pièce, toucher une lampe, et tout régler au même endroit : effet, couleur, animation, texte, infos, horaires |
| [Planning](#planning) | Programmer la semaine à la souris |
| [Atelier](#atelier) | [Studio GIF](#studio-gif), [Scène](#scène), [Montage](#montage-guidé), [Simulateur](#simulateur-de-panneaux), [Synchro](#synchro), Appareil et [Home Assistant](#home-assistant) |

## Maison

Touchez une lampe : son panneau pose deux questions.

- **Quoi ?** Un effet, une couleur, une animation, un texte, les infos de la maison ou un préréglage.
- **Quand ?** Maintenant, avec une extinction après un délai, ou chaque semaine : le planning reprend ce que la lampe montre.

![Animations](docs/animations.jpg)

- **Recherche** : tapez ce que vous voulez faire, par exemple « température » ou « minuterie », et le bon réglage s'ouvre.
- **Plusieurs lampes ensemble** : ajoutez-les avec « Régler avec », copiez l'état de la première, ou gardez-les synchronisées même page fermée.
- **Groupes de lampes** : donnez un nom à une sélection (salon, étage…), puis retrouvez-la d'un clic. Une lampe peut être dans plusieurs groupes.
- **Ambiances** : un bouton remet plusieurs lampes dans l'état enregistré.
- **Toute la maison** : tout allumer, tout éteindre, éteindre plus tard, luminosité générale.
- **Effets** : tous ceux de WLED en vignettes animées, avec vos couleurs. Recherche, favoris, filtres son, palette et 2D.
- **Couleurs** : trois couleurs par segment, blancs, températures, palettes de WLED et création de palettes.
- **Zones** : découpage de la lampe en segments à la souris, par le bouton « Zones (segments) » de la lampe. « Mettre devant » et « Mettre derrière » choisissent celui qu'on voit quand deux segments se chevauchent, et « Pochoir » laisse voir le fond autour d'un texte. Miroir, opacité, modes de mélange expliqués. « Enregistrer dans la lampe » les fait revenir au démarrage.
- **Préréglages et playlists** : créés, modifiés et lancés depuis la page, stockés dans la lampe.
- **Minuterie et transitions** : baisse progressive pour s'endormir, style de passage entre deux effets.

Ici, un texte passe devant un effet, en mélange « Pochoir » :

![Zones, devant et derrière](docs/zones.jpg)

Sur téléphone, la liste des lampes s'affiche d'abord, puis le panneau occupe tout l'écran.

![Sur téléphone](docs/telephone.jpg)

## Planning

![Planning](docs/planning.jpg)

- Glissez une ambiance, un groupe de lampes ou un GIF sur la semaine, déplacez-le, étirez-le. Touchez un créneau pour le régler dans le panneau, à côté de la semaine.
- Un groupe, ou des lampes au choix : allumer, éteindre, une couleur ou un effet, avec la luminosité voulue.
- Heure fixe, lever ou coucher du soleil, plusieurs jours à la fois.
- À la fin d'un créneau : lampes éteintes ou, au choix, retour à ce qu'elles faisaient avant.
- Exécuté par le serveur, page fermée.

## Atelier

Les outils pour préparer, brancher et créer.

### Simulateur de panneaux

**« Qu'est-ce que ça donnerait si je posais mes panneaux comme ça ? »** Le simulateur répond sans rien brancher, avec un vrai effet WLED affiché sur votre disposition.

![Simulateur de panneaux](docs/simulateur.jpg)

- **Jusqu'à 18 panneaux**, de 1 × 1 à 64 × 64 LED chacun, placés en carré, en ligne, en colonne ou sur deux lignes, puis déplacés un par un à la souris. Les bords s'aimantent.
- **Rotation** par quart de tour, d'un double-clic. Une flèche montre le haut du panneau, un point vert sa première LED.
- **Avant et après réglage** : « WLED pas encore réglé » montre l'image brouillée que vous verriez en tournant un panneau sans adapter la configuration. « WLED réglé » montre le résultat final.
- **Câbles** : le trajet des données est dessiné et sa longueur estimée. « Raccourcir les câbles » cherche les meilleures orientations.
- **Chiffres utiles** : taille réelle en centimètres, nombre de LED, courant maximal en blanc, fluidité estimée, part de l'image perdue dans les espaces vides.
- **Câblage interne** : coin de départ, lignes ou colonnes, serpentin ou non.
- **Contenu au choix** : effet, texte, votre image ou vidéo, ou une lettre F pour repérer un sens ou un miroir.
- **Alertes** : panneaux qui se chevauchent, ensemble trop grand pour WLED.
- **Aller-retour avec la lampe** : partez de la disposition d'une lampe existante, puis reportez le résultat dans Montage. Rien n'est envoyé sans votre confirmation.

| Panneau tourné, WLED pas encore réglé | Même disposition dans Montage |
|---|---|
| ![Avant réglage](docs/simulateur-avant.jpg) | ![Montage](docs/montage.jpg) |

#### Lampes virtuelles

Pas de matériel sous la main ? Créez un ruban (jusqu'à 1500 LED) ou une matrice (jusqu'à 128 × 128) virtuels. Ils se pilotent comme de vraies lampes, avec effets, segments et préréglages.

### Montage guidé

- Rubans et panneaux décrits sur un schéma animé qui suit le trajet des données.
- Type de puce, broche, ordre des couleurs, sens, LED à ignorer, plusieurs sorties et limite de courant, chaque réglage avec son explication.
- **Tests sur la lampe** : orientation, alignement des lignes, couleurs, sens et comptage des LED. Dites ce que vous voyez, la page corrige le schéma.
- Alertes : broche utilisée deux fois, alimentation sans protection, trop de LED sur une sortie.

### Scène

![Scène](docs/scene.jpg)

- Chaque lampe avec sa forme : ligne, cadre de télé, cercle, étagère, spirale, étoile, cœur, matrice, ou tracé dessiné à la main.
- Photo de la pièce en fond, plein écran, lumière réelle ou simulée.

### Studio GIF

![Studio GIF](docs/studio-gif.jpg)

- **50 animations prêtes**, redessinées selon la taille du panneau et classées par type : nature, espace, jeux, drôles, fêtes, voyage et motifs.
- **Images, GIF et vidéos** : cadrage, luminosité, contraste, saturation et gamma.
- **Recherche de GIF** par format, sur GifCities et Wikimedia Commons.
- **Texte** défilant et **dessin** image par image.
- **Trois façons de jouer** : GIF enregistré dans la lampe, streaming depuis la page, ou streaming depuis le serveur, qui continue page fermée. Le GIF dans la lampe est le plus fluide : le streaming passe par le Wi-Fi et peut ramer. Les animations de Maison sont gardées dans la lampe quand elle le permet.
- **Une image sur plusieurs lampes**, répartie selon leur place dans la scène.

### Synchro

![Synchro](docs/synchro.jpg)

- Choisissez une lampe meneuse et ses suiveuses : le lien est gardé par les lampes elles-mêmes, page fermée.
- Schéma des liaisons, résumé en phrases claires et signalement des réglages incohérents.
- « Recaler » remet toutes les animations en phase.

### Appareil

Signal Wi-Fi, consommation estimée, mémoire, version, accès aux pages de configuration de WLED.

### Home Assistant

![Home Assistant](docs/home-assistant.jpg)

- Cochez l'heure, une température ou tout autre capteur : le texte s'affiche dans le segment choisi et reste à jour, page fermée.
- **Apparence** : police, couleur unie, dégradé ou palette, vitesse, position, traînée et sens des lettres se règlent pour chaque texte, avec l'aperçu au-dessus.
- Une icône, animée ou fixe, peut accompagner le texte, à gauche, à droite ou au-dessus : 27 dessins fournis, votre propre image ou GIF, ou un GIF trouvé en ligne. Une icône animée est jouée par la lampe elle-même, qui ne lit qu'un GIF à la fois. Une icône fixe se combine avec toutes les animations ; après une coupure, le serveur la redessine en une trentaine de secondes.
- Le texte peut passer devant l'effet en cours au lieu de le remplacer (WLED 16 ou plus récent).
- Pendant un redémarrage de Home Assistant, l'heure continue et la dernière valeur reste affichée 15 minutes ; elle devient ensuite « -- », puis revient seule.
- Le jeton reste sur votre serveur et n'est jamais renvoyé à la page.

Pour relier Home Assistant :

1. Dans Home Assistant : votre profil › Sécurité › Jetons d'accès longue durée › Créer un jeton.
2. Dans WLED Studio : **Atelier**, puis **Home Assistant** : collez l'adresse et le jeton.
3. Dans **Maison**, touchez une lampe, puis **Infos maison** et **Choisir les infos**.

## Et partout

- **Détection automatique** des lampes du réseau.
- **Réglages partagés** entre vos appareils : placement, ambiances et planning sont sur le serveur.
- **Français et anglais** : la page suit la langue du navigateur, et le bouton **EN / FR** en change à tout moment.
- **Aide intégrée** : une explication par écran et un « ? » à côté des réglages.
- **Téléphone** : la page s'adapte aux petits écrans et s'installe comme une application.

## Installer

Il faut au moins une lampe WLED sur votre réseau local. Rien n'est à installer dans la lampe.

### Unraid

Téléchargez [`wled-studio-install.sh`](wled-studio-install.sh), copiez-le sur votre serveur, puis lancez dans le terminal Unraid :

```bash
bash wled-studio-install.sh
```

Le script crée le conteneur, choisit un port libre et affiche le mot de passe. Ses messages suivent la langue d'Unraid (français ou anglais) ; pour choisir, ajoutez `fr` ou `en` à la fin de la commande. Relancez une version plus récente pour mettre à jour : le mot de passe, le port et vos réglages sont conservés.

Pour passer une installation faite par ce script à l'image Docker publique, sans perdre vos réglages :

```bash
curl -fsSLO https://raw.githubusercontent.com/bbtoff/WLED-Studio/main/outils/passer-a-l-image.sh
bash passer-a-l-image.sh
```

Le mot de passe, le port et les réseaux sont conservés, les réglages sont copiés par précaution, et l'ancien conteneur est remis en route si le nouveau ne répond pas.

### Image Docker

L'image publique est `ghcr.io/bbtoff/wled-studio:latest` (amd64 et arm64) :

```bash
docker run -d --name wled-studio -p 8788:8080 -v wled-studio:/data \
  -e PASSWORD=un-long-mot-de-passe -e SUBNETS=192.168.1 --restart=unless-stopped ghcr.io/bbtoff/wled-studio:latest
```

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
| `TZ` | Fuseau horaire, par exemple `Europe/Paris` ; Unraid le fournit. Heure de Paris par défaut |
| `FUSEAU` | Fuseau horaire au format POSIX, prioritaire sur `TZ` |

## Sécurité et vie privée

- Tout passe par votre serveur, protégé par mot de passe. Pour y accéder depuis l'extérieur, placez-le derrière un proxy en HTTPS.
- Le serveur ne contacte Internet que pour la recherche de GIF : les mots cherchés sont envoyés à GifCities et à Wikimedia Commons. GifCities n'est pas filtré et les droits de ses images sont inconnus.
- Aucune statistique, aucun compte, aucun service en ligne obligatoire.

## Limites connues

- Les noms fournis par la lampe (effets, palettes) restent ceux de WLED, en anglais.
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
python tests/test_icones.py app            # icônes animées à côté des infos
python tests/test_icones_fixes.py app      # icônes fixes et texte devant un effet
python tests/test_style.py app             # police, couleurs et vitesse des textes
python tests/test_equipes.py app           # groupes de lampes programmés
python outils/construire.py                # refait wled-studio-install.sh
```

Le code est écrit en français. Les textes anglais sont dans `app/index.html` : `EN` pour les textes fixes, `EN_MOTIFS` pour les phrases à trous.

La fausse lampe écoute sur le port 80 d'adresses `127.0.0.x`, ce qui peut demander des droits d'administrateur sous Linux.

## Licence

[EUPL-1.2](LICENSE), comme WLED. La page embarque un moteur d'effets compilé en WebAssembly depuis [WLED 16.1.0](https://github.com/wled/WLED/tree/v16.1.0), © 2016 – aujourd'hui Christian Schwinne et les contributeurs de WLED.

Le moteur est fourni compilé, dans `app/index.html`. Le code des effets est celui de WLED 16.1.0, lié ci-dessus ; la petite enveloppe C++ qui a servi à le compiler n'est pas encore dans ce dépôt.

Projet indépendant, sans lien officiel avec WLED ni Home Assistant.
