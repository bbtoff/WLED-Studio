# WLED Studio

**Français** · [English](README.en.md)

**Une seule page web, hébergée chez vous, pour piloter, composer et programmer vos lampes [WLED](https://github.com/wled/WLED).**

![Démonstration simulée de WLED Studio](docs/demo.webp)

⬇️ [Télécharger la vidéo en meilleure qualité (MP4, 11 Mo)](https://github.com/bbtoff/WLED-Studio/raw/main/docs/demo.mp4)

> Démonstration **simulée** : les lampes et les valeurs de Home Assistant sont fictives. Les effets sont calculés par le vrai moteur de WLED, embarqué dans la page.

*English documentation: [README.en.md](README.en.md). The interface is available in English and French.*

## En bref

| Écran | À quoi il sert |
|---|---|
| [Simulateur](#simulateur-de-panneaux) | Essayer une disposition de panneaux avant de les poser |
| [Montage](#montage-guidé) | Décrire rubans et panneaux, puis vérifier avec des tests sur la lampe |
| [Scène](#scène) | Voir toute la pièce avec la lumière réelle de chaque lampe |
| [Contrôle](#contrôle) | Effets, couleurs, segments, groupes de lampes et de LED, préréglages, playlists, minuterie |
| [Synchro](#synchro) | Faire suivre plusieurs lampes |
| [Studio GIF](#studio-gif) | Animations, images, vidéos, textes, dessins et streaming |
| [Planning](#planning) | Programmer la semaine à la souris |
| [Home Assistant](#home-assistant) | Afficher l'heure et les valeurs de vos capteurs |

## Simulateur de panneaux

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

### Lampes virtuelles

Pas de matériel sous la main ? Créez un ruban (jusqu'à 1500 LED) ou une matrice (jusqu'à 128 × 128) virtuels. Ils se pilotent comme de vraies lampes, avec effets, segments et préréglages.

## Montage guidé

- Rubans et panneaux décrits sur un schéma animé qui suit le trajet des données.
- Type de puce, broche, ordre des couleurs, sens, LED à ignorer, plusieurs sorties et limite de courant, chaque réglage avec son explication.
- **Tests sur la lampe** : orientation, alignement des lignes, couleurs, sens et comptage des LED. Dites ce que vous voyez, la page corrige le schéma.
- Alertes : broche utilisée deux fois, alimentation sans protection, trop de LED sur une sortie.

## Scène

![Scène](docs/scene.jpg)

- Chaque lampe avec sa forme : ligne, cadre de télé, cercle, étagère, spirale, étoile, cœur, matrice, ou tracé dessiné à la main.
- Photo de la pièce en fond, plein écran, lumière réelle ou simulée.

## Contrôle

![Effets](docs/effets.jpg)

- **Effets** : tous ceux de WLED en vignettes animées, avec vos couleurs. Recherche, favoris, filtres son, palette et 2D.
- **Couleurs** : trois couleurs par segment, blancs, températures, palettes de WLED et création de palettes.
- **Segments** : découpage à la souris, miroir, opacité, modes de mélange. « Enregistrer dans la lampe » les fait revenir au démarrage.
- **Groupes de lampes** : donnez un nom à une sélection de lampes (salon, étage…), puis pilotez-la d'un clic. Une lampe peut être dans plusieurs groupes ; ses groupes s'affichent quand vous la choisissez.
- **Groupes de LED** : choisissez les LED que vous voulez, une par une, par zones ou par numéros, même si elles ne se touchent pas. Le groupe reçoit sa couleur ou son effet par-dessus celui de la lampe, et peut être programmé.
- **Préréglages et playlists** : créés, modifiés et lancés depuis la page, stockés dans la lampe.
- **Minuterie et transitions** : baisse progressive pour s'endormir, style de passage entre deux effets.
- **Appareil** : signal Wi-Fi, consommation estimée, mémoire, version, accès aux pages de configuration de WLED.

![Choix des LED d'un groupe](docs/groupes.jpg)

Pour toutes les lampes à la fois :

- **Tout allumer, tout éteindre, éteindre plus tard**, luminosité générale.
- **Ambiances** : un bouton remet plusieurs lampes dans l'état enregistré.
- **Pilotage groupé** : cochez des lampes pour les régler ensemble, ou copiez l'état de l'une vers les autres.

## Synchro

![Synchro](docs/synchro.jpg)

- Choisissez une lampe meneuse et ses suiveuses : le lien est gardé par les lampes elles-mêmes, page fermée.
- Schéma des liaisons, résumé en phrases claires et signalement des réglages incohérents.
- « Recaler » remet toutes les animations en phase.

## Studio GIF

![Animations](docs/animations.jpg)

- **50 animations prêtes**, classées par type : nature, espace, jeux, drôles, fêtes, voyage et motifs.
- **Images, GIF et vidéos** : cadrage, luminosité, contraste, saturation et gamma.
- **Recherche de GIF** par format, sur GifCities et Wikimedia Commons.
- **Texte** défilant et **dessin** image par image.
- **Trois façons de jouer** : GIF enregistré dans la lampe, streaming depuis la page, ou streaming depuis le serveur, qui continue page fermée.
- **Une image sur plusieurs lampes**, répartie selon leur place dans la scène.

## Planning

![Planning](docs/planning.jpg)

- Glissez une ambiance, un groupe de lampes, un groupe de LED ou un GIF sur la semaine, déplacez-le, étirez-le.
- Un groupe, ou des lampes au choix : allumer, éteindre, une couleur ou un effet, avec la luminosité voulue.
- Heure fixe, lever ou coucher du soleil, plusieurs jours à la fois.
- À la fin d'un créneau : lampes éteintes ou, au choix, retour à ce qu'elles faisaient avant.
- Exécuté par le serveur, page fermée.

## Home Assistant

![Home Assistant](docs/home-assistant.jpg)

- Cochez l'heure, une température ou tout autre capteur : le texte s'affiche dans le segment choisi et reste à jour, page fermée.
- Pendant un redémarrage de Home Assistant, l'heure continue et la dernière valeur reste affichée 15 minutes ; elle devient ensuite « -- », puis revient seule.
- Le jeton reste sur votre serveur et n'est jamais renvoyé à la page.

Pour relier Home Assistant :

1. Dans Home Assistant : votre profil › Sécurité › Jetons d'accès longue durée › Créer un jeton.
2. Dans WLED Studio : onglet **Home Assistant**, collez l'adresse et le jeton.
3. Dans **Contrôle**, choisissez un segment, puis **Afficher des infos**.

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

## Sécurité et vie privée

- Tout passe par votre serveur, protégé par mot de passe. Pour y accéder depuis l'extérieur, placez-le derrière un proxy en HTTPS.
- Le serveur ne contacte Internet que pour la recherche de GIF : les mots cherchés sont envoyés à GifCities et à Wikimedia Commons. GifCities n'est pas filtré et les droits de ses images sont inconnus.
- Aucune statistique, aucun compte, aucun service en ligne obligatoire.

## Limites connues

- Les noms fournis par la lampe (effets, palettes) restent ceux de WLED, en anglais.
- Le texte défilant de WLED n'affiche ni les accents ni le signe °.
- WLED range ce texte dans le nom du segment : renommer le segment remplace donc le texte.
- Un groupe de LED est découpé en segments, dont le nombre est limité par la lampe (32 en général) : des LED très dispersées peuvent demander plusieurs groupes. Un effet se joue dans chaque morceau séparément.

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
python tests/test_groupes.py app           # groupes de LED programmés
python tests/test_equipes.py app           # groupes de lampes programmés
python outils/construire.py                # refait wled-studio-install.sh
```

Le code est écrit en français. Les textes anglais sont dans `app/index.html` : `EN` pour les textes fixes, `EN_MOTIFS` pour les phrases à trous.

La fausse lampe écoute sur le port 80 d'adresses `127.0.0.x`, ce qui peut demander des droits d'administrateur sous Linux.

## Licence

[EUPL-1.2](LICENSE), comme WLED. La page embarque un moteur d'effets compilé en WebAssembly depuis [WLED 16.1.0](https://github.com/wled/WLED/tree/v16.1.0), © 2016 – aujourd'hui Christian Schwinne et les contributeurs de WLED.

Le moteur est fourni compilé, dans `app/index.html`. Le code des effets est celui de WLED 16.1.0, lié ci-dessus ; la petite enveloppe C++ qui a servi à le compiler n'est pas encore dans ce dépôt.

Projet indépendant, sans lien officiel avec WLED ni Home Assistant.
