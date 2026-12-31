# Portfolio d'Enzo Cerejo · enzocerejo.fr

Ce dépôt contient le site **[enzocerejo.fr](https://enzocerejo.fr)** : le portfolio d'Enzo (BTS CIEL en alternance, réseaux et cybersécurité) et la documentation de son projet de bot Discord **Cyberbot**.

## Par où commencer ?

| Je veux… | J'ouvre… |
|---|---|
| Changer un texte du site ou du CV | [`outils/contenu.py`](outils/contenu.py), ou demander à Claude |
| Trouver une image, la police ou le style du site | [`assets/`](assets/README.md) |
| Lire la documentation du projet Cyberbot (FR et EN) | [`cyberbot/`](cyberbot/README.md) |
| Télécharger le CV | [`CV_Enzo_Cerejo.pdf`](CV_Enzo_Cerejo.pdf) |
| Comprendre comment tout le projet est relié (carte) | [`graphify-out/`](graphify-out/README.md) |
| Savoir quelles consignes suit Claude | [`CLAUDE.md`](CLAUDE.md) |

## Comprendre le projet en 5 minutes

**Ce que fait le projet.** C'est un site web « statique » : des fichiers posés tels quels sur Internet, sans serveur ni base de données. GitHub Pages (l'hébergement gratuit de GitHub) publie automatiquement le contenu de la branche `main` à l'adresse enzocerejo.fr.

**La carte des dossiers**

| Dossier ou fichier | À quoi il sert, en langage courant |
|---|---|
| `index.html`, `projets/`, `parcours/`, `mentions-legales/` | Les pages en français. Fabriquées par `outils/`, à ne pas modifier à la main. |
| `en/` | Les mêmes pages en anglais. |
| `llms.txt` | Le profil complet en texte simple, pour les assistants IA. |
| `outils/` | Le contenu du site et le script qui fabrique les pages et le CV. Non publié sur le site. |
| `assets/` | Les images, la police, le style et le script du site, rangés par thème. |
| `cyberbot/` | La documentation du projet Cyberbot, en ligne sur enzocerejo.fr/cyberbot/. |
| `CV_Enzo_Cerejo.pdf` | Le CV téléchargeable. Il reste à la racine pour que son lien public ne change pas. |
| `graphify-out/` | La carte du projet (graphe de connaissances), pour s'y retrouver. Non publiée sur le site. |
| `CNAME` | Le nom de domaine (enzocerejo.fr). GitHub l'exige à la racine. |
| `robots.txt`, `sitemap.xml` | Consignes et plan du site pour Google. Ils doivent être à la racine. |
| `_config.yml` | Réglage de GitHub Pages : la liste des fichiers à ne pas publier. |

**Le trajet d'une visite**

```mermaid
flowchart LR
  A[Visiteur tape enzocerejo.fr] --> B[DNS OVH]
  B --> C[GitHub Pages]
  C --> D[Pages françaises et anglaises]
  D --> E[assets/ : images et style]
  D --> F[cyberbot/ : documentation]
  D --> G[CV_Enzo_Cerejo.pdf]
```

Le nom de domaine (acheté chez OVH) renvoie vers GitHub Pages. GitHub envoie la page, puis le navigateur charge les images de `assets/` quand la page en a besoin.

**Voir le site sur son ordinateur**

1. Sur la page du dépôt, clique sur le bouton vert **Code**, puis **Download ZIP**.
2. Décompresse le fichier ZIP.
3. Double-clique sur `index.html` : la page d'accueil s'ouvre dans ton navigateur. Pour les autres pages, ouvre le fichier `index.html` de leur dossier.

**Mettre une modification en ligne** : toute modification fusionnée dans la branche `main` est publiée automatiquement en une à deux minutes.

## Pourquoi c'est rangé comme ça

- **Les adresses publiques ne bougent pas.** Sur un site, l'emplacement d'un fichier devient son adresse web. `index.html`, `cyberbot/` et le CV restent donc à leur place pour ne casser aucun lien déjà partagé.
- **Les fichiers exigés par les outils restent à la racine** : `CNAME`, `llms.txt`, `robots.txt`, `sitemap.xml`, `_config.yml`.
- **Chaque image est rangée avec le contenu qui l'utilise** : les images de la page d'accueil dans `assets/`, celles de la doc Cyberbot dans `cyberbot/images/`.

## Pourquoi un script fabrique les pages

Le même fait (une date, un diplôme, un projet) apparaît sur la page française, la page anglaise, le CV, `llms.txt` et dans les données lues par les moteurs. Il est écrit une seule fois dans `outils/contenu.py`, et le script le recopie partout : `python3 outils/generer.py`, puis `node outils/imprimer.js`.

## Pourquoi l'accueil est court

L'accueil montre d'abord ce que les recruteurs et les écoles regardent en premier : ce que je recherche, puis « L'essentiel » (projet, diplômes, technique, savoir-être), puis l'expérience, puis les projets. L'ordre vient d'une recherche du 31/12/2026 (étude Apec sur l'alternance, critères Parcoursup, France Travail, référentiel du BTS CIEL). Tout le détail est dans `parcours/` et `projets/`. Avant d'ajouter un texte à l'accueil, vérifier qu'il ne va pas plutôt dans ces pages.

## Les animations de l'accueil

Le portrait est fait de milliers de points dessinés par `assets/scripts/scene.js`, sans bibliothèque extérieure. En descendant dans la page, les points changent de forme : une forme par projet, choisie dans `VITRINES` (`outils/contenu.py`), et un ordinateur pour l'expérience. Elles sont dessinées dans `scene.js`. Un nouveau projet mis en avant a besoin de sa forme dans les deux fichiers. Un bouton met tout en pause, et la page reste complète sans animation : c'est ce texte que lisent les IA.

## Règles pour la suite

- Un nouveau fichier va dans le dossier qui correspond à son utilité, jamais à la racine.
- Les noms de fichiers sont en minuscules, sans accents ni espaces, et disent ce qu'ils contiennent (`certificat-packet-tracer.jpg`).
- Jamais d'adresse e-mail ni de secret dans le dépôt.

## Petit glossaire

- **GitHub Pages** : service de GitHub qui publie un dépôt comme site web.
- **Site statique** : site fait de fichiers fixes, sans programme qui tourne côté serveur.
- **DNS** : l'annuaire d'Internet, qui relie un nom (enzocerejo.fr) à un serveur.
- **Jekyll** : l'outil que GitHub Pages utilise pour construire le site ; réglé par `_config.yml`.
- **Graphify** : outil qui dessine la carte des liens entre les fichiers du projet.
