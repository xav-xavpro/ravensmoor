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
  - `assets/` : `rooms/`, `chars/`, `music/` (m1 à m6), `patches/` (270 images WEBP qui effacent les objets), `thumbs/` (270 vignettes des objets, détourées depuis les PNG Canva) et `fonts/` (polices embarquées, plus de Google Fonts : le jeu marche hors ligne).
  - Si `window.RV_APP` existe (injecté par l'app), `RV_APP.allUnlocked` supprime le paywall et la musique passe par l'élément audio (pas de WebAudio sur des fichiers locaux).
- **`app/`** : l'app Expo (SDK 58), identifiant `fr.xavpro.ravensmoor`, locales fr/en.
  - **Le jeu est intégré** (29/11/2026) : `plugins/withWebGame.js` copie le jeu web de la racine dans l'app à chaque build (iOS : `web.bundle` dans les ressources ; Android : `assets/web`). `App.tsx` l'affiche en plein écran dans une WebView, hors ligne.
  - `ALL_UNLOCKED = true` dans `App.tsx` : version TestFlight sans achat, tous les lieux ouverts.
  - Icône (`assets/icon.png`) et écran de démarrage (`assets/splash.png`) faits à partir de `manoir.jpg`.
  - `eas.json` : profil `production` (numéro de build incrémenté par EAS).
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
1. ~~Intégrer le jeu web dans l'app Expo~~ : fait.
2. ~~Première version TestFlight sans achat~~ : build 1.0.0 (1) envoyé à App Store Connect le 30/11/2026. Projet EAS @xav-xav/ravensmoor (id fca8337b-65b1-4c28-8085-c08abcc77012), app App Store Connect 6840793067, clé API d'envoi gérée par Expo (78R78C23CL, rôle App Manager).
3. ~~Icône et écran de démarrage~~ : icône refaite le 02/12/2026 (portail + « RAVENSMOOR Mystery », script tools/make_icon.py ; icône adaptative Android séparée fond/titre).
4. Version suivante : le vrai achat intégré à 3,99 € (expo-iap) avec « Restaurer mes achats ». Xavier créera alors le produit dans App Store Connect.
5. ~~Fiches des stores FR/EN, politique de confidentialité, captures d'écran~~ : `privacy.html` (en ligne après fusion dans main), visuels dans `store/` (tools/make_store_frames.py), textes dans le doc Claude « Ravensmoor – Fiches des stores (FR/EN) ».
6. ~~Classement en pause~~ : le robot GitHub `.github/workflows/keepalive.yml` (gratuit) interroge le classement tous les 2 jours pour éviter la pause de l'offre gratuite Supabase, et garde une copie du classement 90 jours. Actif une fois la branche fusionnée dans main. S'il échoue, GitHub envoie un e-mail : relancer le projet sur supabase.com.

## Démarches de Xavier (en parallèle)
1. Envoyer à Swen la demande d'accord pour l'activité annexe (articles 9 et 13 de son contrat).
2. Domiciliation sans engagement (Kandbaz avec le code KAND1EU, ou SeDomicilier).
3. Créer la micro-entreprise avec l'adresse de domiciliation.
4. Prendre un second numéro (Free 2 € en eSIM) et créer un e-mail dédié.
5. Déclarer le statut de commerçant (DSA) dans App Store Connect, avec la domiciliation, le second numéro et l'e-mail dédié. Ne pas modifier l'adresse de l'entité juridique.
6. S'inscrire au Small Business Program (commission de 15 %) dès que le contrat payant est actif.
7. Créer le compte Google Play et recruter 15 à 20 testeurs.

## Lancer un build TestFlight (depuis le dossier `app/`)
Sur le PC Windows de Xavier (PowerShell, dossier Documents\ravensmoor\app), les commandes s'écrivent `npm.cmd` et `eas.cmd`.
```
npm install
npx eas-cli@latest login            # compte xav-xav
npx eas-cli@latest build -p ios --profile production --auto-submit
```
Pour que Claude puisse ensuite lancer les builds lui-même : relier le dépôt GitHub au projet sur expo.dev (Project settings > GitHub).

## Extension en cours (03/12/2026) : 30 lieux et intrigue plus complexe
- Retours des testeurs : enquête finie en 30 min, coupable deviné après 2-3 lieux.
- Proposition (à valider par Xavier) : doc Claude « Ravensmoor – Nouvelle enquête et 16 nouveaux lieux (proposition) » ; Harlow reste coupable mais n'est accusé qu'à partir du lieu 22 ; poison injecté à 20 h 45 à travers le bouchon (fausse heure du crime) ; fil de l'encre violette ; 24 indices sur 30 lieux.
- Objets des 16 nouveaux lieux (30 chacun, FR/EN) : `design/Ravensmoor_nouveaux_lieux_objets.xlsx` (coordonnées à remplir par Xavier), source `tools/new_places_objects.py`.
- Ensuite : prompts Midjourney (images 816 × 1456 avec profondeur), réécriture des textes FR/EN, carte du domaine à mettre à jour.

## 17/12 — Jeu à 30 lieux (nouvelle enquête intégrée)
- 16 nouveaux décors intégrés (assets/rooms, patches, thumbs, objects.js, patches.js) à partir des exports Canva finaux validés par Xavier (`tools/build_rooms.py`, lit design/canva_work/<id>_final.json + design/rooms_new/<id>_bg.png + les PNG exportés).
- Ids : salle, fumoir, boudoir, office, orangerie, ecuries, garage, pont, chapelle, glaciere, pavillon, domestiques, verger, labyrinthe, abbaye, pigeonnier.
- Nouvelle intrigue (doc « Dialogues de la nouvelle enquête », rev 17) en FR + EN : `tools/story.py`, injectée dans texts.js par `tools/splice.py`. Noms EN des objets ajoutés : `tools/extra_names.py`.
- 6 lieux sans indice (salle, ecuries, garage, domestiques, verger, pigeonnier) : écran « Lieu exploré », absents du carnet. 24 indices, 90 étoiles ; accusation possible quand les 30 lieux sont faits.
- 11 nouvelles épingles sur la carte (PINS dans index.html).
- Icône / splash inchangés : portail + « RAVENSMOOR Mystery » (tools/make_icon.py).

## État au 22/12/2026 (à lire en premier)
- **Jeu** : 30 lieux, 750 objets, nouvelle enquête FR/EN (doc Claude « Ravensmoor – Dialogues de la nouvelle enquête »), coupable Harlow. Branches `main` (lien public GitHub Pages) et `app-testflight` (appli) synchronisées.
- **Corrections faites (19-21/12)** : liste du manoir défilable ; zoom ×2 **temporaire** (revient à ×1 au relâché : bouton maintenu, pincement, molette) ; pincement qui suit les doigts, fiable dans les coins ; hall : « Une cape mouillée » + « Une trace de boue » (Canva DAHeNOMM9yc, positions dans design/hall_fix/hall_final.json) ; office sans « évier » ; vignettes des 16 nouveaux lieux refaites depuis les exports Canva ×3 (OneDrive …\Ravensmoor Estate\Nouvelles images fois 3) et détourées avec rembg (`tools/thumbs4.py`, modèle isnet-general-use).
- **Page de jeu privée Claude** : artifact « Ravensmoor – Jeu (30 lieux) » (slug 1ecf99c8-4d21-4921-85b9-9346cda71680), copie avec vignettes/patches embarqués en base64 (img0-7.js).
- **Classement** : Supabase uxnczqgbxnarjhlqrxuu ; mis en pause le 17/12 malgré les lectures → fonction `keepalive()` (table `heartbeat`) appelée **chaque jour** par .github/workflows/keepalive.yml (écriture + lecture).
- **Build iOS** (PowerShell) : `cd $HOME\Documents\ravensmoor\app` ; `git pull` ; `eas.cmd build -p ios --profile production --auto-submit` ; répondre **n** à « log in to your Apple account? » (bug de connexion Apple sous Windows ; identifiants déjà chez Expo). Si la fenêtre semble figée : Entrée. Le projet Expo n'est pas relié à GitHub (build impossible depuis Claude).
- **Canva** : les téléchargements export-download.canva.com sont bloqués côté Claude → Xavier télécharge les PNG lui-même dans le dossier OneDrive connecté.
- **Décisions** : Android/Google Play reporté (test fermé 12 testeurs × 14 jours jugé trop lourd) ; lancement App Store d'abord.
- **À décider avant l'App Store** : appli payante 3,99 € (aucun code) **ou** gratuite + achat intégré après 3 lieux (à développer) ; statut « commerçant » DSA = adresse publique → attendre la domiciliation Kandbaz ; contrat « Applications payantes » + banque + fiscalité dans App Store Connect ; refaire les captures (1320×2868) ; mettre à jour la fiche (30 lieux, 750 objets, 24 indices).
- **Points ouverts** : incohérence de date « lundi 14 » (bureau) vs « samedi 14 octobre » (intro) signalée à Xavier, non tranchée.

## 22/12 — Achat intégré branché + dates corrigées
- Achat intégré non consommable **`fr.xavpro.ravensmoor.full`** (expo-iap 6.7, App.tsx) : 3 lieux gratuits puis écran « Débloquer l'enquête – {prix du store} » / « Restaurer mes achats » / « Plus tard ». Le jeu poste `buy`/`restore` à l'appli ; l'appli répond via `window.RV_IAP` (unlocked, price, cancelled, error, notFound). Au lancement, l'appli revérifie les achats (getAvailablePurchases). Version web : bouton « Débloquer (test) » inchangé.
- À faire par Xavier dans App Store Connect : contrat « Applications payantes » + banque + fiscalité ; créer l'achat intégré (type « Non consommable », ID produit ci-dessus, prix 3,99 €, nom/description FR+EN, capture de l'écran d'achat) ; compte testeur Sandbox ; tester sur TestFlight ; soumettre l'achat intégré **avec** la version de l'appli.
- Dates : mort découverte le **dimanche** 14 octobre 1923 (vrai jour) ; rendez-vous avec Price le **lundi 15** ; journal du 11 : « Encore quatre jours » ; épilogue : « trente-six heures » ; objet du bureau renommé « Un billet de l'avocat ».
