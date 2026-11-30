# Script de Présentation Vidéo (Recorded Video) — 3 Personnes / 3 Parties

> Durée totale cible : 5 min 30 sec (respecte strictement la limite « 5 à 6 minutes max » du cahier des charges, avec 6 slides).
> Outils visibles à l'écran : Presentation_SIC_RDV_Cabinet.pdf (Slides), Bonita Studio + Bonita User Application (Portal), et votre tableau Trello / Jira.

---

## PARTIE 1 — AITYOUNES Abdelmalek : Contexte, Cadrage SI & Critique « As-Is » (0:00 → 1:50)

### [SLIDE 1 — 0:00 à 0:45] Introduction & Problématique terrain
> Action écran : Afficher la Slide 1. Ton naturel et posé.

Bonjour à toutes et à tous, bonjour Madame Mahdaoui. Nous sommes le trinôme du groupe 2 composé d'Abdelmalek, Mohamed Ilies et Yacine Red, et nous allons vous présenter notre mini-projet SIC portant sur la cartographie As-Is / To-Be en BPMN 2.0 et l'implémentation sous Bonita BPMS d'un système de gestion des rendez-vous médicaux, appliqué au Cabinet Médical El-Amel (deux médecins et une secrétaire).

Pourquoi ce thème ? Parce que dans beaucoup de cabinets de proximité, la prise de rendez-vous repose encore sur le téléphone et un cahier papier. Entre 8h et 10h, le standard est saturé, une note provisoire sur post-it crée du bruit informationnel et des doublons, et environ 20 % des créneaux sont perdus par des absences non prévenues.

### [SLIDE 2 — 0:45 à 1:50] Méthode du cours, Critique « As-Is » & Découpage
> Action écran : Passer à la Slide 2. Pointer le schéma As-Is puis la grille Token/Arity.

En suivant la méthode du cours, nous avons distingué le Système d'Information réel du Système Informatique, puis posé le découpage systémique du cabinet : Système Opérant (secrétaire et médecins), Système de Pilotage (règles et indicateurs SIAD) et SI reliant Front Office et Back Office dans une logique horizontale.

À gauche, notre cartographie « As-Is » modélisée sous Bizagi Modeler met en lumière l'absence de boucle de rappel J-1, l'absence de liste d'attente structurée et le travail en silos.

Avant de passer au « To-Be », nous avons délimité le périmètre avec SIPOC et IGOE — tolérance de retard de 15 minutes, seuil de 3 absences, délai de 12 heures à J-1 — puis appliqué l'analyse des jetons et l'analyse d'arité. Les ruptures de multiplicité 1:Many nous ont conduits à structurer le système en exactement trois processus cibles, respectant la contrainte du sujet. Je passe la parole à Mohamed Ilies.

---

## PARTIE 2 — CHARANE Mohamed Ilies : Cartographie « To-Be » en BPMN 2.0 (1:50 → 3:40)

### [SLIDE 3 — 1:50 à 2:55] Processus Cibles P1 & P2
> Action écran : Passer à la Slide 3. Suivre du curseur les deux schémas de gauche à droite.

Merci Abdelmalek. Voici nos deux premiers processus cibles modélisés en BPMN 2.0. Le Processus 1 gère la prise et la confirmation de rendez-vous. À réception de la demande, une Business Rule Task vérifie la disponibilité dans le BDM, le caractère urgent et le statut du patient. Dans le cas nominal, le créneau est réservé et confirmé. S'il est complet, le patient rejoint une liste d'attente FIFO. En revanche, en cas d'urgence ou de patient bloqué après trois absences, la décision devient non programmable : le flux bascule vers la secrétaire qui tranche humainement (insertion sur plage tampon ou réorientation).

À droite, le Processus 2 démarre par un Timer Start Event chaque veille à 9h00, envoie un rappel, puis attend la réponse sur une Event-Based Gateway à trois branches exclusives : confirmation ; annulation ou report libérant aussitôt la place pour le premier patient en liste d'attente ; ou expiration du délai de 12 heures déclenchant une relance téléphonique par la secrétaire.

### [SLIDE 4 — 2:55 à 3:40] Processus Cible P3 (Accueil Jour J, Consultation & SIAD)
> Action écran : Passer à la Slide 4. Montrer les trois lanes dans Bonita / BPMN.

Enfin, le Processus 3 orchestre la journée de consultation dans une logique horizontale. À l'accueil, la secrétaire vérifie l'arrivée du patient sous 15 minutes. S'il est absent, le système enregistre le No-Show, met à jour son compteur et clôture via un Terminate End Event. S'il est présent, le médecin consulte, saisit sa synthèse et peut pré-planifier un contrôle (rappelant P1). Enfin, une passerelle parallèle AND exécute simultanément l'envoi du récapitulatif patient et la mise à jour des indicateurs vers le SIAD. Je laisse la parole à Yacine Red pour la démonstration dans Bonita et Trello.

---

## PARTIE 3 — SADEDDINE Yacine Red : Démo Bonita Studio/Portal & Suivi Trello (3:40 → 5:30)

### [SLIDE 5 — 3:40 à 4:10] Les étapes de mise en œuvre dans Bonita Studio
> Action écran : Passer à la Slide 5.

Merci Mohamed Ilies. Pour rendre ces modèles BPMN exécutables et les tester, nous avons utilisé Bonita Studio et Bonita User Application en suivant les quatre étapes du cours : importation des diagrammes BPMN 2.0, création et déploiement du Business Data Model DemandeRDV, mappage des acteurs ACME sur les Lanes avec les conditions Groovy sur les passerelles XOR, puis exécution des scénarios dans Bonita Portal.

### [SLIDE 6 + DÉMO LIVE BONITA & TRELLO/JIRA — 4:10 à 5:30] Démonstration en direct & Conclusion
> Action écran : Montrer brièvement la Slide 6 (10 s), puis basculer sur Bonita Studio, Bonita User Application (Portal) et enfin votre tableau Trello / Jira.

Passons maintenant à la démonstration directe dans nos outils :

1. Dans Bonita Studio, voici notre processus importé et validé sans aucune erreur dans le panneau Problems, notre modèle de données métier DemandeRDV déployé dans le BDM, le mappage des acteurs sur Walter Bates pour les tests, et les expressions Groovy configurées sur les passerelles.
2. En cliquant sur Run, nous arrivons dans Bonita User Application. Je démarre un cas, puis dans Task list je prends la tâche « Enregistrer arrivée & orienter salle d'attente » et je clique sur Execute. En rafraîchissant, la tâche suivante du médecin « Saisir synthèse & clôturer acte » apparaît aussitôt ; une fois exécutée, la passerelle parallèle clôture automatiquement le cas, que l'on retrouve terminé dans Cases / Archived.
3. Enfin, voici notre tableau de gestion de projet sous Trello / Jira où les dix tâches réparties sur nos quatre phases ont été suivies entre nous trois.

En conclusion, cette démarche As-Is vers To-Be sous Bizagi, Bonita et Trello/Jira nous a permis de passer d'un processus papier sujet au bruit vers trois workflows rigoureux et testés, tout en documentant de façon transparente nos appuis techniques IA dans la section 8 du rapport. Merci à tous pour votre attention !
