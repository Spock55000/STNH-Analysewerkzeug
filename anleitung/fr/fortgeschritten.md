# A.R.G.U.S. pour utilisateurs avancés

Pour tous ceux qui cherchent eux-mêmes dans le mod Star Trek: New Horizons (STNH) et gèrent beaucoup de rapports. Il ne te faut rien d’autre que Stellaris, le mod et l’outil. Le téléchargement, le démarrage et le premier rapport sont décrits dans le [guide pour débutants](anfaenger.md). Tout ce qui concerne l’IA et les détails à consulter se trouve dans le [guide pour experts](experte.md).

Les dossiers, les réglages, les cas et le fichier de démarrage gardent leurs noms, même sous le nom A.R.G.U.S. L’outil ne modifie jamais le mod. Fork (un programme avec lequel on récupère la Bêta) et Steam ne remarquent donc rien. Principe : ce qui figure dans le rapport est soit testé en jeu, soit prouvé par les fichiers.

Écris directement en anglais, à ce niveau rien n’est traduit. Les textes du jeu entre « … » peuvent rester dans ta langue. Sont en gras ici les boutons, les espaces, les champs et les cases à cocher.

- [1. La fenêtre](#1-la-fenêtre)
- [2. Chasse aux bugs](#2-chasse-aux-bugs)
- [3. Rapport de bug](#3-rapport-de-bug)
- [4. Discord](#4-discord)
- [5. Erreurs du log](#5-erreurs-du-log)
- [6. Gérer les rapports](#6-gérer-les-rapports)
- [7. Retest et complément](#7-retest-et-complément)
- [8. Réponses des développeurs](#8-réponses-des-développeurs)
- [9. Suggestions](#9-suggestions)
- [10. Dépôt des rapports](#10-dépôt-des-rapports)
- [11. Versions du mod](#11-versions-du-mod)
- [12. Plan de test](#12-plan-de-test)
- [13. Après la partie](#13-après-la-partie)
- [14. Réglages](#14-réglages)
- [15. Tableaux et fenêtres](#15-tableaux-et-fenêtres)
- [16. Journal et problèmes avec l’outil](#16-journal-et-problèmes-avec-loutil)
- [17. Limites connues](#17-limites-connues)

## 1. La fenêtre

- En haut se trouve à gauche le mod (souris dessus : chemin complet), à droite la recherche, le bouton avec ton rôle et ton niveau, **❓ Guide** et **⚙ Réglages**. Le numéro de version est tout en bas à droite et dans la barre de titre. Un clic dessus affiche toutes les versions et leurs changements.
- La recherche trouve des endroits dans l’outil et tes cas. Tape un mot, même un ancien comme « Rapport de bug », et un clic t’y mène.
- Un bouton avec seulement un symbole ? Laisse la souris un instant dessus, et ce qu’il fait s’affiche.
- En dessous se trouvent les espaces : **🏠 Accueil**, **🐞 Cas**, **📋 Rapports** (vue d’ensemble de tous les cas), **🔬 Vérifier le mod** (à ce niveau : erreurs du log), **🧪 Tester** (plan de test et parties) et **🔄 Versions**. Ce que contient un espace est une ligne plus bas.
- Les espaces peuvent être réordonnés à la souris. S’il y a peu de place, les derniers ne montrent que leur symbole, le nom apparaît sous la souris.
- **🏠 Accueil** montre des cartes pour ce que tu fais souvent, en dessous à gauche les cas commencés et à droite ce qui t’attend : questions, rapports à retester, nouveautés du dépôt des rapports. **Adapter …** choisit les cartes.
- Tu connais encore les neuf onglets d’avant ? « Qu’est-ce qui est où maintenant ? », dans la recherche, montre où tout est passé.
- Tout en bas s’affiche ce que l’outil est en train de faire (barre d’état). **⏹ Annuler** apparaît en haut tant que tourne quelque chose qui peut être arrêté.
- Tu changes de rôle et de niveau à tout moment avec le bouton en haut à droite, le cas ouvert reste. Le rôle (joueur, testeur de la bêta, développeur) détermine les cartes sur « Accueil » et l’ordre des espaces. Si un bouton mène à quelque chose du niveau « Expert », l’outil propose de changer de niveau. Une analyse existante reste lisible à tous les niveaux.

### Bêta ou version publique

Dans **⚙ Réglages**, à **Version du mod**, tu choisis la Bêta ou la version publique du Steam Workshop. Au changement, l’outil relit tout. Le cas ouvert garde sa version du mod ; pour l’autre version, commence un nouveau cas. « Nouvelles seulement » est séparé pour chaque version. Un log compte pour la version qui était réglée au moment de sa création. Si le mod ne correspond pas à la version du jeu, une remarque s’affiche.

| Ce qui change avec la version publique | |
|---|---|
| Forum | `stnh_bugs_forum`, le bouton **↗ Forum** l’ouvre |
| Rapport | identique, avec la ligne « Mod Edition: Public (Steam Workshop) » |
| « À retester ? » | masqués, il n’y a pas d’historique des changements |
| « Partie commencée avec » | reste vide, à saisir à la main si tu le sais |

Partout où les guides disent « Bêta », c’est sinon la version choisie qui est visée.

**Mes versions du mod** sous **⚙ Réglages** → **Dossiers** accepte autant de copies du mod que tu veux, chacune avec son nom et ce qu’elle est. **＋ Dossier …** en ajoute une, **＋ Tout chercher dans un dossier …** les trouve toutes sous un dossier. Avec **✓ Créer les rapports à partir d’ici**, tu choisis d’où viennent les rapports. Un dossier sans indication compte comme non public. **Retirer de la liste** ne retire que l’entrée, jamais le dossier. Au premier démarrage, l’outil ne demande que si quelque chose n’est pas clair. Un état de développement ne devient jamais la bêta de lui-même. Si tu exclus celui qui est utilisé en ce moment, l’outil passe à l’autre.

## 2. Chasse aux bugs

Espace **🐞 Cas**. À gauche se trouvent les trois étapes **Décrire**, **Chercher** et **Rapport**, et en dessous ce qui est déjà là (✓) et ce qui manque. Un clic mène à l’endroit. Au-dessus s’affiche « Ensuite » avec le bouton adapté. Rien n’est verrouillé, tu peux aller à tout moment à n’importe quelle étape. Ce titre et le suivant portent encore les anciens noms : « Chasse aux bugs » désigne les deux premières étapes, « Rapport de bug » la troisième.

![Espace « Cas », étape 2 « Chercher » : à gauche les trois étapes avec des coches, au milieu les résultats, à droite les endroits avec le code](../en/bilder/fortgeschritten_1.png)

### Décrire

- **＋ Nouveau cas** : chaque bug a son propre cas, même s’il se trouve dans le même événement du jeu. Exemple : un nom manquant et des technologies manquantes dans STH_borg.1007 font deux cas et deux rapports.
- Décris le bug ou dicte-le avec Win + H. Cela ne marche peut-être pas dans tous les champs. Ce texte deviendra plus tard le « Problème » du rapport, il suffit de bien le décrire une fois.
- **Titre :** est facultatif et c’est le même que dans le rapport de bug. S’il est vide, on prend dans l’ordre : ta première ligne à toi, le titre de la capture d’écran, l’ID d’événement ou la clé, la date. Ce qui s’applique est écrit en gris dans le champ vide. Une clé est le nom interne sous lequel le mod range quelque chose, par exemple `tr_might_5`.
- Orthographe : les mots inconnus dans le titre, la description et le rapport de bug sont soulignés en rouge dès que tu fais une pause en tapant. Un clic droit propose des corrections et **Mémoriser le mot**. Rien n’est modifié automatiquement. Les clés, les ID d’événement, les chemins, les commandes de texte, le texte entre guillemets et tous les mots des textes du mod ne sont pas soulignés. L’allemand est vérifié par le dictionnaire de Windows, l’anglais aussi s’il est installé, sinon par le vocabulaire du jeu. Le tout sans Internet.
- « Déjà signalé ? » Après la recherche et au chargement, une remarque apparaît sous la liste des cas si un autre cas (même archivé) cite le même ID d’événement ou la même clé. Seuls tes propres cas sont vérifiés, pas le forum.

### Images et sauvegardes (facultatif)

- Dans le jeu, Win + Shift + S, puis **📋 Image du presse-papiers** ou **🖼 Fichier …**. Prends la bonne capture : celle qui montre le bug, par exemple l’infobulle (la petite fenêtre sous la souris) avec les technologies et non une vieille fenêtre d’événement. Active d’abord `debugtooltip` dans la console du jeu, on voit alors aussi l’ID d’événement et la clé interne. Recopie dans la description l’essentiel de l’image.
- Chaque nouvelle image s’ajoute. ◀ ▶ fait défiler, ✕ retire celle affichée.
- **💾 Évaluer des sauvegardes …** est fortement recommandé pour les bugs de mécanique de jeu.
  - Avec une sauvegarde, l’onglet **Sauvegardes** montre l’état de ton empire : origine, principes, stock et revenus par ressource, politiques, technologies.
  - Avec deux (Ctrl + clic, avant et après le bug, aussi proches que possible), il montre ce qui a changé dans ton empire : technologies, traditions, modificateurs, flags (marqueurs dans le script), variables, ressources, événements déclenchés et en attente, empires détruits. Si l’événement trouvé donne quelque chose, un constat certain dit si c’est bien arrivé. Les sauvegardes passent automatiquement dans le rapport de bug.
  - Planètes : si la description ou les termes de recherche contiennent un ID de l’infobulle de débogage (`[ID: #8258]`), l’outil montre la classe, le propriétaire, la station et les gisements de cette planète, définitions comprises. Il signale aussi si la station adaptée manque ou si la ressource est masquée pour ton empire (`visibility_prerequisite`).
  - Technologies : si le cas cite une technologie (une clé comme `tech_…` ou le nom du jeu entre guillemets), un constat certain dit si ton empire l’a recherchée. Une sauvegarde jointe au rapport de bug suffit ; s’il y en a plusieurs, c’est la dernière qui compte.

À collecter pendant la partie : une sauvegarde, une capture d’écran avec `debugtooltip`, une phrase de notes. Mets les logs de côté avant le prochain lancement du jeu, Stellaris les écrase. En multijoueur la console est désactivée, `debugtooltip` n’y fonctionne pas. Ce sont alors `error.log` et `game.log` qui comptent.

### Chercher dans le mod

**🔎 Chercher dans le mod** dure quelques secondes. L’outil tire les **Termes de recherche :** de la description, tu peux les modifier. Sous **Occurrences** apparaît ensuite ce qui a été trouvé :

- l’événement avec ses textes, son déclencheur, les technologies données avec leur `potential` (condition pour qu’elles existent) et les lignes du log ;
- « GESICHERTE BEFUNDE » (constats certains), par exemple « Platzhalter im Spiel leer » (variable de texte vide en jeu) ou « $clé$ n’existe pas » ;
- la « AUSLÖSEKETTE » (chaîne de déclenchement), si la description contient une clé interne (p. ex. `PLANET_KILLER_SUPER_BIO_INFEST_0`, majuscules ou minuscules, peu importe) : objet → On-Action (déclencheur dans le jeu) → événement → effets. Pour les bugs de mécanique, elle signale aussi des anomalies dans le script, p. ex. des branches vides dans `random_list`. Ce sont des indices sur l’endroit, tous ne sont pas des bugs ;
- la « VORPRÜFUNG » (pré-vérification) : à chaque recherche, l’outil vérifie lui-même tout ce qui peut l’être avec certitude. Le détail est dans la [partie à consulter pour experts](experte.md#la-pré-vérification-en-détail).

« Voulais-tu dire … ? » Si le cas contient une clé ou un ID d’événement qui n’existe ni dans le mod ni dans le jeu de base, jusqu’à trois noms proches apparaissent sous les termes de recherche. Un clic en reprend un dans la recherche et relance. La description ne change que si la case en dessous est cochée. **c’est correct** signifie : bien écrit, la clé manque vraiment.

L’onglet **Dépendances** à côté des occurrences montre qui déclenche l’événement, ce qu’il lui faut, ce qu’il définit et ce qu’il déclenche.

- Avec la petite flèche, déplie une ligne : les éléments liés apparaissent avec fichier et ligne. Un clic sur une ligne montre en dessous l’endroit dans le code.
- « ⚠ aucun endroit trouvé » est un indice, pas une preuve : certaines choses sont définies par le jeu lui-même.
- **inclure les détails mineurs** affiche les types d’empire, les effets et autres. En haut, on peut saisir n’importe quel ID d’événement.
- La liste complète se trouve, pour chaque cas, dans le dossier de débogage sous `abhaengigkeiten_<Event>.csv`.
- On lit le mod non modifié et le jeu de base (vanilla), pas ton mod de test.

Peu de place : sur les petits écrans, les textes d’aide puis l’aperçu de l’image se replient d’eux-mêmes, ensuite la colonne de gauche peut défiler. **ⓘ** et **▾ Aperçu** les affichent ou les masquent à la main. Les lignes entre la description et les résultats se déplacent à la souris, un double-clic dessus les remet en place.

Un clic sur un résultat ne montre que cet endroit. **← Toutes les occurrences** au-dessus (ou Échap) ramène au texte complet, là où tu lisais.

### Continuer vers le rapport

**Continuer vers le rapport** mène à la troisième étape. Quand le cas est signalé, **💬 Développeur …** figure en haut, et derrière, l’indication qu’un message attend ou que tu dois retester ([section 8](#8-réponses-des-développeurs)).

### Chercher des bugs similaires

**🔁 Chercher des bugs similaires** (au-dessus des résultats) cherche dans tout le mod d’autres bugs du même genre. Il n’y en a actuellement qu’un : des variables de texte dont la cible n’est jamais enregistrée, p. ex. `[ziel_x.GetName]` sans `save_event_target_as = ziel_x`.

- C’est un soupçon, pas une preuve. En gris : ce qui est probablement sans danger, ou ce qui a déjà un cas.
- Les trouvailles de même cause tiennent sur une ligne et deviennent un seul brouillon. En bas, on voit combien il y en aura. Aucun n’est créé pour ce qui est connu.
- **Remarque** indique ce que le script dit d’autre sur ce nom : seulement défini comme flag, enregistrement mis en commentaire, un nom proche (faute de frappe ?).
- Dans « Rapports », les brouillons portent la mention **trouvé automatiquement**. Rien n’est jamais signalé tout seul. Dans le menu du clic droit, on peut les supprimer tous ensemble, ceux déjà signalés restent.

## 3. Rapport de bug

Espace **🐞 Cas**, étape **Rapport**. Au milieu, les champs sont en quatre blocs : « Cas », « Où et quand », « Partie » et « PC ». Dans une fenêtre étroite, il y a moins de colonnes. À droite, tu vois ce qui manque encore et le post terminé.

1. **⇦ Reprendre du cas** reprend le titre, l’événement, le problème (ton texte), la sauvegarde et la capture d’écran. Les constats certains restent ici sous **Occurrences**, car ils sont en allemand.
2. Remplis les champs en anglais.
   - **Genre de bug** (facultatif) : texte, événement, plantage, équilibrage ou graphisme. Seuls les champs nécessaires s’affichent alors, **▸ Plus de champs** montre le reste. Ce qui est rempli reste visible.
   - **Empire** : après la première lettre viennent des propositions, d’abord de tes cas, puis de tes sauvegardes, puis les empires du mod. Tu peux aussi écrire librement.
   - S’y ajoutent l’année, la carte (1400+ Map, 1400+ Map with borders ou 3K Map), « Quoi / où », « Responsable », la dernière action et le dernier événement.
   - **Partie commencée avec** est la version du mod avec laquelle la campagne a commencé. Elle est lue dans le dossier .git de la Bêta (là se trouve l’historique du mod), les 6 dernières versions.
   - **Réglages de la partie** : l’outil les lit dans la sauvegarde : difficulté, agressivité de l’IA et tout ce qui sort de l’ordinaire, y compris les réglages du mod comme « Canon Mode ». **⚙ Tous …** montre le reste. Les noms sont en anglais comme dans le jeu.
   - **Mode de jeu** est sur solo ou multijoueur. L’outil le lit dans la sauvegarde, tu peux le changer.
   - **Système d’exploitation** est rempli par l’outil, p. ex. `Windows 11 25H2`, sous Linux avec aussi l’environnement de bureau et si Stellaris tourne directement ou via Proton. Tu as joué sur un autre PC ? Alors modifie le champ.
   - **Stellaris du** indique la boutique : Steam, GOG, Microsoft Store / Game Pass ou other. Si l’outil n’est pas sûr, le champ reste vide. Seul le nom de la boutique va dans le rapport, jamais le dossier.
   - **Carte graphique** et **RAM** vont d’eux-mêmes dans le rapport pour les plantages et les bugs graphiques, sinon avec la case **Dans le rapport**. S’il y a plusieurs cartes, choisis celle sur laquelle tourne Stellaris, l’outil la retient. Sous Linux, tu saisis la carte toi-même. L’outil ne lit ni numéros de série ni noms d’ordinateur.
   - « PC » peut être replié, un bref résumé s’affiche alors à côté. Tout part quand même. S’il y manque le système d’exploitation, le mode de jeu ou une carte graphique voulue, le bloc se déplie de lui-même.
   - **Nécessite une nouvelle partie** : à cocher si une correction n’agit pas dans une partie en cours, voir la [section 11](#11-versions-du-mod).
3. Écris les textes.
   - Le résumé ou la question aux développeurs tient en une à trois phrases : le résultat et ce que tu veux savoir. Il figure toujours en entier en haut du post.
   - **Cause possible** seulement si tu peux la prouver. Si aucune correction n’est testée, écris une courte question au développeur et décoche **Correction testée dans le mod de test**.
   - Le problème et la cause apparaissent sur le forum dans un encadré (case **Problème et cause dans un encadré**).
4. Les **Tags** sont les mots-clés du forum. L’outil en propose d’après le genre de bug, l’événement, « Quoi / où », la cause et les fichiers trouvés. S’il ne reconnaît aucun sujet, il n’y a que « Bug ». Avec **🏷 Modifier …**, tu choisis toi-même, ton choix reste. **Terminé** applique ce qui est coché, même la proposition inchangée. Échap ferme seulement. Discord en autorise cinq par post, « Open » compte.
5. Joins ce qui aide : des sauvegardes, des captures d’écran, `error.log` et l’**Extrait de game.log** (les lignes avec l’ID d’événement, automatiquement). Les images de la chasse aux bugs s’ajoutent d’elles-mêmes à l’ouverture de l’onglet, même celles jointes plus tard. Si tu modifies la liste ici toi-même, elle reste telle quelle, et tu en ajoutes d’autres avec **Du cas**. ✕ retire une image du rapport seulement, elle reste dans la chasse aux bugs.
6. Regarde le feu tricolore à droite au-dessus du post. Il ne bloque rien.
   - Orange : il manque quelque chose d’indispensable (titre, problème, version du mod, pour « Crash » le rapport de plantage), ou il reste du texte en allemand.
   - Gris : il manque la sauvegarde, la capture d’écran, les étapes pour reproduire ou le résumé, ou il existe déjà un cas à ce sujet.
   - Vert : terminé.

### Plantage

**💥 Joindre le plantage de Stellaris …** apparaît pour les plantages et les bugs graphiques. Lors d’un plantage, Stellaris crée un dossier dans `crashes`, à côté du dossier `logs`. Dans la fenêtre, le plus récent est présélectionné, les plus anciens sont en dessous. Rien n’est joint avant ton clic. Si le plantage est plus ancien que ta sauvegarde ou date de plus d’un jour, une remarque s’affiche.

Le dossier arrive dans le rapport sous forme d’un `.zip`, sans nom d’utilisateur, nom de joueur ni périphériques audio. Ton original reste tel quel. `minidump.dmp` manque toujours : il contient la mémoire vive, noms compris. Si quelque chose est trop gros pour Discord, il est laissé de côté, et la barre d’état en bas dit quoi. Avec le tag « Crash », le rapport de plantage est obligatoire. Si Stellaris n’en a pas créé, coche la case **Il n’y a pas de rapport de plantage**.

### Bug, suggestion ou question ?

Si ton texte donne l’impression que quelque chose n’est simplement pas implémenté (« fehlt noch » (manque encore), « zu wenig » (trop peu), « not implemented »), une remarque avec trois boutons apparaît au-dessus du post : **C’est un bug, le signaler**, **💡 En suggestion** (ouvre l’aperçu d’une suggestion) et **En question** (place « Question: » devant le titre anglais). Elle ne bloque rien, et après ton choix elle ne revient plus pour ce cas. Elle figure aussi dans l’aperçu pour le dépôt des rapports.

### Données privées

- Si des textes, des logs ou des fichiers CSV contiennent un chemin comme `C:\Users\Name\…`, il arrive dans le paquet sous la forme `C:\Users\<user>\…`. Cela vaut aussi pour `/home/Name/…` sous Linux et pour les dossiers portant ton nom d’utilisateur ailleurs, p. ex. `D:\Eigene\Name\…`. Le nom de l’ordinateur devient `<pc>`. Les originaux restent tels quels.
- À la fin, l’outil vérifie si ton nom d’utilisateur figure encore quelque part dans le paquet, y compris dans les `.zip` et les sauvegardes, et te cite le fichier. C’est à toi de le modifier.
- Dans le paquet, dans les compléments et dans le dépôt des rapports, les images s’appellent `picture_1.png`, `picture_2.png` et ainsi de suite. Si tu en cites une par son nom dans le rapport, le nouveau nom y apparaît. Tes originaux gardent leur nom. L’outil ne vérifie pas ce que montrent les captures.
- Dans le paquet, les sauvegardes sont des copies sans noms de joueurs, ton original reste tel quel. Si une sauvegarde a une structure inhabituelle, elle n’entre pas dans le paquet. L’outil le dit et propose la page qui essaie dans le navigateur. Dans une sauvegarde que tu te contentes de lier, les noms sont toujours là.
- Si la sauvegarde est déjà jointe à un cas signalé avec un lien, « Ne pas téléverser, seulement lier » apparaît sous les sauvegardes. Si tu coches, le post contient le lien et le fichier n’entre pas dans le paquet. On compare le contenu, pas le nom.

## 4. Discord

Tu rejoins le serveur Discord du mod avec l’invitation [discord.gg/pdg](https://discord.gg/pdg). **↗ Forum** au-dessus de l’aperçu ouvre le forum des bugs correspondant à la version du cas : « stnh-beta-forum » ou « stnh_bugs_forum ».

1. Appuie successivement sur le bouton **▶ Schritt** et colle à chaque fois dans Discord (Ctrl + V) : mots de recherche (vérifier les doublons) → titre → message 1 → pièces jointes → autres messages en réponse. Les pièces jointes entrent aussi avec Ctrl + V, toutes d’un coup (Discord accepte 10 fichiers par message). L’étape crée elle-même le dossier du paquet. Le bouton attend le délai de 5 secondes du forum.
2. Clique sur les tags que la dernière étape indique, par exemple « Open », « Bug », « Event ».
3. Saisis le **Lien vers le post :** (dans Discord : clic droit sur le post → Copier le lien). Le cas passe alors à « signalé ». Plus tard, tu le mets sur confirmé, corrigé ou rejeté. **↗** ouvre le post dans l’application Discord, ou dans le navigateur sans application. Avec Entrée dans le champ, l’aperçu pour le [dépôt des rapports](#10-dépôt-des-rapports) s’ouvre aussitôt si **Aussi au dépôt des rapports** est coché.
4. Signale les cas liés ayant la même cause (p. ex. le même schéma dans d’autres événements) en réponse dans le post existant, pas comme un nouveau rapport.

**⌨ Avec la touche F8** : coche la case, puis reste dans Discord : F8 → Ctrl + V → F8 → Ctrl + V … Une petite fenêtre en haut à droite montre ce qui vient d’être copié, et aussi des remarques, p. ex. au-delà de 10 fichiers. Après la dernière étape, F8 libère la touche. Tant que la case est cochée, F8 ne réagit dans aucun autre programme, pas même dans Stellaris. Autre touche : dans le fichier `einstellungen.json`, à `discord_hotkey`, p. ex. `Strg+Alt+N`.

**Rapport long : post court, le reste en fichier** : si le rapport ne tient pas dans un message, une version raccourcie va dans le post et le texte complet en pièce jointe sous `report_details.md`. Le résumé reste toujours entier, seuls le problème et la cause sont raccourcis. Une longue correction figure dans la pièce jointe, le post y renvoie. Sans la case, le texte est découpé en plusieurs messages.

**Utiliser Discord** sous **⚙ Réglages** → **Messages** désactive tout cela. On ne signale alors plus que dans le [dépôt des rapports](#10-dépôt-des-rapports), y compris les ajouts et les nouveaux tests. Les liens déjà dans tes cas restent. Les développeurs peuvent aussi désactiver Discord pour tout le monde, c’est alors indiqué une fois en haut de la fenêtre. Si tu as réglé la case toi-même, ton choix compte.

Si l’application Discord ne fait rien à l’ouverture d’un message, fais un clic droit sur le bouton et choisis **↗ Ouvrir dans le navigateur**. Pour le changer durablement, utilise **Ouvrir les messages dans** dans les réglages.

## 5. Erreurs du log

Espace **🔬 Vérifier le mod**, **📄 Erreurs du log**. **▶ Évaluer** lit les erreurs que Stellaris écrit lui-même dans `error.log`. La liste contient aussi les sauvegardes de `logs\backup`.

- Les messages du même genre tiennent sur une ligne avec leur nombre, le fichier et la ligne. En dépliant, on voit chacun.
- **Nouvelles seulement** (rouge) : n’existaient pas encore avec la version précédente du mod. La comparaison n’est possible que lorsque l’outil connaît des logs de deux versions du mod. Les numéros de ligne, les nombres et les noms d’empires et de flottes ne comptent pas. Si la liste est vide seulement à cause de cette case, c’est indiqué, avec le bouton **Tout afficher**.
- **Seulement avec emplacement de script** masque les messages sans fichier.
- « Plus observés » ne veut pas dire corrigés à coup sûr : certaines erreurs n’apparaissent que dans certaines parties.
- **→ Créer un cas** fait de la ligne choisie un cas, avec le message, l’endroit dans le code et le log en pièce jointe. L’outil ne crée aucun cas de lui-même. S’il en existe déjà un, son statut est dans la colonne **Cas**.
- Avec un mod de test dans le playset (la liste des mods du lanceur), ses erreurs apparaissent aussi dans le log.

## 6. Gérer les rapports

L’enregistrement est automatique : peu après la saisie, après la recherche, à la création du paquet, au chargement d’un autre cas et à la fermeture. La liste des cas, en haut de l’espace « Cas », montre « dernier » et « créé », le cas chargé est marqué « ◀ actuelle ». Tu peux changer de cas pendant que la recherche tourne : le résultat va dans le cas pour lequel elle a été lancée.

### La vue d’ensemble

L’espace **📋 Rapports** montre tous les cas dans un tableau. Avec le rôle « Développeur », il s’appelle **✅ Tâches**, voir [Tâches pour les développeurs](#tâches-pour-les-développeurs).

- En haut, filtre par statut ou tag, ou cherche ; sur chaque en-tête adapté, avec **▾**, aussi selon plusieurs valeurs à la fois. Les listes déroulantes du haut montrent la même chose ; si cela ne tient pas, « plusieurs » s’affiche. Les questions ouvertes se filtrent aussi sur « Titre ». Un clic sur un en-tête trie.
- Un double-clic ouvre le cas. Un cas archivé revient alors dans la liste.
- Les cas archivés sont masqués. Le bouton à droite au-dessus du tableau indique leur nombre et les affiche jusqu’au prochain démarrage, y compris les résultats de la recherche. Dans **⚙ Réglages**, on peut les afficher avec **toujours afficher**.
- Quand des cas sont sélectionnés (plusieurs avec Ctrl ou Shift + clic), une barre apparaît au-dessus avec tout ce qui est possible pour eux : **Définir le statut:**, **🏷 Tags …** et **⧉ Fusionner …**. Plus rapide : clic droit → **🏷 Changer le statut**. Un clic change le cas. S’il est dans le dépôt des rapports et que tu y as des droits, le statut y est publié aussitôt, la dernière ligne du menu le dit avant. **↩ Annuler l’action** reste ensuite un moment en haut de la fenêtre.

### Statut

Entre parenthèses, le nom sur le forum, qui apparaît aussi au survol :

- brouillon, prêt, signalé (Open), confirmé, accepté (To be Fixed)
- corrigé en développement (Fixed in Dev), à retester (Pending Beta Testing)
- corrigé en partie (violet, n’existe pas sur le forum), testeur : corrigé (vert clair, aussi Pending Beta Testing sur le forum)
- comportement voulu (Working as Intended), erreur d’utilisation (User Error), corrigé et rejeté (Closed)

« prêt » veut dire : le rapport est terminé et il ne reste qu’à le coller. La fusion ne change pas cela ; avec le lien, il devient « signalé ». « corrigé » sert à la clôture par l’équipe et peut toujours être choisi à la main. Les anciens cas n’ont pas de statut tant que tu n’en choisis pas un à l’étape « Rapport ».

### Tâches pour les développeurs

Tu travailles sur le mod ? Choisis en haut à droite le rôle « Développeur » : **✅ Tâches** montre alors, l’un après l’autre, les rapports ouverts du dépôt des rapports : le pire en haut, puis les plantages. En haut, tu filtres par domaine et selon la personne qui y travaille.

![« Tâches » avec le rôle de développeur : à gauche les rapports ouverts avec statut et gravité, à droite celui choisi avec l’endroit dans le code et les boutons](../en/bilder/fortgeschritten_2.png)

- À droite se trouve le rapport choisi : endroit dans le code, comment reproduire, sauvegarde et problème. **Suivant ▶** passe au suivant.
- **🙋 Je m’en charge** dit à tout le monde que tu y travailles. Si quelqu’un a été plus rapide, rien n’est envoyé, et son nom s’affiche. **↩ Libérer** annule la prise en charge.
- **❓ Question …**, **✔ Corrigé en développement** et **Voulu** mettent le statut correspondant. La liste **Gravité** dit à quel point le bug est grave. **↩ Annuler l’action** s’affiche ensuite un court instant en haut de la fenêtre.
- Tout cela est un commentaire public sous ton nom GitHub. Pour cela, tu dois être connecté et avoir des droits sur le dépôt des rapports. Consulter est possible sans.
- **🌐 Récupérer comme cas …** en fait un cas à toi, **↔ Comparer l’endroit** montre l’endroit dans deux éditions du mod.

### Tags pour plusieurs cas

**🏷 Tags …** modifie tous les cas sélectionnés d’un coup. **Utiliser la suggestion** donne à chaque cas sans tags sa propre proposition, les tags existants restent. Dans le tableau, il y a une colonne et un filtre pour cela. La liste des tags se trouve dans **⚙ Réglages**.

### Fusionner

Si plusieurs brouillons ont la même cause, sélectionne-les et clique sur **⧉ Fusionner …** (aussi par clic droit). L’aperçu montre le résultat, un + précède les nouvelles pièces jointes. En haut, tu choisis le **Cas principal**, il garde le titre et le rapport. Les descriptions, tâches, images, sauvegardes et fichiers des autres s’ajoutent, ce qui est identique une seule fois. Les autres restent ensuite inchangés dans les archives, et « Emplacement » indique dans quel cas ils ont été intégrés. Un clic sur « Ouvrir le cas » les ramène. Les points du plan de test pointent ensuite vers le cas principal. Une ancienne analyse reste lisible. **⚙ Comparer les réglages …**, au clic droit sur plusieurs cas marqués, montre s’ils ont été joués avec les mêmes réglages. C’est une indication, pas une cause.

### Archives et suppression

- Clic droit dans « Rapports » : déplacer des cas vers les archives ou les supprimer, aussi plusieurs à la fois. Les cas supprimés vont avec leur dossier dans la corbeille de Windows. Une confirmation avec tous les titres précède, avec un avertissement pour les cas signalés. Le journal de débogage et le dossier du rapport de bug restent.
- **Plus**, **🗄 Déplacer vers les archives …** dans la chasse aux bugs déplace des cas vers les archives (`faelle\_archiv`) : Oui = le cas choisi, Non = tous sauf l’actuel.
- **🗑** dans la chasse aux bugs abandonne le cas ouvert : après confirmation, à la corbeille, avec un avertissement pour les cas signalés. S’il n’a jamais été enregistré, seuls les champs sont vidés.

### Où sont les cas

Chaque cas a un fichier `faelle\<Anlagezeit>.json` et un dossier `fallordner\<Fall-ID>`. Les images et les sauvegardes y sont copiées dès que tu les joins. L’état est ainsi conservé, même si le jeu écrase une sauvegarde automatique. Si tu retires une pièce jointe, la copie disparaît aussi. La même sauvegarde dans de nombreux cas ne prend de la place qu’une fois, les dossiers des cas se partagent le fichier. Il ne disparaît qu’avec le dernier cas qui en a besoin. **💾 Fusionner les sauvegardes identiques** (dans **⚙ Réglages**) fusionne, après confirmation, les copies des anciennes versions.

## 7. Retest et complément

### Que dois-je retester ?

**🔁 À retester ?** (espace Rapports, Bêta seulement, après chaque nouvelle version) montre les cas signalés et confirmés dont les fichiers ont changé depuis le signalement. « modifié lui-même » veut dire : précisément cet événement, cet objet ou ce texte. « seulement le fichier modifié » veut dire : autre chose dans le même fichier. Les cas au statut « à retester » y figurent d’office : si le bug a disparu, « Retesté » les met sur « testeur : corrigé », sinon de nouveau sur « confirmé ». Un cas ne réapparaît que si quelque chose change encore après le retest.

### Noter le résultat

**🔁 Retesté …** existe pour les cas signalés dans le rapport de bug et dans « Rapports », là aussi par clic droit.

- Vérifie la version du mod, choisis la carte (vide si elle n’a pas d’importance), coche au besoin **dans une nouvelle partie** et choisis **✓ Corrigé** ou **✗ Le problème persiste**. **＋ Autre carte** ajoute une deuxième ligne avec son propre résultat.
- En dessous, ce qui est nouveau ou différent, avec une image ou une sauvegarde si tu veux. Le complément en anglais se compose tout seul.
- **✓ Enregistrer**, **📋 Copier** et **🌐 Vers le dépôt des rapports** consignent le résultat sur le cas. À côté de « ✓ Enregistrer », le statut qui en résultera est indiqué d’avance : si tout est corrigé, « testeur : corrigé ». Si cela marche sur une carte et pas sur une autre, « corrigé en partie », suivi de « 2 sur 3 corrigés ». Si le cas était déjà plus avancé et que le problème est toujours là partout, de nouveau « confirmé ».
- Pour chaque carte, c’est le dernier retest avec la même version du mod qui compte, même sur plusieurs jours. Quand la dernière carte manquante s’ajoute, le cas devient vert clair. Dans « Rapports », tu vois les cartes en mettant la souris sur le statut.
- En haut figurent tous les retests et la carte qui manque encore avec cette Bêta.

### Complément

**➕ Complément …** (aux mêmes endroits, seulement pour les cas signalés) : tu as remarqué autre chose plus tard ? Écris-le sous **Quoi de neuf ?**, avec l’endroit, une image ou une sauvegarde si tu veux. Le rapport et le statut restent tels quels.

- En dessous se trouve le texte anglais, tu peux le modifier. À ce niveau, ton texte y figure sans traduction.
- **📋 Copier** sert pour le forum. Copié ne veut pas encore dire envoyé : coche ensuite **est sur le forum**. **🌐 Vers le dépôt des rapports** est disponible si le cas y a un rapport. Après confirmation, le texte y figure en commentaire, et l’outil coche lui-même la case. Ce qui est sur le forum depuis longtemps, tu peux le saisir ici et cocher tout de suite.
- Les sauvegardes ne sortent alors que sous forme de copie sans noms de joueurs, que tu les copies pour Discord ou que tu les donnes au dépôt. Si les noms ne peuvent pas être retirés de manière sûre, la sauvegarde ne part pas, et la fenêtre la cite.
- Dans « Rapports », la colonne **Ajouts** montre ce qui s’est ajouté : « ➕ 1 » est un complément, « 🔁 1 » un retest. Ce qui n’a pas encore été transmis est marqué « ouvert ». On peut filtrer là-dessus, aussi en haut sous « Statut ». Dans la fenêtre, la même chose est dans la colonne **Type**.

## 8. Réponses des développeurs

Quand un développeur écrit sous ton post sur le forum, colle son texte sous **💬 Développeur …**. Le bouton se trouve en haut de l’espace « Cas » dès que le cas est signalé, à l’étape « Rapport » à côté de « Statut du cas » et dans « Rapports » pour le cas sélectionné, là aussi par clic droit. Si l’équipe pose une question dans le dépôt des rapports, « 1 question » s’affiche sur « Accueil » : un clic fait entrer la question dans les échanges. Le nombre de messages est entre parenthèses. Le cas a ainsi des échanges : à gauche tous les messages, à droite celui choisi.

- **C’est :** Choisis de quel genre de message il s’agit : question, bug confirmé, correction confirmée, est intégré, retiré, à tester, voulu, pas un bug, une suggestion, ou juste pour information. En dessous, on voit la suite. Si le message ne cite qu’une partie des clés du cas, c’est indiqué aussi avant que tu changes le statut.
- Si un autre statut convient, il est affiché en dessous, et **Utiliser ce statut** le change. Il ne change jamais tout seul. En haut de la fenêtre, tu le vois et le modifies aussi, c’est le même que dans le rapport de bug. Derrière figure son nom sur le forum, par exemple « à retester · Pending Beta Testing ».
- Écris ta réponse toi-même. **📋 Copier la réponse** la place dans le presse-papiers, le message compte ensuite comme répondu. Rien n’est envoyé automatiquement.
- « Pas un bug, une suggestion » : deux boutons apparaissent alors. **💡 Continuer comme suggestion** met le cas sur « comportement voulu » et ouvre l’aperçu de la suggestion, ou la suggestion qui existe déjà. **Créer seulement la suggestion** laisse le statut, si seule une partie est visée. Le cas est conservé avec le lien et les échanges. Dans « Rapports », le statut affiche « → Suggestion », et dans la suggestion **↗ Son cas** ramène au cas. Rien n’est envoyé. Si le cas est dans le dépôt des rapports et que tu y as des droits, apparaît aussi **🌐 Aussi le marquer comme suggestion dans le dépôt …** : après un aperçu, le commentaire « Kind: Suggestion » y arrive, et le rapport devient une suggestion.
- **🗑 Supprimer** au-dessus du message (ou Suppr sur sa carte) retire exactement ce message, après confirmation. **↶ Annuler** le ramène tant que la fenêtre est ouverte.
- Dans « Rapports », 💬 précède chaque cas avec des messages, un clic dessus ouvre les échanges. 💬❓ veut dire : une question attend une réponse. Le filtre **question ouverte** ne montre que ceux-là. Les autres messages n’attendent aucune réponse.
- Le nom du développeur reste sur ton PC, il n’entre dans aucun paquet ni dans aucune requête.

## 9. Suggestions

**💡 Nouvelle suggestion** (dans « Rapports », en mode débutant et dans la chasse aux bugs sous la forme **💡 Pas un bug ? Nouvelle suggestion**) est là quand quelque chose n’est pas un bug, p. ex. un entretien trop élevé.

- Trois champs par point : comment est-ce maintenant ? Qu’est-ce que je propose ? Pourquoi ? En anglais, s’il te plaît. **＋ Point** en ajoute d’autres, même sur plusieurs jours. L’enregistrement est automatique, un double-clic dans « Rapports » rouvre la suggestion.
- C’est réglé ? Décoche **dans le post** ou supprime le point avec ✕.
- **📊 Revenus depuis une sauvegarde …** insère une ligne par ressource, aussi plusieurs à la fois. Les noms sont ceux de ton empire, p. ex. `sr_crew` s’appelle « Bio-Forms » chez les Undine.
- Le bouton **▶ Schritt** copie d’abord le titre, puis le post. Avec la case **⌨ Avec la touche F8**, cela se fait sans quitter Discord. **Textes en encadrés** peut être désactivé. Après la copie, la suite est indiquée : envoyer, créer un fil si tu veux, saisir le lien.
- En haut est indiqué dans quel salon elle doit aller : Bêta dans `stnh_beta_suggestions`, version publique dans `stnh_suggestions`. Cela reste ainsi, même si tu changes ensuite de version.

**💡 Depuis ce cas …** (chasse aux bugs) fait une suggestion à partir du cas ouvert. **Reprendre les textes du cas** copie la description et le rapport dans les trois champs. Lis et modifie d’abord l’aperçu, puis applique. Le cas est conservé, ensuite le même bouton ouvre la suggestion correspondante. La même chose est possible dans « Rapports » par clic droit sur un cas : **💡 En faire une suggestion …**. Si le cas est encore un brouillon, l’outil demande ensuite une fois s’il doit aller aux archives.

## 10. Dépôt des rapports

Le [dépôt des rapports](https://spock55000.github.io/stnh-reports/) est la collection publique des rapports sur GitHub. La voie vers Discord reste en parallèle.

### Signaler un cas

La case **Aussi au dépôt des rapports** se trouve à côté de « Nécessite une nouvelle partie ». Avec elle, l’aperçu s’ouvre dès que tu as saisi le lien vers le post et appuyé sur Entrée. Sinon, sous le lien figure « C’est sur le forum. Aussi dans le dépôt des rapports ? » avec **🌐 Aperçu et signaler …**. **🌐 Signaler au dépôt des rapports …** sous le dossier du paquet ouvre la même fenêtre. La connexion et l’envoi se font comme dans le [guide pour débutants](anfaenger.md#pour-finir-le-dépôt-des-rapports). En plus :

- Ne saisis jamais un code que quelqu’un d’autre t’a envoyé. L’accès est rangé dans le gestionnaire d’identification de Windows, **Se déconnecter de GitHub** le supprime.
- Avant de créer, l’outil vérifie sur GitHub si un rapport existe déjà pour ce post. Si oui, il n’en crée pas un second et retient seulement le lien. Si la vérification échoue, rien n’est signalé. Ensuite, le cas affiche « ✓ Sur le forum et dans le dépôt » avec les deux liens.
- Si quelqu’un d’autre a écrit le rapport derrière ton lien, l’outil demande : c’est toi ? Un « Oui » retient le nom si le rapport vient de Discord, et la question ne revient plus jamais. Si c’est seulement la même erreur, le cas y reste lié. Si le lien était mauvais, le cas redevient un brouillon. Tant que tu n’as pas répondu, aucun statut n’y va. Tes noms se trouvent sous **⚙ Réglages** → **Messages**, à **Ton nom dans les anciens rapports**.
- Si le cas est déjà plus avancé que « signalé » et que tu as des droits dans le dépôt, le statut part aussitôt en commentaire si tu veux. La carte graphique et la RAM partent si elles figurent dans le rapport de bug.
- Après le signalement, la fenêtre indique quels fichiers il te reste à joindre, avec des boutons pour le dossier et le rapport. Glisse-les dans un commentaire dans le navigateur et coche **joint**.
- Les sauvegardes sont déjà dans le dossier sous forme de copie sans noms de joueurs, compressées en .zip, car GitHub n’accepte pas .sav. Si une sauvegarde a une structure inhabituelle, l’outil ne fait pas de copie nettoyée et renvoie vers la page [files.html](https://spock55000.github.io/stnh-reports/files.html). Les logs passent toujours par cette page. Une image de la mémoire vive (`minidump.dmp`) ne part jamais.
- L’outil joint lui-même les images si le programme GitHub CLI (`gh`) est présent dans une version récente et que tu as le droit d’écrire dans le dépôt. Chaque image peut être vue et décochée avant. Sinon elles figurent aussi dans la liste.
- **📎 Ajouter des fichiers …** (dans « 🔄 Comparer » sous « Seulement chez toi ») montre tous les rapports auxquels il manque encore des fichiers.

### Comparer avec le dépôt

**🔄 Comparer** (en haut dans « Rapports ») compare tes cas avec le dépôt des rapports, en lecture seule. L’association se fait par le lien vers le post.

- **Nouveaux rapports dans le dépôt** : récupérer les sélectionnés, aussi plusieurs à la fois. S’il y a derrière « Peut-être le même que », il s’agit du même événement ou de la même clé.
- **États plus récents dans le dépôt** : quelque chose a changé là-bas, pas chez toi. **Tout reprendre** les applique chez toi, **↩ Annuler l’action** revient en arrière. Sous **Différent des deux côtés** se trouve ce qui a changé des deux côtés, là seulement tu dois décider. Le plus avancé des deux est proposé.
  - **Celui du dépôt** reprend le statut de là-bas. **Garder seulement ici** ne change rien dans le dépôt, l’outil ne redemande que lorsqu’un côté change. **Plus tard** reporte à la prochaine comparaison. Avec la case **Afficher les décidés**, une ligne revient.
  - **🌐 Envoyer le mien au dépôt …** marche aussi pour plusieurs sélectionnés : une fenêtre montre toutes les lignes avec l’ancien et le nouveau statut. Seul le clic là-bas écrit les commentaires, l’un après l’autre avec une courte pause. **Arrêter** est possible à tout moment. En cas d’erreur, il s’arrête de lui-même et dit ce qui est déjà parti. Il faut pour cela être connecté à GitHub et avoir des droits dans le dépôt des rapports, sinon la raison est indiquée.
  - La même chose existe sur le cas : si le dépôt a un autre statut, **🌐 Donner aussi le statut au dépôt …** apparaît dans le rapport de bug.
- **Réponses de l’équipe** : les commentaires que l’équipe a écrits sous tes cas dans le dépôt des rapports. **💬 Mettre dans les échanges** inscrit les sélectionnés dans les échanges avec le développeur, avec le nom, la date et une valeur préremplie pour « C’est : ». **Pas nécessaire** les masque. Chaque commentaire ne vient qu’une fois. Les tiens, ceux du bot et les simples lignes comme « Status: Fixed » n’y figurent pas, et rien ne change tout seul dans le statut. Cela vaut aussi pour tes suggestions, tu les y trouves ensuite sous **💬 Réponses**.
- **Seulement chez toi** : les cas signalés qui manquent là-bas. **🌐 Signaler …** ouvre le cas avec l’aperçu. **🌐 Signaler tous les manquants …** montre une liste de tous les cas ayant un post sur Discord, ou seulement les sélectionnés si tu en as sélectionné plusieurs et cliqué sur « Signaler … ». Un clic sur une ligne montre exactement le texte qui sera public. Quand quelque chose attire l’attention (restes en allemand, ton nom d’utilisateur, peut-être déjà présent), la case n’est pas cochée. Seul **🌐 Signaler 12 publiquement** (le nombre est celui des cochés) les envoie, l’un après l’autre avec une courte pause. **Arrêter** est possible à tout moment, la prochaine exécution reprend avec le reste. Ici aussi, l’outil vérifie avant chaque rapport s’il existe déjà.
- **Supprimé du dépôt** apparaît quand l’un de tes rapports n’y existe plus. Pour chaque cas, choisis **Détacher du rapport**, **Signaler à nouveau …**, **Laisser tel quel** ou **🗑 Mettre le cas à la corbeille …**. Rien ne change tout seul, et plus rien n’est envoyé aux rapports supprimés. Après le détachement, l’outil demande si le cas doit aussi aller à la corbeille.
- Ensuite, dans « Rapports », les colonnes **N° dépôt** et **De** montrent ce qui s’y trouve. Le nom reste dans cette liste, il n’entre dans aucun cas, aucun paquet et aucune requête à une IA. Si le dépôt connaît déjà un événement, c’est indiqué dans le rapport de bug sous le feu tricolore.
- Au démarrage puis toutes les 30 minutes, l’outil regarde de lui-même, en lecture seule. Un nombre apparaît alors sur le bouton. Sous **⚙ Réglages** → **Messages**, tu le désactives (**Chercher les nouveaux rapports au démarrage**) ou tu changes l’intervalle (**Puis regarder à nouveau, toutes les**). Rien n’entre dans tes cas tant que tu ne cliques pas. Si quelqu’un d’autre y a changé le statut, il apparaît dans « Rapports » avec 🌐 devant. L’outil regarde aussi à l’ouverture de « Rapports », au plus toutes les cinq minutes.
- Pour les développeurs : si tu ouvres un rapport encore « Ouvert », il peut passer tout seul à « Vu » dans le dépôt des rapports, visible par tous. La première fois, l’outil demande. Ensuite, **↩ Annuler l’action** est proposé à chaque fois, et il y a un interrupteur sous **⚙ Réglages** → **Messages**. 👀 montre dans « Rapports » et lors de la comparaison ce que quelqu’un de l’équipe a déjà consulté.

### Un rapport est-il toujours d’actualité ?

**Toujours d’actualité ? …** montre dans une grande fenêtre si les endroits que cite un rapport ont changé : à gauche les endroits, à droite « À l’époque » et « Maintenant » côte à côte, les modifications en couleur et avec des signes. Le bouton existe lors de la comparaison, dans le pool de tests et par un clic droit sur les cas avec rapport. Sur les cas sans rapport et sur les occurrences, le même chemin s’appelle **↔ Comparer avec une autre version**. Ce n’est qu’une comparaison, sans IA, et le résultat reste sur ton PC. Modifié ne veut pas dire corrigé : seul le jeu montre si un bug a vraiment disparu, et pour cela il y a **✅ Vers le plan de test**. Si l’édition signalée n’est pas sur ton PC, tu en choisis une autre en haut. Quand une nouvelle bêta arrive, un bandeau en haut de la fenêtre propose de vérifier d’un coup tous les rapports ouverts. À la main, cela se fait lors de la comparaison avec **Quels rapports la nouvelle bêta concerne-t-elle ? …**, aussi pour les rapports non récupérés.

### Récupérer un cas

**🌐 Récupérer un cas …** (en haut dans « Rapports ») ouvre un rapport du dépôt comme ton propre cas : saisis le numéro ou le lien, regarde, **Créer un cas**. Titre, textes, tags, version, carte, empire, statut et lien suivent.

- L’outil ne télécharge les pièces jointes et les images qu’avec ton accord. Avant, le nom et la taille sont affichés. On ne télécharge que depuis GitHub, et seulement ce qui est connu comme image, texte, archive ou sauvegarde.
- S’il existe déjà un cas pour ce rapport, il est complété si tu le souhaites : il ne reçoit que ce qui lui manque, tes textes restent.
- Le texte vient d’autres personnes, c’est aussi indiqué dans le cas. On ne fait que lire, rien n’est envoyé.

## 11. Versions du mod

L’espace **🔄 Versions** montre ce qui diffère entre deux éditions du mod. **A** et **B** ont chacun leur choix, qui ouvre une liste : toutes les éditions de tes réglages, et sous chacune ses états avec version et date. En haut, tu tapes une partie du nom, de la version ou de la date pour chercher. **▶ Comparer A avec B** montre ce qui est différent dans B par rapport à A, en lecture seule. **⇄ Échanger** les intervertit, **🕘 Récents** ramène une paire précédente. Il ne faut pas de bêta pour cela.

- Si un dossier a un historique Git, ses cinq derniers états sont dans la liste, **Afficher les anciennes …** en montre plus. Quand une nouvelle bêta est là, elle est placée d’elle-même face à celle que tu connais déjà. Si tu as toi-même modifié quelque chose dans le dossier, il figure « avec tes propres modifications ». Sans Git, il n’y a que le dossier, et l’outil compare fichier par fichier.
- Si A est plus récent que B, l’outil le dit, mais ne t’arrête pas. Si les deux sont identiques, le bouton est grisé. S’il n’y a rien à choisir, **⚙ Indiquer les dossiers …** mène à la liste.
- **📋 Résumé …** copie une version courte en anglais, par exemple pour Discord : ce qui est nouveau, ce qui est corrigé selon le statut et ce qui n’existe encore qu’en développement. Si un des côtés n’est pas public, l’outil demande avant.
- Les rapports du dépôt de rapports qui citent un endroit modifié sont affichés avec leur numéro. Modifié ne veut pas dire corrigé, seul le statut le dit.
- La comparaison porte sur les événements, les objets de script et les clés de texte, pas sur les lignes. Un clic montre l’ancien et le nouveau.
- Que tester d’abord ? Les événements, les cartes et tout ce qui a déjà des rapports sont en haut. **✅ Ajouter au plan de test …** en fait des points pour le plan de test, tu choisis avant. Depuis l’état de développement, c’est volontairement impossible.
- **Texte manquant** montre les nouveaux objets sans texte anglais ou allemand. Si la source a un historique Git, un clic sur la ligne montre aussi quand le fichier a été modifié pour la dernière fois.
- **Concerne** montre en haut ce qui touche tes cas (archivés compris) : peut-être qu’un bug est corrigé. S’il existe un rapport à ce sujet dans le dépôt, son numéro et son titre y figurent, et un double-clic l’ouvre. Pour consulter, c’est partout le site web qui s’ouvre, et GitHub par un clic droit.
- Nouvelle partie ? Certains changements n’agissent pas dans une partie en cours. Pour les cartes, « Nouvelle partie nécessaire » ; pour les empires prédéfinis, les systèmes de départ, les origines et les événements qui ne tournent qu’au début de la partie, « Nouvelle partie probablement nécessaire ». La seconde est une supposition. S’il n’y a rien, l’outil ne le sait pas. Sur le cas, il y a pour cela la case **Nécessite une nouvelle partie** (rapport de bug et « 💬 Développeur … »). Dans « Rapports », 🆕 précède alors le statut.
- Quand Fork récupère une nouvelle Bêta, l’outil le signale dans le journal et relit les fichiers du mod.

## 12. Plan de test

**✅ Plan de test** dans l’espace **🧪 Tester** ouvre une fenêtre à part avec les points que tu veux vérifier pendant ce passage. Elle peut être sur un autre écran, même quand l’outil est réduit.

### Récupérer des points

- **🌐 Plans des développeurs …** récupère les plans de test ouverts sur la page du dépôt des rapports : choisir, regarder, importer. L’état et les notes restent si tu récupères un plan une nouvelle fois plus tard. Un plan ne modifie jamais tes propres points, même s’ils portent le même nom. Chaque point indique de quel plan il vient. Il ne va sur Internet qu’après ton clic, en lecture seule et seulement vers cette page, sans connexion et sans informations sur toi ou ton PC.
- **🧪 Pool de tests …** montre qui teste en ce moment quel point de ces plans. **✋ Je teste ça** prend un point et l’ajoute à ton plan de test, **↩ Rendre** le libère. **Résultats de mon plan de test** rassemble ce que tu y as coché. En bas, tu vois exactement ce qui part, seul **🌐 Envoyer publiquement** l’envoie comme ton commentaire sous le plan. Il faut pour cela être connecté à GitHub. Personne n’est exclu, et après 14 jours sans nouvelles un point est de nouveau libre. Si la liste est vide, la raison y est indiquée. Si un point vient d’un rapport, un double-clic l’ouvre. Sous le tableau, **↗ Voir le rapport**, **↗ Voir le plan** et **Ouvrir mon cas** ouvrent ce qui va avec le point sélectionné. Les développeurs créent eux-mêmes un point avec **🌐 Point pour d’autres testeurs …**, dans un plan nouveau ou existant. Tout le texte s’affiche d’abord. Si plusieurs personnes testent le même point, tous les noms sont là, avec à côté chaque résultat, sa version et sa note. Si les résultats divergent, c’est une information importante et pas une erreur. **Pas encore testé par moi** masque ce que tu as déjà vérifié.
- **Depuis un fichier …** lit une liste en texte : une ligne par point, `[ ] 1.2 Handel`, avec la description en retrait en dessous. Pour en savoir plus : [format de la liste texte](experte.md#format-de-la-liste-texte).
- **📋 2 listes sur 6** en haut déplie tes listes : d’un fichier, d’un plan des développeurs, de « Versions du mod » ou tes propres points. Une touche sur la ligne met la coche, seuls les points des listes cochées figurent dans le tableau. Enlever la coche ne supprime rien. **Tout** et **Aucune** les mettent ou les enlèvent toutes d’un coup, à partir de huit listes il y a un champ de recherche. Pour renommer ou retirer, fais un clic droit ou passe par **Liste**. Les fichiers du dossier `testplaene` y figurent d’eux-mêmes, **📂 Ouvrir le dossier** y mène. Si une liste indique « nouvelle version », une touche dessus lit le fichier modifié. L’état et les notes restent.
- **＋ Mon propre point** et **✎ Modifier** pour saisir à la main. Le tri se fait par empire, puis par titre.
- **Empire …** inscrit l’empire pour tous les points qui n’en ont pas, même pour une liste déjà importée. À l’import, la question vient d’elle-même, avec une proposition tirée du texte.

### Cocher

- **✓ Oui, ça va**, **– Impossible à tester** et **⏳ Plus tard** sautent au prochain point ouvert. Avec **✗ Non, un bug**, le point reste en place pour que tu puisses écrire une note.
- **✗ Non, un bug** crée en plus un brouillon, avec l’heure, l’image et la sauvegarde la plus récente. Donc : dans le jeu, Win + Shift + S, choisis la zone, puis appuie sur « Non, un bug ». Le cas ouvert reste tel quel, rien n’est analysé. **↗ Ouvrir le brouillon** y mène. Une image n’est utilisée qu’une fois. S’il en reste une vieille dans le presse-papiers, retire-la dans le brouillon avec ✕.
- Au doigt : glisser fait défiler la liste, le texte et la note, toucher sélectionne un point. Les barres de défilement sont plus larges pour cela. Un appui long montre ce que fait un bouton, sans le déclencher.
- Les séparations entre la liste, la description et la note se déplacent, un double-clic les remet en place. Dans une fenêtre large, le tableau est à gauche. Dans une petite, les quatre grands boutons cèdent d’abord, enfin la partie avec description et note défile.
- Par-dessus le jeu, la fenêtre n’est visible qu’en mode fenêtré ou sans bordure, pas en vrai plein écran.
- **Tout rouvrir** commence un nouveau passage : l’état et les notes des listes cochées sont vidés. Avant, tout est sauvegardé dans `testplan_<Datum>_<Uhrzeit>.json`. Les brouillons restent tels quels.
- Après chaque changement, l’enregistrement se fait tout seul dans `testplan.json` à côté de l’outil. À droite au-dessus de la note figure la date du dernier.

### Points pour des cas signalés

**🔗 Lier un cas …** sert aux points qui revérifient un cas déjà signalé. Dans une liste en texte, c’est aussi possible avec la ligne `Fall: 2026-12-25_232901` (l’identifiant est le nom du fichier du cas).

- **✓ Oui, ça va** y inscrit un retest, le cas devient « testeur : corrigé ». Si plusieurs points concernent le même cas, seulement quand tous sont bons. Le complément est ensuite prêt (**➕ Répondre …**), c’est toi seul qui l’envoies.
- **✗ Non, un bug** ouvre « Retesté » avec « Le problème persiste » et ta note, au lieu de créer un second cas. **C’est un autre bug** crée tout de même un brouillon.
- Si tu changes la réponse, le cas retrouve son statut précédent, si personne ne l’a modifié depuis.
- Si rien n’est lié mais que le point ressemble à un cas signalé, l’outil demande avant de créer un nouveau brouillon. Il ne lie jamais tout seul.

## 13. Après la partie

Si l’outil tourne en parallèle pendant que tu joues, il affiche une courte vue d’ensemble après la fermeture de Stellaris :

- Nouveaux messages dans `error.log` : ceux qui n’étaient dans aucun log antérieur. Les sélectionnés vont dans le brouillon, les cinq premiers types sont déjà cochés. La toute première fois, il n’y a pas encore de comparaison.
- La dernière sauvegarde et les nouvelles captures depuis le démarrage, du jeu (F11) et de Windows. Décoche ce qui n’a rien à voir.
- Si Stellaris a planté, c’est écrit en haut, avec la date et l’heure. Avec la case, le rapport de plantage va dans le brouillon.
- Un brouillon vaut-il la peine ? L’outil explique les messages connus en mots simples quand tu cliques sur la ligne. Il ne dit que ce que dit le message lui-même. Les inconnus restent sans explication.
- **→ Créer un brouillon** en fait un cas dans « Rapports ». Le cas ouvert reste tel quel. Les messages qui ne diffèrent que par une valeur tiennent sur une seule ligne du brouillon, avec toutes les valeurs. En dessous, choisis **Un seul cas groupé** ou **Un cas par cause**. Le bouton indique combien de brouillons seront créés.

Pour désactiver : la case **Afficher après la partie** dans la fenêtre ou **Vue d’ensemble après la partie** dans **⚙ Réglages**. En mode débutant, elle n’apparaît pas. L’outil ne modifie rien dans le jeu, il regarde seulement s’il tourne.

### Logs du jeu et parties

Stellaris vide `game.log` et `error.log` à chaque démarrage. Après le jeu, l’outil sauvegarde les deux, compressés, dans le dossier `spiellogs`, un dossier par partie. S’il ne tournait pas, il le fait au démarrage suivant. Sous **⚙ Réglages** → **Logs du jeu**, tu peux le désactiver, ou avec **Sauvegarder les logs aussi en arrière-plan** l’activer même quand l’outil est fermé. C’est là aussi que tu importes les sauvegardes des anciens scripts. Les logs restent sur ton PC, car ils contiennent les noms d’autres joueurs. **🎮 Parties …** dans l’onglet Erreurs du log montre pour chaque partie quelles années tu as jouées et quand. Si tu as chargé une sauvegarde plus ancienne, les années écartées sont en pointillés et ne comptent nulle part. Si ce n’était qu’un bref coup d’œil à un ancien état, l’outil demande lequel compte.

**Copier les sauvegardes pendant le jeu**, dans les mêmes réglages, est désactivé par défaut. Une fois activé, l’outil copie chaque nouvelle sauvegarde dans le dossier `spielstaende` pendant que tu joues, avec la date et l’heure dans le nom. Les sauvegardes automatiques que Stellaris écraserait sont ainsi conservées. Les copies prennent de la place : une sauvegarde fait en général 5 à 15 Mo.

**📈 Économie …** dans la fenêtre des parties montre comment évoluent les empires des joueurs : flottes, revenus, stocks, accords commerciaux et sujets avec leurs tributs. Choisis une partie à gauche, puis **▶ Évaluer**. Chaque sauvegarde est un point : plus il y en a, plus c’est précis. **Choisir des sauvegardes …** prend aussi des fichiers d’un autre dossier, par exemple ceux de l’hôte. « Ce qui se remarque » donne des chiffres, pas des verdicts : clique sur une ligne et tu lis dessous comment cela peut arriver innocemment. L’analyse n’a lieu qu’une fois Stellaris fermé.

En dessous, tu vois combien de secondes une année de jeu a pris et à partir de quand elle dure plus longtemps. C’est une indication, pas une cause : les pauses et une autre vitesse ne figurent pas dans le log. On peut placer deux parties côte à côte. Les points sur la frise chronologique sont des cas que tu as créés en jouant, et les messages de `error.log` portent la date du jeu. **📊 Ouvrir dans l’analyseur de log** ouvre la partie dans le navigateur, avec l’économie, les guerres, les classements et la carte. Cette partie est de Grinsel et n’a pas besoin d’Internet. La population et les empires n’y figurent que si l’enregistrement est activé dans le jeu : Contacts → Adv Diplomacy → Advanced country data logging options. Au-dessus figurent les réglages de la partie d’après sa dernière sauvegarde, **⚙ Réglages …** les montre tous.

## 14. Réglages

**⚙ Réglages** en haut à droite existe à tous les niveaux. À gauche tu choisis la rubrique, tout prend effet aussitôt.

- **Général** : version du mod, orthographe (**Souligner les mots inconnus**), vue d’ensemble après la partie et **Langue**. Le choix avec drapeau (allemand, anglais, finnois) change aussitôt toute l’interface (anglais = britannique), le post du forum reste en anglais. Le journal de débogage, l’évaluation des sauvegardes et le CSV restent en allemand. Pour améliorer les traductions : `sprachen.json` (texte allemand → `en`, `fi`), puis redémarre l’outil.
- **Je suis** (sous « Général ») : joueur, testeur de la bêta ou développeur. Les développeurs ont deux lignes de plus sous « Dossiers », pour l’état de développement et pour le dossier de publication. Aucun des deux n’est public, rien n’en passe dans un rapport. Tu choisis la même chose avec le bouton en haut à droite. Toi seul le vois.
- **Apparence** : couleur, forme, taille, daltonisme, icône et l’épinglage à la barre des tâches. Ce qui existe est décrit sous [apparence en détail](experte.md#apparence-en-détail).
- **Dossiers** : mod, Stellaris, logs, sauvegardes et états de Stellaris conservés. ✓ veut dire trouvé. Si ⚠ suit « Dossiers », l’un n’a pas été trouvé. Un clic sur le mod en haut à gauche de la fenêtre principale ouvre directement cette rubrique.
- **Messages** : archives, tags, **Utiliser Discord** et la fréquence à laquelle l’outil regarde dans le dépôt des rapports.
- **Maintenance** : **🔎 Vérifier la configuration** montre avec ✓ et ✗ si tout fonctionne et dit ce qui manque. **🧹 Nettoyer le dossier de débogage** liste tous les dossiers avec titre, date et taille. « ⚠ cas inexistant » veut dire que le cas correspondant n’existe plus. Les sélectionnés vont à la corbeille après confirmation. Le cas ouvert et `fehler.log` restent toujours.
  **⬆ Chercher une nouvelle version …** n’existe que dans le paquet sans installation de Python, sinon c’est Fork qui récupère la nouvelle version. Avant l’installation, l’outil sauvegarde l’ancien état, avec les cas, suggestions, plan de test et réglages, dans un dossier `_sicherung_…`. Il ne touche pas aux images ni aux sauvegardes. Avant le clic sur **⬆ Installer et redémarrer**, la fenêtre indique ce qui est nouveau.
  **Chercher une nouvelle version une fois par jour** : au deuxième démarrage, le paquet pose une fois la question. Sans un oui, rien ne va sur Internet. S’il y a une nouvelle version, une flèche avec la nouvelle remplace le numéro de version, un clic ouvre la même fenêtre.
  **🧹 Nettoyer les anciennes copies** montre les dossiers `_sicherung_…` avec date et taille. Les sélectionnés vont à la corbeille après confirmation, le plus récent reste toujours.
- **À propos de A.R.G.U.S.** : version et signaler un problème.

### Langue

**Langue** se trouve dans ⚙ Réglages, rubrique Général. L’allemand, l’anglais et le finnois sont complets. S’il manque un texte dans une autre langue, il apparaît en anglais. Ce qu’une IA a traduit y est signalé comme tel. **✏ Signaler un texte faux …** à côté aide à l’améliorer : chercher le texte, taper le texte correct, copier et envoyer toi-même sur GitHub.

## 15. Tableaux et fenêtres

- Tableaux : un clic sur un en-tête trie, le petit **▾** dessus filtre. Le clic droit sur un en-tête donne les colonnes et les largeurs, le clic droit sur une ligne la copie. Tout le reste est sous [les tableaux en détail](experte.md#les-tableaux-en-détail).
- Recherche dans les textes : Ctrl + F dans chaque champ de texte, p. ex. dans les occurrences. Entrée saute plus loin, Shift + Entrée en arrière, Échap ferme. Un mot sélectionné est repris aussitôt.
- Deuxième écran : toutes les fenêtres se rouvrent là où tu les avais en dernier. **⧉** (à droite des onglets « Occurrences » … et au-dessus de l’aperçu du rapport de bug) montre le texte dans une fenêtre à part. Il y suit les changements, et la fenêtre reste quand l’outil est réduit. On ne peut pas y modifier le texte.

### Ce que signifient les couleurs

La même règle partout. Il y a toujours un mot ou un signe.

- Rouge : cassé, ou impossible à annuler. Les boutons pour annuler, abandonner ou supprimer sont bordeaux.
- Orange : ici, tu dois faire quelque chose. Le bouton le plus important est aussi orange.
- Vert : terminé.
- Bleu : cliquable ou sélectionné.
- Gris : pour information seulement.

## 16. Journal et problèmes avec l’outil

En bas à droite se trouvent **🗒** (journal), **🩺** (journal de débogage), **🛠 Signaler un problème** et le numéro de version. Survole un symbole pour voir son nom :

- **Journal** : tous les messages d’état depuis le démarrage.
- **Journal de débogage** : ce que tu as manipulé dans l’outil et ce qui tourne en arrière-plan, en direct et en lecture seule. « Afficher » choisit un genre, p. ex. les cas ; les erreurs sont toujours incluses. Ctrl + F cherche, **📂 Ouvrir le dossier** mène aux fichiers. Si tu remontes, tu peux lire tranquillement. Les deux fenêtres retiennent leur place et se rouvrent au prochain démarrage si elles étaient ouvertes à la fermeture. Le choix « Erreur » montre seulement ce qui a mal tourné dans l’outil, avec les détails. Après une erreur, le bouton rouge y mène directement.
- **🛠 Signaler un problème** sert aux erreurs de l’outil lui-même, pas du mod. L’ancien rapport de plantage y est inclus. Le bouton est aussi dans **⚙ Réglages** et dans le journal de débogage. Après une erreur de l’outil, « ⚠ » apparaît sur le bouton. Si tu passes par le navigateur, la fenêtre demande ensuite si cela a marché et ne vide les champs qu’après ton oui.
  - Un titre et trois courts champs suffisent. L’outil y ajoute lui-même : la version, les plantages et les erreurs du programme, le résultat de « Vérifier la configuration », quelques réglages et les derniers boutons. Le cas ouvert et une image ne partent que si tu le veux.
  - L’outil retire les clés, les connexions, ton nom, le nom de ton ordinateur, les chemins complets et les adresses de ton réseau. En bas figure tout ce qui part, tu peux le modifier.
  - **📋 Copier** et **💾 Enregistrer …** servent à transmettre, **🌐 Signaler sur GitHub …** crée le rapport publiquement dans le dépôt de l’outil. Avec une connexion à GitHub, c’est direct, tu vois d’abord le titre et le texte. Sans connexion, le navigateur s’ouvre : le titre y est déjà, tu colles le rapport avec Ctrl + A et Ctrl + V. Rien n’est envoyé automatiquement.
  - **🤖 Copier l’état pour une IA …** décrit en texte ce que l’outil montre en ce moment, pour une IA qui t’aide. Tu le vois avant. Les cas, ce que tu as tapé, les clés et les chemins n’y sont pas.
  - Après un plantage, l’outil pose la question au prochain démarrage. Cela arrive aussi si Windows le ferme à l’extinction. S’il ne démarre pas du tout, le rapport se trouve sous `debug/startfehler.md`.

**📂 Debug** sous « Plus », dans l’espace « Cas », ouvre le dossier avec toutes les étapes du cas actuel. Ce que contient ce dossier et ce que l’outil enregistre en cas de blocage ou de plantage se trouve dans la [partie à consulter pour experts](experte.md#le-dossier-de-débogage).

## 17. Limites connues

L’évaluation des sauvegardes ne regarde que ton propre empire et les planètes dont tu donnes l’ID, pas les flottes ni les empires de l’IA en détail. Elle ne peut pas vérifier les conditions avec des déclencheurs (requêtes) propres au mod, p. ex. `has_ancrel`, et le dit.
