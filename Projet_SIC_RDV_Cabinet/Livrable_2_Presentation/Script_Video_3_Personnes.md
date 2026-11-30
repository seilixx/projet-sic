# Script Vidéo Simple & Rapide — 3 Personnes (1 min 30 – 2 min chacun)

> Durée totale : ~5 min (respecte la limite 5 à 6 min max).
> Astuce : lisez calmement (1 phrase = 1 idée) pendant le défilement des slides.

---

## PARTIE 1 — AITYOUNES Abdelmalek (0:00 → 1:40 · ~1 min 40)

### [SLIDE 1 — ~30 sec] Intro & Problème terrain
> Écran : Slide 1

Bonjour Madame Mahdaoui, bonjour à tous. Nous sommes le trinôme du groupe 2 : Abdelmalek, Mohamed Ilies et Yacine Red.

Nous présentons notre mini-projet SIC sur la gestion des rendez-vous médicaux, appliqué au Cabinet Médical « El-Amel » (2 médecins et 1 secrétaire).

Aujourd'hui, tout se fait par téléphone et registre papier. Résultat : standard bloqué le matin, erreurs et doublons sur post-it — ce qu'on appelle du bruit dans le cours — et environ 20 % de créneaux perdus quand un patient ne vient pas sans prévenir.

### [SLIDE 2 — ~1 min 10] Méthode du cours, As-Is & Découpage
> Écran : Slide 2 (pointer le schéma As-Is puis le bloc Token/Arity)

Avec la méthode du cours, nous avons séparé le Système Opérant (secrétaire, médecins), le Système de Pilotage (règles et indicateurs) et le Système d'Information pour passer à une logique horizontale Front Office / Back Office.

Le modèle As-Is sous Bizagi montre deux gros défauts : aucun rappel à J-1 et aucune liste d'attente.

Nous avons donc posé nos règles via SIPOC et IGOE : tolérance de 15 minutes de retard, blocage au bout de 3 absences et délai de 12h la veille. Ensuite, l'analyse Token et Arity nous a permis de découper proprement en 3 processus cibles : la demande, le rappel J-1 et la consultation jour J.

Je passe la parole à Mohamed Ilies.

---

## PARTIE 2 — CHARANE Mohamed Ilies (1:40 → 3:20 · ~1 min 40)

### [SLIDE 3 — ~55 sec] Processus Cibles P1 & P2
> Écran : Slide 3 (suivre P1 à gauche, puis P2 à droite)

Merci Abdelmalek. Voici nos deux premiers processus modélisés en BPMN 2.0.

Dans P1 (Prise de RDV), dès qu'une demande arrive, une règle automatique vérifie le créneau, l'urgence et si le patient est bloqué :
- Cas normal : le créneau est réservé et confirmé avec un code RDV.
- Créneau complet : le patient entre en liste d'attente FIFO.
- Urgence ou patient bloqué : décision humaine non programmable, donc envoyée à la secrétaire.

À droite, P2 (Rappel J-1) démarre automatiquement la veille à 9h00, envoie un rappel et attend sur une Event-Based Gateway trois cas :
- Le patient confirme.
- Il annule, et la place est aussitôt proposée au 1er en liste d'attente.
- Passé 12h sans réponse, la secrétaire le relance par téléphone.

### [SLIDE 4 — ~45 sec] Processus Cible P3 (Jour J & SIAD)
> Écran : Slide 4

Enfin, P3 gère le jour de la consultation. À l'accueil, la secrétaire vérifie l'arrivée sous 15 minutes :
- S'il est absent, le système compte un No-Show et ferme le dossier (Terminate).
- S'il est présent, le médecin consulte, saisit sa synthèse et peut planifier un contrôle (en rappelant P1).
- À la fin, une passerelle parallèle AND envoie le récapitulatif au patient et met à jour les statistiques du cabinet dans le SIAD.

Je laisse la parole à Yacine Red pour la démo Bonita et Trello.

---

## PARTIE 3 — SADEDDINE Yacine Red (3:20 → 5:10 · ~1 min 50)

### [SLIDE 5 — ~25 sec] Mise en œuvre Bonita BPMS
> Écran : Slide 5

Merci Mohamed Ilies. Pour exécuter ces schémas, nous avons choisi Bonita Studio et Bonita Portal en suivant 4 étapes : import des diagrammes BPMN, création du modèle de données DemandeRDV dans le BDM, mappage des acteurs ACME avec les conditions Groovy, puis tests dans le portail.

### [DÉMO LIVE — ~1 min 10] Bonita Studio, Portal & Trello
> Écran : basculer sur Bonita Studio → Bonita Portal → Trello

Je vous montre rapidement nos outils en direct :
- Dans Bonita Studio : voici le diagramme validé avec 0 erreur dans Validation status, notre BDM DemandeRDV, les acteurs configurés sur walter.bates et les expressions Groovy sur les passerelles.
- Dans Bonita User Application (Portal) : quand on lance un cas, les tâches humaines arrivent dans To do. On clique Take, puis Execute, et une fois le parcours terminé on retrouve nos 5 tâches accomplies (Done tasks 5/5) ainsi que le cas clôturé dans Archived cases.
- Sous Trello : voici notre tableau Kanban réel avec les 10 tâches réparties sur les 4 phases et validées par notre équipe.

### [SLIDE 6 — ~15 sec] Conclusion
> Écran : Slide 6

En conclusion, ce projet nous a permis de transformer une gestion papier lente en 3 workflows BPMN exécutables et traçables sous Bonita, tout en documentant nos appuis IA dans la section 8 du rapport. Merci pour votre attention !
