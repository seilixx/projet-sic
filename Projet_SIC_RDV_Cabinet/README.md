# Mini-Projet SIC (2026–2027) — Gestion des Rendez-vous en Cabinet Médical

**Thème retenu :** Système de réservation et de suivi de rendez-vous médicaux — Étude de cas *Cabinet Médical « El-Amel »*  
**Approche :** Cartographie **As-Is / To-Be** (BPMN 2.0) sous **Bizagi Modeler**, exécution et tests des workflows sous **Bonita Studio & Bonita User Application (Portal)**, et suivi agile sous **Trello / Jira**.  
**Méthodologie appliquée :** Cours de **Pr. Latifa Mahdaoui** (USTHB, Master 2 IL — Chapitres I, II, IV et Guide BPMN 2.0).

---

## Contenu des 3 Livrables

### 1. `Livrable_1_Rapport/`
- `Rapport_MiniProjet_SIC_RDV_Cabinet.pdf` (**8 pages**, prêt à déposer — conforme *5 à 10 pages maximum*)
- `Rapport_MiniProjet_SIC_RDV_Cabinet.docx` (**version Word éditable** pour personnaliser vos noms/matricules)
- `src/rapport.html` et `src/build_rapport.py` (pour régénérer PDF/DOCX)

### 2. `Livrable_2_Presentation/`
- `Presentation_SIC_RDV_Cabinet.pdf` (**6 slides 16:9** prêtes pour le partage d'écran)
- `Presentation_SIC_RDV_Cabinet.pptx` (**PowerPoint éditable**)
- `Script_Video_3_Personnes.md` & `Script_Video_3_Personnes.pdf` (**script minuté de 5 min 30 s** découpé en **3 parties / 3 intervenants**, démo 100 % dans **Bonita Studio/Portal** et **Trello/Jira**)

### 3. `Livrable_3_Produit_BPMS/`
- **`schemas_bpmn/`** : Modèles **As-Is** (`00_...`) et **To-Be** (`01_...`, `02_...`, `03_...`) au format `.bpmn` (standard OMG BPMN 2.0 XML importable dans **Bizagi Modeler** et **Bonita Studio**), `.svg` et `.png`.
- **`guide_bonita/`** :
  - `GUIDE_BONITA_WORKFLOW_ET_TESTS.md` / `.pdf` : Procédure pas-à-pas pour configurer le BDM (`DemandeRDV`), les acteurs ACME, les expressions Groovy et exécuter les 5 tests dans **Bonita Portal**.
  - `bom.xml` : Modèle de données métier prêt à coller dans Bonita Studio.
  - `bonita_studio_p3.png` & `bonita_portal_test.png` : Captures de validation et d'exécution réelle sous Bonita.
- **`gestion_projet/`** :
  - `tableau_taches_kanban.csv` : Export CSV importable directement dans **Trello / Jira**.
  - `suivi_projet_kanban.html` / `.png` : Tableau Kanban visuel des 10 tâches réparties sur les 3 membres.

### Guide complémentaire (pour l'équipe)
- `GUIDE_COMPREHENSION_VIDEO_ET_DEPOT.md` / `.pdf` : Explication accessible à tous du module et du projet, déroulé exact de la vidéo dans Bonita & Trello/Jira, checklist Drive/Classroom et posture honnête sur l'usage de l'IA.
