# Ravensmoor : document de reprise

À coller au début d'une nouvelle conversation avec Claude, avec cette consigne :
« Reprends le projet Ravensmoor à partir de ce document. Le dépôt GitHub est xav-xavpro/ravensmoor. »

## Le projet
- **Le jeu** : « Meurtre au domaine de Ravensmoor » (en anglais : « Murder at Ravensmoor Estate »), un jeu d'objets cachés et d'enquête, en français et en anglais, sur mobile en format vertical 9:16.
- **Le contenu** : 14 lieux et 270 objets. Les images des lieux sont faites dans Canva (816 × 1456).
- **Une seule app pour toute la série** : Ravensmoor est l'enquête n° 1.
- **Modèle économique** : les 3 premiers lieux sont gratuits, puis l'enquête complète coûte 3,99 € en achat intégré. Prévoir une promo de lancement à 2,99 €.
- **Noms validés** :
  - sur les stores : « Ravensmoor : Enquête » (FR) et « Ravensmoor Mystery » (EN) ;
  - sur l'écran d'accueil du téléphone : « Ravensmoor ».

## Le code (dépôt GitHub xav-xavpro/ravensmoor, branche main)
- **Racine du dépôt : le jeu web**, publié sur https://xav-xavpro.github.io/ravensmoor/
  - `index.html` : tout le jeu (écrans, zoom, étoiles, paywall de test, animation de victoire, classement) ;
  - `texts.js` : les textes FR/EN (interface, intro, indices, dialogues, épilogue, noms des objets) ;
  - `objects.js` : les zones cliquables, en coordonnées Canva ;
  - `patches.js` : les zones à effacer quand un objet est trouvé ;
  - `assets/` : `rooms/`, `chars/`, `music/` (m1 à m6), `patches/` (270 images WEBP qui effacent les objets) et `thumbs/` (270 vignettes des objets, détourées depuis les PNG Canva).
- **`app/`** : le squelette de l'app Expo, créé le 29/11/2026.
  - Expo SDK 58, avec react-native-webview, expo-iap, expo-file-system et expo-asset déjà installés.
  - Identifiant iOS et Android : `fr.xavpro.ravensmoor`. Locales fr/en.
  - Le jeu n'est **pas encore intégré**.
- **`tools/`** : les scripts de fabrication (vignettes, correspondance avec les éléments Canva, patches) et les PNG d'origine des objets (`src_canva/`).
- **Le classement en ligne** : Supabase, projet uxnczqgbxnarjhlqrxuu, table `scores` et fonctions `submit_score` et `get_leaderboard`. Il ne fonctionne que sur github.io, pas dans l'artifact Claude.

## Les comptes
- **Apple Developer**, compte individuel au nom de Xavier Tardy :
  - contrat des apps payantes signé ;
  - compte bancaire, formulaire fiscal W-8BEN et contacts renseignés (actifs sous 24 à 48 h) ;
  - clé API App Store Connect créée : Key ID BB4XS9W4U2, rôle Admin, fichier .p8 conservé par Xavier.
- **Expo** : compte xav-xav (équipe « xav-xav's team »). La clé .p8 est à déposer dans Android & iOS credentials, rubrique « App Store Connect API Keys ». **Ne jamais demander le fichier .p8 dans la conversation.**
- **Google Play** : compte pas encore créé. Il faudra un test fermé avec 12 testeurs pendant 14 jours avant de pouvoir publier.

## Prochaines étapes techniques (Claude)
1. Intégrer le jeu web dans l'app Expo (WebView, fichiers embarqués pour un fonctionnement sans connexion).
2. **Première version TestFlight sans achat**, avec tous les lieux débloqués, pour que les testeurs jouent l'enquête complète.
3. Icône et écran de démarrage, à partir de l'image du manoir.
4. Version suivante : le vrai achat intégré à 3,99 € (expo-iap) avec « Restaurer mes achats ». Xavier créera alors le produit dans App Store Connect.
5. Fiches des stores FR/EN, politique de confidentialité, captures d'écran.

## Démarches de Xavier (en parallèle)
1. Envoyer à Swen la demande d'accord pour l'activité annexe (articles 9 et 13 de son contrat).
2. Domiciliation sans engagement (Kandbaz avec le code KAND1EU, ou SeDomicilier).
3. Créer la micro-entreprise avec l'adresse de domiciliation.
4. Prendre un second numéro (Free 2 € en eSIM) et créer un e-mail dédié.
5. Déclarer le statut de commerçant (DSA) dans App Store Connect, avec la domiciliation, le second numéro et l'e-mail dédié. Ne pas modifier l'adresse de l'entité juridique.
6. S'inscrire au Small Business Program (commission de 15 %) dès que le contrat payant est actif.
7. Créer le compte Google Play et recruter 15 à 20 testeurs.
