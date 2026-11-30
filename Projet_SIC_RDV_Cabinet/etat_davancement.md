# État d'Avancement & Checklist Complète — Mini-Projet SIC (2026–2027)

**Projet :** Cartographie As-Is / To-Be (BPMN 2.0) et mise en œuvre sous **Bonita BPMS** — *Cabinet Médical « El-Amel »*  
**Dépôt GitHub :** `https://github.com/seilixx/projet-sic.git`  
**Date limite de remise :** **28 Novembre 2026 avant 23h59** (devoir Classroom avec lien Google Drive)

---

## 1. Méthode du Cours & Cadrage SI (Pr. Latifa Mahdaoui)

- [x] Choix du thème : *Système de réservation de RDV médicaux* (*Cabinet Médical « El-Amel »*)
- [x] Découpage systémique : **SP** (Pilotage), **SOP** (Secrétaire & Médecins), **SI / SIA / SAI** et **SIAD**
- [x] Distinction **décisions programmables** (disponibilité créneau, rappel J-1, compteur absences) vs **non programmables** (urgence médicale, réintégration d'un patient suspendu après 3 absences)
- [x] Analyse des dimensions du SI : `SI ≠ SIQ`, élimination du *bruit informationnel* (post-it/doublons), pertinence temporelle, séparation *Front Office / Back Office*, passage à la logique horizontale (*3C* et *Cocktail Groupware*)
- [x] Cadrage préalable des processus : **SIPOC**, **IGOE** et **Process Scoping**
- [x] Décomposition justifiée par **Token Analysis** et **Arity Analysis** → convergence vers **exactement 3 processus cibles** (respecte la limite $\le 3$)

---

## 2. Modélisation BPMN 2.0 (As-Is & To-Be)

- [x] Cartographie **As-Is** modélisée (`schemas_bpmn/00_As_Is_Gestion_RDV_Papier.bpmn` / `.svg` / `.png`) + critique structurée
- [x] **Processus Cible 1 (To-Be)** : Prise et Confirmation de Rendez-vous (`01_To_Be_Prise_Confirmation_RDV.bpmn` / `.svg` / `.png`)
- [x] **Processus Cible 2 (To-Be)** : Rappel J-1, *Event-Based Gateway*, Annulation/Report & Réattribution FIFO (`02_To_Be_Rappel_Annulation_Report_RDV.bpmn` / `.svg` / `.png`)
- [x] **Processus Cible 3 (To-Be)** : Accueil Jour J, Gestion *No-Show*, Consultation, Clôture parallèle & SIAD (`03_To_Be_Accueil_Consultation_Cloture.bpmn` / `.svg` / `.png`)
- [x] Cartographie globale simple d'articulation des 3 processus (`schemas_bpmn/00_Cartographie_Globale_3_Processus.png` / `.svg`)
- [x] Validation de conformité des symboles par rapport à `BPMN2-SymbolsSummary.pdf` et vérification de l'intégrité XML (`.bpmn`)
- [x] Importation et validation visuelle dans **Bizagi Modeler** (`schemas_bpmn/bizagi_p1.png`)
- [ ] *(Optionnel)* Sauvegarder les diagrammes au format natif `.bpm` dans **Bizagi Modeler** si vous souhaitez joindre aussi les `.bpm`

---

## 3. Workflows Exécutables & Tests dans Bonita (Studio & Portal)

### Ce que nous avons déjà fait et exécuté ensemble
- [x] Importation des 4 fichiers `.bpmn` dans **Bonita Studio** (`00_...proc` à `03_...proc`) avec `0 items` dans *Problems*
- [x] Création et déploiement du **Business Data Model (BDM)** : objet `DemandeRDV` (`guide_bonita/bom.xml`)
- [x] Configuration de l'organisation et **Actor mapping** (association de l'utilisateur de test `walter.bates`)
- [x] Configuration de **P3 (`Process_Pool_Cabinet_P3`)** : variable métier `demandeRDV`, flux par défaut + conditions Groovy sur les passerelles XOR, correction de la *Send Task* (`0` erreur dans *Validation status*)
- [x] Exécution complète de **P3** dans **Bonita User Application (Portal)** sur `localhost:8080` : 3 tâches terminées (`Done tasks : 3/3` — `bonita_done_tasks.png`)

### Ce qu'il vous reste à exécuter dans Bonita avant la vidéo & le dépôt
- [ ] *(Optionnel)* Tester la branche **No-Show** de P3 (`patientPresent = false`)
- [ ] Configurer les acteurs, la variable `demandeRDV` et les conditions Groovy sur **P1 (`01_To_Be_Prise_Confirmation_RDV`)** puis tester dans Bonita Portal (cas libre, liste d'attente, escalade urgence/bloqué)
- [ ] Configurer les acteurs, la variable `demandeRDV`, les conditions Groovy et le timer de test (`15s`) sur **P2 (`02_To_Be_Rappel_Annulation_Report_RDV`)** puis tester dans Bonita Portal
- [ ] Exporter le projet Bonita depuis Bonita Studio (**Export → BOS archive...** → fichier `.bos`) pour l'inclure dans le Livrable 3 sur Google Drive

---

## 4. Gestion du Mini-Projet (Trello)

- [x] Découpage du projet en 10 tâches sur 4 phases réparties entre 3 membres (`gestion_projet/tableau_taches_kanban.csv`)
- [x] Création du vrai tableau Kanban sous **Trello** (`Mini-Projet-SIC`) avec les 10 cartes `[SIC-01]` à `[SIC-10]` assignées aux membres et marquées terminées (`trello_kanban.jpg` & `trello_tableau.jpg`, intégrées dans le rapport)
- [ ] Garder le tableau Trello ouvert dans un onglet pour la fin de la démonstration vidéo

---

## 5. Livrables 1 & 2 (Rapport, Slides & Vidéo)

### Livrable 1 : Rapport (`Livrable_1_Rapport/`)
- [x] Rapport complet rédigé et mis en page en **8 pages** (`Rapport_MiniProjet_SIC_RDV_Cabinet.pdf` & `.docx` éditable), incluant As-Is/To-Be, méthode du cours, captures Bonita Studio/Portal et **Section 8 (Usage des outils IA)**
- [ ] Remplacer `[Nom & Prénom Membre 1/2/3 — Matricule]` par vos vrais noms et matricules dans le `.docx` (ou dans `src/build_rapport.py` puis relancer) et exporter le PDF final (vérifier qu'il reste entre **5 et 10 pages**)

### Livrable 2 : Présentation & Vidéo (`Livrable_2_Presentation/`)
- [x] Support de **6 slides** généré (`Presentation_SIC_RDV_Cabinet.pdf` & `.pptx` éditable)
- [x] **Script vidéo minuté (5 min 30 s)** pour **3 personnes / 3 parties** rédigé (`Script_Video_3_Personnes.md` & `.pdf`)
- [x] Guide simplifié pour toute l'équipe généré (`GUIDE_COMPREHENSION_VIDEO_ET_DEPOT.md` & `.pdf`)
- [ ] Ajouter vos 3 vrais noms sur la **Slide 1** du `.pptx` / PDF
- [ ] Répéter puis enregistrer la **vidéo (5 à 6 minutes max)** avec les 3 intervenants et la démo live dans **Bonita Studio / Portal** + **Trello / Jira**

---

## 6. Dépôt & Sauvegarde

- [x] Sauvegarde complète sur GitHub (`https://github.com/seilixx/projet-sic.git`, branche `main`)
- [ ] Rassembler dans un dossier **Google Drive** propre :
  1. `Rapport_MiniProjet_SIC_RDV_Cabinet.pdf`
  2. `Presentation_SIC_RDV_Cabinet.pdf` (ou `.pptx`) + votre vidéo `.mp4`
  3. Le dossier `Livrable_3_Produit_BPMS/` (schémas `.bpmn`/`.png`, archive `.bos` exportée de Bonita, `bom.xml`, export Trello/Jira)
- [ ] Activer le partage Drive (*« Tous les utilisateurs disposant du lien peuvent consulter »*) et remettre le lien sur **Classroom** avant le **28 Novembre 2026 à 23h59** *(en cas de blocage uniquement : `latifa.mahdaoui@usthb.edu.dz`)*
