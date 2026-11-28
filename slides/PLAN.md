# Plan du deck : Tools-in-Action 30 min (variante Quickie 20 min)

Titre : **L'écran change : mes tests Cucumber cassent, un agent vérifie en attendant**

(Deck v4. Le titre v3, « mes step definitions cassent, pas l'agent », opposait les tests à l'agent et laissait croire
que les tests étaient inutiles : il est remplacé.)

Le deck suit 4 étapes, affichées en surtitre sur chaque slide : **DÉPART → PROBLÈME → CIBLE → COMMENT**.

| Étape | En une phrase |
|---|---|
| **Départ** | Votre équipe écrit des scénarios Gherkin ; Cucumber les joue grâce aux step definitions, le code Java qui traduit chaque phrase du scénario en clics Playwright. Ces tests tournent en CI à chaque commit (17 scénarios en 24 s) : ils sont précieux. |
| **Problème** | Leur maintenance quand l'écran change. Une refonte sans changement de comportement casse 7 scénarios justes sur 11 (2 step definitions à réécrire), et 3 tests pièges échouent pour une autre raison (leur piège n'est plus testé) : tant que les step definitions ne sont pas réparées, la CI ne dit plus si l'appli marche. |
| **Cible** | Garder les tests Cucumber en CI (slide « Ce que ce talk ne dit pas : supprimez vos tests »), et pouvoir : (a) savoir tout de suite après une refonte si le comportement est toujours bon, pendant qu'on répare les step definitions ; (b) jouer un scénario neuf, sur une fonction déjà codée, avant d'écrire sa step definition ; (c) repérer les scénarios ambigus. Atteignable : un agent qui regarde l'écran donne 204 verdicts justes sur 204, refonte comprise. |
| **Comment** | L'outil **gherkin-eyes**, lancé à ces trois moments, jamais à la place de la CI : il est 20 fois plus lent et payant. Plus 3 règles d'écriture tirées de ses refus. |
| **Outil** | `gherkin-eyes features/ --url <appli>` (dossier `outil/`, Python sans dépendance, Apache-2.0, sur Playwright MCP) → `rapport.html` (verdict, explication, capture de l'écran final) + `junit.xml`. Installation : `pipx install "git+https://github.com/mekkiamiri/bdd-agent-eyes#subdirectory=outil"`. |

**Vocabulaire** (chaque terme est expliqué à sa première apparition dans les slides) :
- *agent* : une IA qui pilote un vrai navigateur, comme un testeur qui regarde l'écran (slide 1) ;
- *Gherkin* : le scénario en phrases (Soit, Quand, Alors) ; *Cucumber* : l'outil qui exécute ces phrases ;
  *Playwright* : la bibliothèque qui pilote le navigateur ; *step definition* : le code Java qui relie une phrase à
  des clics ; *aria-label* : le nom d'un bouton pour les lecteurs d'écran, invisible à l'écran (slide 3).
  Ensuite on dit « step definitions » ou « code d'automatisation ».

**Objectif du talk** (ce que le public fera lundi) : garder ses tests Cucumber en CI ; installer gherkin-eyes et le
lancer le jour de la prochaine refonte, ou sur un scénario neuf ; écrire ses scénarios avec les 3 règles.

**Promesse** (« vous repartirez avec ») :
1. **L'outil** gherkin-eyes : une commande, un rapport HTML et un fichier JUnit ; sortie réelle : 17 verdicts conformes sur 17, avant et après la refonte.
2. **Les chiffres** : une refonte casse 7 scénarios Cucumber justes sur 11 ; l'agent garde ses verdicts, mais coûte 28 s et 12 centimes de dollar par scénario, contre 1,4 s pour Cucumber.
3. **Qui fait quoi** : Cucumber à chaque commit ; l'agent après une refonte, pour un scénario neuf, pour repérer l'ambigu.

**Le message en une phrase** : gardez vos tests Cucumber en CI ; le jour où l'écran change et que leurs step
definitions cassent, un agent qui regarde l'écran vous dit, pendant que vous les réparez, si l'appli marche toujours.

Public : développeurs Java et testeurs qui écrivent ou maintiennent du Gherkin (Cucumber, Playwright), niveau intermédiaire.

| n° | étape | titre-phrase | objectif : le public doit penser… | preuve (capture) | durée |
|---|---|---|---|---|---|
| 1 | départ | L'écran change : mes tests Cucumber cassent, un agent vérifie en attendant | « Il ne va pas me dire de jeter mes tests. » | annonce du chemin ; « agent » défini | 1 min |
| 2 | départ | Mon appli de démo : une petite boutique en 3 écrans, et 17 scénarios qui la décrivent | « Je vois l'appli. » | `app-v1-catalogue`, `app-v1-panier`, `app-v1-livraison` | 1 min 30 |
| 3 | départ | Chaque phrase du scénario a sa step definition : du code Java qui la traduit en clics Playwright | « C'est exactement ce que je fais. » | `scenario-et-step` (panier.feature l. 9-13, Etapes.java l. 94-98) ; lexique | 2 min |
| 4 | départ | Ces tests sont précieux : ils tournent en CI à chaque commit, 17 scénarios en 24 s | « Mes tests ont de la valeur. » | `cucumber-v1-vert` (run 45566605569) ; 23,9 s pour 17 | 1 min 30 |
| 5 | problème | Le front refait l'écran : même boutique, mêmes règles, mais le HTML a changé | « Ça se ressemble, mais le code a bougé. » | `app-v1-panier` / `app-v2-panier` côte à côte ; CHANGEMENTS.md | 1 min 30 |
| 6 | problème | Résultat : 7 scénarios justes sur 11 cassent, alors que l'appli marche | « C'est ma douleur, chiffrée. » | `cucumber-v2-rouge` (même run) + `html-avant-apres` | 2 min 30 |
| 7 | problème | Tant que les step definitions ne sont pas réparées, la CI ne dit plus si l'appli marche | « Le problème, c'est l'entretien, pas le test. » | 7 rouges à tort, 3 pièges qui échouent ailleurs, 10/17 (`resultats/LISEZMOI.md`) | 2 min |
| 8 | cible | Ce que ce talk ne dit pas : « supprimez vos tests Cucumber ». Gardez-les. | « Mes tests restent la référence. » | 1,4 s, reproductibles, sans IA | 1 min |
| 9 | cible | Qui fait quoi : Cucumber à chaque commit, l'agent aux trois moments où les tests ne suivent pas | « Je sais quand utiliser quoi. » | schéma à deux colonnes | 1 min 30 |
| 10 | cible | L'agent lit le scénario, regarde l'écran, clique : 204 verdicts justes sur 204, refonte comprise | « J'ai compris le mécanisme, et ce n'est pas un coup de chance. » | 153 + 51 passages, 0 passe à tort | 2 min |
| 11 | comment | L'outil gherkin-eyes : une commande, un rapport avec le verdict, l'explication et l'écran final | « Je peux l'installer en sortant. » | `rapport-gherkin-eyes-v1` (outil/exemple/) ; **démo live** | 4 min |
| 12 | comment · moment a | Le jour de la refonte, même commande : 17/17, le comportement est bon. On répare les tests sereinement. | « Mon problème de la slide 7 a une réponse. » | `rapport-gherkin-eyes-v2` (outil/exemple-v2/) ; 10/17 contre 17/17 | 2 min 30 |
| 13 | comment · moments b et c | Scénario neuf ou ambigu : il ne force pas, il ne devine pas, et il dit quoi corriger | « Il ne clique pas au hasard ; mes scénarios s'améliorent. » | `ecran-epuise` ; citations ; 27 refus sur 27 ; 3 règles | 2 min 30 |
| 14 | comment · le prix | L'agent ne remplace pas la CI : 20 fois plus lent, et payant | « Il ne remplacera pas ma CI, et je sais pourquoi. » | 1,4 s contre 28 s, 6 à 16 centimes ; juge à l'aveugle 9/10 | 2 min |
| 15 | fin | Gardez vos tests Cucumber en CI. Ajoutez des yeux pour les jours où l'écran change. | La phrase à retenir, et les 2 commandes. | `pipx install …` + `gherkin-eyes …` | 1 min 30 (+ questions) |

Total : 29 min + 1 min de marge.

## Variante Quickie 20 min (10 slides)

Garder **1, 3, 4, 6, 7, 8, 9, 11, 12, 14** (finir sur la 14 en affichant les 2 commandes de la 15).
On retire l'appli seule (2 : la montrer pendant la démo), la comparaison visuelle (5 : dire « même écran, HTML refait »
sur la 6), le mécanisme (10 : une phrase sur la 9), les scénarios neufs et ambigus (13 : une phrase sur la 9).
Minutage : 1 · 2 · 1 · 2,5 · 2 · 1 · 1,5 · 4 (démo) · 2 · 2 = 19 min, plus 1 min de marge.

## Skim test (titres seuls)

Départ : une appli, 17 scénarios ; chaque phrase a sa step definition, du code Java qui clique avec Playwright ; ces
tests sont précieux, en CI à chaque commit → problème : le front refait l'écran, le HTML change ; 7 scénarios justes
sur 11 cassent alors que l'appli marche ; tant qu'on n'a pas réparé, la CI ne dit plus si l'appli marche → cible : ce
talk ne dit pas de supprimer vos tests ; Cucumber à chaque commit, l'agent à trois moments ; l'agent y arrive (204 sur
204) → comment : l'outil gherkin-eyes ; le jour de la refonte, 17/17, on répare sereinement ; scénarios neufs ou
ambigus, il ne devine pas ; il ne remplace pas la CI (20 fois plus lent) → gardez vos tests, ajoutez des yeux.

## Captures (dossier `docs/slides/img/`)

Toutes réelles, prises avec WebKit de Playwright sans fenêtre (Chrome sans fenêtre est interdit sur le poste de
l'auteur) ; aucune barre d'adresse ni chemin local visible. Les rendus de code et de journaux sont des pages HTML
sombres générées par `slides/captures/rendus.py`, à partir du code du dépôt et du journal réel de la CI.

| Fichier | Légende | Source | Slide |
|---|---|---|---|
| `app-v1-catalogue.png` | Catalogue de l'appli d'origine : Tournevis épuisé, bouton grisé, panier vide | `docs/app` | 2 |
| `app-v1-panier.png` | Appli d'origine, Marteau et Mètre ruban au panier : 2 articles, 21,90 € | `docs/app` (état préparé par `slides/captures/etat.js`) | 2, 5 |
| `app-v1-livraison.png` | Livraison remplie, conditions cochées (appli d'origine) | `docs/app` | 2 |
| `app-v2-catalogue.png` | Catalogue après la refonte : produits en cartes, panier en colonne | `docs/app-v2` | réserve |
| `app-v2-panier.png` | Même état après la refonte : mêmes textes, même total, autre mise en page | `docs/app-v2` | 5 |
| `app-v2-livraison.png` | Livraison après la refonte : boutons dans une barre, ordre inversé | `docs/app-v2` | réserve (notes de la 5) |
| `scenario-et-step.png` | Le scénario « Ajouter un produit » et sa step definition Java, sélecteur Playwright surligné | `features/panier.feature` l. 9-13, `Etapes.java` l. 94-98 | 3 |
| `cucumber-v1-vert.png` | Journal CI : « Ajouter un produit » vert sur l'appli d'origine | job `reference-cucumber-v2`, run 45566605569 | 4 |
| `cucumber-v2-rouge.png` | Journal CI : la même étape rouge sur l'appli refondue (TimeoutError, nom de bouton introuvable) ; « 7 scénario(s) cassé(s) sur 17 » | même run (extrait ; pile d'appels et horodatages retirés) | 6 |
| `html-avant-apres.png` | HTML du bouton « Ajouter » avant et après : aria-label reformulé, texte visible identique | `docs/app/index.html`, `docs/app-v2/index.html` | 6 |
| `rapport-gherkin-eyes-v1.png` | Rapport gherkin-eyes sur l'appli d'origine : 17/17, 473 s cumulées, 1,98 $ (3 lignes sur 17 affichées) | `outil/exemple/rapport.html` | 11 |
| `rapport-gherkin-eyes-v2.png` | Rapport gherkin-eyes sur l'appli refondue : 17/17, 389 s cumulées, 2,22 $ (3 lignes sur 17 affichées) | `outil/exemple-v2/rapport.html` | 12 |
| `ecran-epuise.png` | Écran final capturé par l'agent : Tournevis épuisé, bouton grisé, panier à 0 | `outil/exemple/passages/…` | 13 |

Aperçus du deck construit (WebKit sans fenêtre, 1920 × 1080) : `slides/apercu/`.

## Sources des chiffres

`resultats/LISEZMOI.md`, `resultats/synthese-agent.json`, `resultats/agent-*/resultats.json`,
`resultats/robustesse-v2/agent-les-deux/resultats.json`, `docs/app-v2/CHANGEMENTS.md`, CI run 45566605569 (job
`reference-cucumber-v2`), `outil/exemple/resultats.json` (série gherkin-eyes du 28/11/2026 sur `docs/app`),
`outil/exemple-v2/resultats.json` (même série sur `docs/app-v2`), `revue/juge-aveugle.json` (juge à l'aveugle).
Chaque note de slide cite le sien.
