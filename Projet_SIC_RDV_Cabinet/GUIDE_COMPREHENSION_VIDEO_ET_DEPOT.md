# Guide Complet du Projet (Pour Débutant) : Comprendre, Filmer, Déposer & Assumer l'IA

> **À qui s'adresse ce document ?** À n'importe quel membre du groupe qui découvre le projet ou n'a pas suivi tout le module SIC. En 10 minutes de lecture, vous comprendrez **tout le projet sans jargon compliqué**, vous saurez **exactement quoi montrer dans la vidéo**, **comment préparer le dossier Drive** pour le dépôt, et **comment parler de l'IA intelligemment** (sans jamais donner l'impression que « l'IA a tout fait »).

---

## 1. Le Projet expliqué simplement (sans connaître le module)

### C'est quoi le module SIC en une phrase ?
Un **Système d'Information (SI)**, ce n'est pas juste un logiciel : c'est la manière dont les gens d'une organisation (ici un cabinet médical) échangent des informations pour travailler ensemble sans erreurs ni perte de temps. Le module **SIC** enseigne comment **dessiner** ces façons de travailler (**BPMN 2.0**) puis les **automatiser** dans un outil (**BPMS**).

### Notre sujet : le Cabinet Médical « El-Amel »
Imaginez un vrai cabinet médical avec **2 médecins** et **1 secrétaire**.
- **Avant (le problème) :** la secrétaire gère tout au téléphone et sur un cahier papier. Entre 8h et 10h, la ligne est saturée. Si elle note un rendez-vous sur un post-it en attendant de le recopier, deux patients finissent avec la même heure (c'est ce que le cours appelle du **bruit**). En plus, environ 20 % des patients ne viennent pas sans prévenir (*no-show*), et personne n'est là pour récupérer la place libre.
- **Notre solution :** remplacer le cahier papier par **3 processus clairs** et une application qui automatise ce qui est répétitif, tout en laissant les vraies décisions humaines à la secrétaire et au médecin.

### Les 6 mots du cours traduits en français simple (pour comprendre le rapport et répondre aux questions)
| Mot du cours | Traduction simple dans notre projet |
| :--- | :--- |
| **As-Is / To-Be** | **As-Is** = comment le cabinet travaille aujourd'hui (téléphone + cahier papier). **To-Be** = notre nouvelle solution améliorée. |
| **SP / SOP / SI** | **SP (Pilotage)** = le médecin chef qui décide des règles et regarde les statistiques. **SOP (Opérant)** = la secrétaire et le médecin qui travaillent chaque jour. **SI** = tout ce qui transporte l'information entre eux et le patient. |
| **Décision programmable vs non programmable** | **Programmable** = l'ordinateur peut trancher seul (*« Est-ce que 10h00 est libre ? Oui/Non »*). **Non programmable** = seul l'humain peut décider (*« Ce patient a raté 3 RDV, est-ce qu'on le réintègre ? »* ou *« Est-ce une vraie urgence à glisser à midi ? »*). |
| **SI ≠ SIQ / SIA / SAI** | Le **SI** est l'organisation humaine complète ; le **SIQ** (ou **SAI**) est uniquement l'outil informatique qu'on greffe dessus pour automatiser ce qui est programmable. |
| **SIPOC / IGOE / Token & Arity** | Des méthodes du cours qui prouvent scientifiquement pourquoi on a découpé le projet en **3 processus** (la limite du sujet est 3 max !) et pas en 1 seul schéma géant illisible. |
| **SIAD** | Le tableau de bord de chiffres (taux de remplissage, taux d'absences, places récupérées) qui aide le médecin à prendre des décisions. |

### Que font nos 3 processus ? (3 phrases à retenir par cœur)
1. **Processus 1 — Prendre un rendez-vous :** Le patient demande un créneau → le système vérifie si c'est libre et si le patient n'est pas bloqué → soit il confirme avec un code, soit il met en liste d'attente, soit (urgence ou patient bloqué après 3 absences) il envoie la demande à la secrétaire pour qu'elle tranche humainement.
2. **Processus 2 — Rappel la veille (J-1) & Annulation :** La veille à 9h00, le système envoie un rappel → le patient confirme, annule (ce qui donne aussitôt la place au 1er patient de la liste d'attente !), ou ne répond pas au bout de 12h (ce qui crée une tâche pour que la secrétaire le rappelle).
3. **Processus 3 — Le jour J (Accueil, Consultation & Bilan) :** À l'accueil, la secrétaire note si le patient est arrivé (sinon *No-Show* et +1 au compteur d'absences) → le médecin consulte et note sa synthèse → le système envoie le récapitulatif au patient et met à jour les statistiques **SIAD** en même temps.

---

## 2. Ce qu'il faut absolument montrer dans la Vidéo (5 à 6 minutes max)

> **Règle du sujet :** 5 à 6 slides maximum, 5 à 6 minutes maximum, et **les 3 membres doivent parler chacun leur tour**.

### Répartition exacte des 3 intervenants
| Partie | Qui parle | Temps | Ce qui doit être visible à l'écran |
| :--- | :--- | :--- | :--- |
| **Partie 1** | **Membre 1** | **0:00 → 1:50** *(1 min 50)* | **Slides 1 et 2** (`Presentation_SIC_RDV_Cabinet.pdf`). Explique le problème du cabinet, le schéma *As-Is*, et comment SIPOC/IGOE + Token/Arity donnent 3 processus. |
| **Partie 2** | **Membre 2** | **1:50 → 3:40** *(1 min 50)* | **Slides 3 et 4**. Passe le curseur sur les schémas **P1**, **P2** (*Event-Based Gateway*) et **P3** (*Parallel Gateway & SIAD*) en expliquant qui fait quoi (Patient / Système / Secrétaire / Médecin). |
| **Partie 3** | **Membre 3** | **3:40 → 5:30** *(1 min 50)* | **Slide 5** (15s), puis **démonstration en direct à l'écran** (55s–1min), puis **Slide 6** (15s) pour conclure. |

### Les 3 preuves indispensables à montrer pendant la démo vidéo (Partie 3 — uniquement dans Bonita & Trello/Jira)
Pour que la prof voie que le projet **tourne vraiment** dans les outils officiels du module, montrez **en direct** :
1. **Bonita Studio (`01_...` / `03_...`) :** montrer le diagramme To-Be importé (avec `0 errors` dans *Problems*), le BDM `DemandeRDV` déployé, le mappage des acteurs et une condition Groovy sur une passerelle `X`.
2. **Bonita User Application / Portal (`localhost:8080`) :**
   - Démarrer un cas (`Processes → Start → Submit`).
   - Dans **Tasks → To do**, prendre (`Take`) puis exécuter (`Execute`) la tâche humaine d'accueil, rafraîchir pour montrer la tâche suivante du médecin, puis exécuter jusqu'à la fin.
   - Montrer **`Done tasks`** et **`Cases → Archived`** (preuve que le workflow complet s'est terminé).
3. **Trello / Jira :** montrer votre tableau Kanban (importé depuis `tableau_taches_kanban.csv`) avec les 10 tâches réparties sur les 3 membres.

---

## 3. Comment préparer et remettre les 3 Livrables (Checklist Dépôt)

**Date limite stricte :** **28 Novembre 2026 avant 23h59** sur **Classroom** (lien Google Drive).  
*(En cas de problème technique uniquement : envoi à `latifa.mahdaoui@usthb.edu.dz`.)*

### Avant de compresser / déposer sur Drive, vérifiez ces 5 points :
- **Point 1 — Mettre vos vrais noms et matricules :** ouvrez `Livrable_1_Rapport/Rapport_MiniProjet_SIC_RDV_Cabinet.docx` (ou modifiez `src/build_rapport.py` puis relancez `python build_rapport.py`) pour remplacer `[Nom & Prénom Membre 1/2/3 — Matricule]` et exportez en **PDF** (entre **5 et 10 pages**, le nôtre fait **8 pages**). Ajoutez aussi vos 3 noms sur la Slide 1 de `Livrable_2_Presentation/Presentation_SIC_RDV_Cabinet.pptx`.
- **Point 2 — Capture de gestion de projet (optionnel mais conseillé) :** importez `Livrable_3_Produit_BPMS/gestion_projet/tableau_taches_kanban.csv` dans **Trello / Jira / Asana** si vous souhaitez insérer une capture de votre propre compte à la place de la Figure 7 du rapport.
- **Point 3 — Preuve d'exécution Bonita :** ajoutez 1 capture de vos tests **Bonita Portal** dans le rapport (ou montrez-la en direct dans la vidéo).
- **Point 4 — Structure propre du dossier Google Drive :**
  - `1_Rapport/Rapport_MiniProjet_SIC_RDV_Cabinet.pdf`
  - `2_Presentation/Presentation_SIC_RDV_Cabinet.pdf` (ou `.pptx`) + **votre vidéo `.mp4`** (5 à 6 min)
  - `3_Produit_BPMS/` contenant les schémas As-Is/To-Be (`.bpmn`, `.png`), les fichiers Bonita (`.bos` exportés depuis Bonita Studio via *Export → BOS archive* + `bom.xml`), et le suivi Trello/Jira (`tableau_taches_kanban.csv`).
- **Point 5 — Droits de partage Drive :** réglez le lien Drive sur *"Tous les utilisateurs disposant du lien peuvent consulter"* avant de le déposer sur **Classroom** !

---

## 4. Comment parler de l'IA sans dire (ni laisser croire) que « l'IA a tout fait »

Le cahier des charges (**Section 8**) **autorise l'usage de l'IA**, à 3 conditions : **citer l'outil**, **dire sur quels problèmes précis il a aidé**, et **expliquer vos choix**.  
Ce que les professeurs pénalisent, ce n'est **pas** d'utiliser l'IA — c'est quand l'étudiant dit ou donne l'impression qu'il a juste tapé un prompt et rendu le résultat sans comprendre !

### La règle d'or : distinguer *« Qui a pensé et décidé ? »* de *« Qu'est-ce qui a accéléré la technique ? »*
- **C'est VOUS (l'équipe) qui avez fait le travail d'ingénierie SI :**
  - Vous avez choisi le domaine (cabinet médical) et analysé ses vrais problèmes (appels saturés, bruit du post-it, no-shows).
  - Vous avez défini les règles métier (retard toléré de 15 min, seuil de blocage à 3 absences, plage tampon à 12h00, réattribution FIFO).
  - Vous avez décidé du découpage en **3 processus** avec la méthode du cours (SIPOC, IGOE, Token/Arity) et **modélisé / corrigé** l'As-Is et le To-Be.
  - Vous avez **importé, configuré le BDM, mappé les acteurs, écrit les conditions et testé** les workflows vous-mêmes dans **Bonita Studio & Bonita Portal**, et suivi les tâches dans **Trello / Jira**.
- **L'IA a servi uniquement d'assistant technique :**
  - Aide à générer la structure XML standard `.bpmn` importable dans Bizagi/Bonita et le schéma `bom.xml`.
  - Aide à formuler les conditions Groovy des passerelles Bonita et relire la cohérence avec le cours.

### Tableau pratique : Quoi dire vs Quoi ne jamais dire
| ❌ À ne JAMAIS dire (à l'oral ou dans le rapport) | ✅ Ce qu'il faut dire à la place |
| :--- | :--- |
| *« On a demandé à l'IA de faire le projet / les schémas BPMN. »* | *« Nous avons conçu les processus As-Is et To-Be avec les méthodes du cours (SIPOC, Token/Arity), puis utilisé un assistant IA pour structurer le XML BPMN 2.0 et le BDM, avant de tout importer et tester manuellement dans Bizagi et Bonita. »* |
| *« Je ne sais pas comment marche ce symbole, c'est l'IA qui l'a mis. »* | *« Ce losange avec un pentagone est une Event-Based Gateway : il attend le premier événement entre confirmation, annulation ou expiration du timer 12h. »* |
| *« L'IA a choisi les outils du projet. »* | *« Nous avons choisi les outils recommandés dans le module : Bizagi Modeler pour la cartographie As-Is/To-Be, Bonita Studio & Portal pour l'exécution et les tests de workflows, et Trello/Jira pour le pilotage Kanban. »* |

> **Dernier conseil avant de filmer :** relisez une fois les 3 phrases qui résument P1, P2, P3 (Section 1 ci-dessus) et testez une répétition chronométrée à trois. Si chacun comprend *pourquoi* chaque boîte existe dans son schéma, personne ne pourra douter que vous maîtrisez votre projet !
