# Guide Pratique : Importer, Configurer et Tester les 3 Workflows dans Bonita Studio

Ce guide vous permet d'importer les schémas `.bpmn` du dossier `schemas_bpmn/`, de les configurer rapidement dans **Bonita Studio** (BDM, acteurs, formulaires, expressions Groovy sur les passerelles) et d'exécuter les **scénarios de test dans Bonita Portal**.

---

## Étape 1 — Importer les schémas BPMN 2.0 dans Bonita Studio

1. Ouvrez **Bonita Studio** → créez un nouveau projet (ex. `CabinetMedical_ElAmel`).
2. Menu **Fichier → Importer → BPMN 2.0...** (*File → Import → BPMN 2.0...*).
3. Importez successivement les 3 processus cibles depuis `Livrable_3_Produit_BPMS/schemas_bpmn/` :
   - `01_To_Be_Prise_Confirmation_RDV.bpmn` (**P1**)
   - `02_To_Be_Rappel_Annulation_Report_RDV.bpmn` (**P2**)
   - `03_To_Be_Accueil_Consultation_Cloture.bpmn` (**P3**)
4. *(Astuce Bonita)* : Dans chaque diagramme, cliquez sur le Pool **Cabinet Médical (BPMS)** et vérifiez dans l'onglet **Général → Pool** que le nom est propre (`P1_Prise_RDV`, `P2_Rappel_Annulation`, `P3_Accueil_Consultation`).

---

## Étape 2 — Définir le BDM (Business Data Model)

Dans l'explorateur Bonita : **Données métier (BDM) → Définir...**, créez l'objet métier **`DemandeRDV`** avec les attributs suivants :

| Attribut | Type Bonita | Description |
| :--- | :--- | :--- |
| `codeRdv` | `String` | Code unique (ex. `RDV-2026-001`) |
| `nomPatient` | `String` | Nom complet du patient |
| `telephone` | `String` | Numéro de téléphone |
| `medecin` | `String` | `Dr. Karim Benali` ou `Dr. Nadia Mansouri` |
| `dateRdv` | `String` | Date souhaitée (`YYYY-MM-DD`) |
| `heureRdv` | `String` | Créneau horaire (`09:00`, `10:00`, etc.) |
| `motif` | `String` | Motif de consultation |
| `estUrgent` | `Boolean` | Cas urgent déclaré par le patient |
| `patientBloque` | `Boolean` | `true` si ≥ 3 absences non justifiées |
| `creneauLibre` | `Boolean` | Disponibilité constatée |
| `exceptionValidee` | `Boolean` | Décision humaine de la secrétaire |
| `reponsePatientJ1` | `String` | `CONFIRME` ou `ANNULE` |
| `listeAttenteNonVide` | `Boolean` | Présence d'un patient en liste FIFO |
| `patientJoignable` | `Boolean` | Résultat relance téléphonique secrétaire |
| `patientPresent` | `Boolean` | Arrivé sous 15 min le jour J |
| `rdvControle` | `Boolean` | Suivi demandé par le médecin |
| `syntheseMedicale` | `Text` | Compte-rendu de consultation |
| `statut` | `String` | `CONFIRME`, `EN_ATTENTE`, `ANNULE`, `NO_SHOW`, `CLOTURE` |

Déployez le BDM (**Déployer** dans la barre d'outils BDM).

---

## Étape 3 — Configurer les Acteurs (Organization ACME / Cabinet)

Dans **Organisation → Définir**, ou utilisez l'organisation par défaut ACME pour vos tests en mappant les Lanes :

| Lane BPMN | Acteur Bonita | Utilisateur de test (Bonita Portal) |
| :--- | :--- | :--- |
| `Patient` | `PatientActor` | `walter.bates` (ou compte `patient.test`) |
| `Système BPMS / Workflow` | *(Tâches automatiques)* | Exécutées automatiquement par le moteur |
| `Secrétaire Médicale` | `SecretaireActor` | `helen.kelly` (ou compte `secretaire`) |
| `Médecin` | `MedecinActor` | `william.jobs` (ou compte `medecin`) |

*(Pour aller vite en TP : vous pouvez définir votre utilisateur de test comme **Initiateur** et lui assigner tous les acteurs dans **Configurer → Mappage d'acteurs** afin de tout tester sans vous déconnecter/reconnecter à chaque étape !)*

---

## Étape 4 — Conditions Groovy sur les Passerelles (Gateways)

Dans chaque passerelle, cliquez sur la flèche sortante → **Général → Condition** → sélectionnez **Expression (Groovy)** :

### Processus P1 (`01_To_Be_Prise_Confirmation_RDV`)
- **Passerelle `Créneau disponible ?` :**
  - Vers `Évaluer demande urgente ou exception` (**Urgence / Bloqué**) :
    ```groovy
    return demandeRDV.estUrgent || demandeRDV.patientBloque
    ```
  - Vers `Réserver créneau atomiquement` (**Libre**) :
    ```groovy
    return !demandeRDV.estUrgent && !demandeRDV.patientBloque && demandeRDV.creneauLibre
    ```
  - Vers `Inscrire en liste d'attente FIFO` (**Complet**) : cocher **Flux par défaut (Default flow)**.

- **Passerelle `Exception OK ?` :**
  - Vers `Insérer sur plage tampon` (**Oui**) : `return demandeRDV.exceptionValidee`
  - Vers `Proposer réorientation` (**Non**) : cocher **Flux par défaut**.

### Processus P2 (`02_To_Be_Rappel_Annulation_Report_RDV`)
- **Passerelle basée sur événements (`Attente réponse`) :**
  - Sur l'événement Timer `Délai 12h expiré`, pour **tester rapidement dans Bonita Portal**, réglez la durée sur **15 secondes** (`15000 ms` ou `PT15S`) au lieu de 12h !
  - Sur `Confirmation reçue` et `Annulation / Report`, utilisez des **Message Catch Events** (ou remplacez temporairement pour un test mono-utilisateur par un formulaire de choix `reponsePatientJ1` + Timer limite sur tâche humaine).
- **Passerelle `Liste d'attente ?` :**
  - Vers `Proposer créneau au 1er en attente` (**Oui**) : `return demandeRDV.listeAttenteNonVide`
  - Vers `Créneau remis libre` (**Non**) : cocher **Flux par défaut**.
- **Passerelle `Confirme ?` (suite relance secrétaire) :**
  - Vers `RDV maintenu` (**Oui**) : `return demandeRDV.patientJoignable`
  - Vers `Libérer créneau` (**Non / Injoignable**) : cocher **Flux par défaut**.

### Processus P3 (`03_To_Be_Accueil_Consultation_Cloture`)
- **Passerelle `Patient arrivé (<15min) ?` :**
  - Vers `Enregistrer arrivée` (**Présent**) : `return demandeRDV.patientPresent`
  - Vers `Marquer No-Show` (**Absent >15min**) : cocher **Flux par défaut**.
- **Passerelle `RDV contrôle ?` :**
  - Vers `Pré-planifier RDV de suivi` (**Oui**) : `return demandeRDV.rdvControle`
  - Vers `Clôture parallèle` (**Non**) : cocher **Flux par défaut**.
- **Passerelles `Clôture parallèle` (AND) :** aucune condition à saisir (toutes les branches partent et convergent en parallèle).

---

## Étape 5 — Plan de Test des Workflows dans Bonita Portal (Exécuter → Tester)

Cliquez sur **Exécuter (Run)** dans Bonita Studio pour ouvrir le **Bonita Portal** et déroulez ces 5 cas de test :

| N° | Processus | Jeu d'essai à saisir | Chemin & Résultat attendu dans Bonita |
| :--- | :--- | :--- | :--- |
| **T1** | **P1** | `estUrgent = false`, `patientBloque = false`, `creneauLibre = true` | Passe directement par `Réserver créneau` → `Envoyer confirmation` → Fin `RDV confirmé`. |
| **T2** | **P1** | `estUrgent = false`, `patientBloque = false`, `creneauLibre = false` | Passe par `Inscrire en liste d'attente FIFO` → Fin `En attente`. |
| **T3** | **P1** | `estUrgent = true` (ou `patientBloque = true`) | Une **tâche humaine** apparaît dans la corbeille de la **Secrétaire** (`Évaluer demande`). Si `exceptionValidee = true` → insertion plage tampon + confirmation. |
| **T4** | **P2** | Timer réglé à `15 sec` pour test, aucune réponse envoyée | Au bout de 15s, le Timer expire et crée la tâche `Relancer patient par téléphone` pour la Secrétaire. Si `patientJoignable = false` et `listeAttenteNonVide = true` → `Proposer créneau au 1er en attente`. |
| **T5** | **P3** | Cas A : `patientPresent = false` ; Cas B : `patientPresent = true`, `rdvControle = true` | Cas A : `Marquer No-Show` → **Terminate End Event** immédiat. Cas B : Tâche Médecin → `Pré-planifier RDV` → **Parallel Gateway** exécute simultanément `Calculer KPIs SIAD` et `Envoyer récapitulatif`. |

---

## Note sur la démonstration dans Bonita Studio & Bonita Portal
- Dans **Bonita Studio**, vous importez les diagrammes As-Is/To-Be, câblez le BDM (`DemandeRDV`), les acteurs ACME, les expressions Groovy et les timers.
- Dans **Bonita User Application (Portal)**, vous exécutez et démontrez en direct les tâches humaines (`Take` / `Execute`), le routage des passerelles et la clôture des cas (`Done tasks` / `Cases`).
