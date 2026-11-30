# -*- coding: utf-8 -*-
"""
Générateur du Livrable 1 : Rapport du Mini-Projet SIC (2026-2027)
100% centré sur As-Is / To-Be, Bizagi Modeler, Bonita Studio / Portal et Trello/Jira.
Produit :
  - Livrable_1_Rapport/Rapport_MiniProjet_SIC_RDV_Cabinet.pdf  (8 pages A4)
  - Livrable_1_Rapport/Rapport_MiniProjet_SIC_RDV_Cabinet.docx (document Word éditable)
"""

import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from xml.sax.saxutils import escape as xml_esc

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
RAPPORT_DIR = os.path.dirname(SRC_DIR)
ROOT_PROJ = os.path.dirname(RAPPORT_DIR)
SCHEMAS_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "schemas_bpmn")
BONITA_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "guide_bonita")
GEST_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "gestion_projet")


def path_uri(p: str) -> str:
    return "file:///" + p.replace("\\", "/")


def build_html() -> str:
    img_asis = path_uri(os.path.join(SCHEMAS_DIR, "00_As_Is_Gestion_RDV_Papier.png"))
    img_glob = path_uri(os.path.join(SCHEMAS_DIR, "00_Cartographie_Globale_3_Processus.png"))
    img_bizagi = path_uri(os.path.join(SCHEMAS_DIR, "bizagi_p1.png"))
    img_p1 = path_uri(os.path.join(SCHEMAS_DIR, "01_To_Be_Prise_Confirmation_RDV.png"))
    img_p2 = path_uri(os.path.join(SCHEMAS_DIR, "02_To_Be_Rappel_Annulation_Report_RDV.png"))
    img_p3 = path_uri(os.path.join(SCHEMAS_DIR, "03_To_Be_Accueil_Consultation_Cloture.png"))
    img_bonita_studio = path_uri(os.path.join(BONITA_DIR, "bonita_studio_p3.png"))
    img_bonita_done = path_uri(os.path.join(BONITA_DIR, "bonita_done_tasks.png"))
    img_trello_board = path_uri(os.path.join(GEST_DIR, "trello_kanban.jpg"))
    img_trello_table = path_uri(os.path.join(GEST_DIR, "trello_tableau.png"))

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Rapport Mini-Projet SIC — Gestion des Rendez-vous en Cabinet Médical</title>
<style>
  @page {{
    size: A4;
    margin: 16mm 15mm 17mm 15mm;
    @bottom-right {{
      content: "Page " counter(page) " / " counter(pages);
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 8.5pt;
      color: #64748b;
    }}
    @bottom-left {{
      content: "USTHB · Master 2 IL · Module SIC (2026-2027)";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 8.5pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    @bottom-right {{ content: none; }}
    @bottom-left {{ content: none; }}
  }}
  body {{
    font-family: "Segoe UI", Calibri, Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.44;
    color: #1e293b;
    margin: 0;
  }}
  .cover {{
    border: 1.5px solid #cbd5e1;
    border-top: 6px solid #0f52ba;
    border-radius: 6px;
    padding: 26px 28px;
    background: #ffffff;
    margin-bottom: 14px;
    page-break-after: always;
  }}
  .univ {{ font-size: 10pt; font-weight: 700; color: #0f52ba; text-transform: uppercase; letter-spacing: 0.04em; }}
  .fac {{ font-size: 9.2pt; color: #475569; margin-bottom: 24px; }}
  .cover-tag {{
    display: inline-block; background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe;
    padding: 4px 12px; border-radius: 999px; font-size: 8.8pt; font-weight: 700; margin-bottom: 12px;
  }}
  .cover h1 {{ font-size: 20pt; color: #0f172a; margin: 4px 0 10px; line-height: 1.22; }}
  .cover .lead {{ font-size: 10.8pt; color: #334155; margin-bottom: 24px; }}
  .meta-box {{
    background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 14px 18px; margin-bottom: 18px;
  }}
  .meta-box h3 {{ margin: 0 0 8px; font-size: 9.6pt; color: #0f52ba; text-transform: uppercase; }}
  .meta-table {{ width: 100%; border-collapse: collapse; font-size: 9.3pt; }}
  .meta-table td {{ padding: 4px 6px; border-bottom: 1px solid #e2e8f0; }}
  .meta-table tr:last-child td {{ border-bottom: none; }}
  .toc {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 12px 18px; }}
  .toc h3 {{ margin: 0 0 6px; font-size: 9.8pt; color: #0f172a; }}
  .toc ol {{ margin: 0; padding-left: 18px; font-size: 9.2pt; columns: 2; column-gap: 24px; }}
  .toc li {{ margin-bottom: 3px; }}

  h2 {{
    font-size: 12.2pt; color: #0f52ba; border-bottom: 1.5px solid #cbd5e1;
    padding-bottom: 3px; margin: 14px 0 8px; page-break-after: avoid;
  }}
  h3 {{ font-size: 10.3pt; color: #0f172a; margin: 10px 0 4px; page-break-after: avoid; }}
  p {{ margin: 0 0 7px; text-align: justify; }}
  ul, ol {{ margin: 0 0 8px; padding-left: 18px; }}
  li {{ margin-bottom: 3px; }}

  table.std {{
    width: 100%; border-collapse: collapse; margin: 8px 0 10px; font-size: 8.7pt;
    page-break-inside: avoid;
  }}
  table.std th, table.std td {{
    border: 1px solid #cbd5e1; padding: 5px 7px; vertical-align: top; text-align: left;
  }}
  table.std th {{ background: #eef4fc; color: #0f172a; font-weight: 700; }}

  .callout {{
    background: #f8fafc; border-left: 3.5px solid #0f52ba; padding: 8px 12px;
    margin: 8px 0 10px; font-size: 9.1pt; border-radius: 0 5px 5px 0;
    page-break-inside: avoid;
  }}
  .callout.warn {{ background: #fffbeb; border-left-color: #d97706; }}

  figure {{
    margin: 6px 0 9px; text-align: center; page-break-inside: avoid;
    border: 1px solid #e2e8f0; border-radius: 5px; padding: 5px; background: #fff;
  }}
  figure img {{ max-width: 100%; max-height: 215px; width: auto; height: auto; }}
  figure.tall img {{ max-height: 240px; }}
  figure.short img {{ max-height: 155px; }}
  figcaption {{ font-size: 8.2pt; color: #475569; margin-top: 3px; font-style: italic; }}

  .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; page-break-inside: avoid; }}
  .token-strip {{
    display: flex; flex-wrap: wrap; gap: 4px; margin: 6px 0 10px; page-break-inside: avoid;
  }}
  .t-step {{
    border: 1px solid #94a3b8; border-radius: 5px; padding: 4px 7px; font-size: 7.8pt;
    background: #f8fafc; text-align: center; min-width: 78px;
  }}
  .t-badge {{
    display: inline-block; padding: 1px 5px; border-radius: 999px; font-size: 7pt;
    font-weight: 700; margin-top: 3px; color: #fff;
  }}
  .tb-1 {{ background: #1d4ed8; }}
  .tb-2 {{ background: #b45309; }}
  .tb-3 {{ background: #0f766e; }}
  .t-sep {{ align-self: center; font-size: 7.5pt; font-weight: 700; color: #dc2626; padding: 0 2px; }}
  .pb {{ page-break-before: always; }}
</style>
</head>
<body>

<!-- ==================== PAGE DE GARDE ==================== -->
<section class="cover">
  <div class="univ">Université des Sciences et de la Technologie Houari Boumediene (USTHB)</div>
  <div class="fac">Faculté d'Informatique · Master 2 Ingénierie du Logiciel (M2-IL) · Année universitaire 2026–2027</div>

  <div class="cover-tag">Mini-Projet · Module Systèmes d'Information Coopératifs (SIC)</div>
  <h1>Cartographie As-Is / To-Be en BPMN 2.0 et Mise en Œuvre sous Bonita BPMS : Gestion des Rendez-vous en Cabinet Médical</h1>
  <p class="lead">
    Étude de cas appliquée au <strong>Cabinet Médical « El-Amel »</strong> : analyse systémique, critique de l'existant (<em>As-Is</em>),
    décomposition par jetons et arité, modélisation de trois processus cibles (<em>To-Be</em>) sous Bizagi Modeler et implémentation/tests sous Bonita Studio &amp; Bonita Portal.
  </p>

  <div class="meta-box">
    <h3>Identification du groupe &amp; encadrement</h3>
    <table class="meta-table">
      <tr><td><strong>Module &amp; Enseignante</strong></td><td>Systèmes d'Information Coopératifs (SIC) — Pr. Latifa Mahdaoui</td></tr>
      <tr><td><strong>Membre 1 (Chef de projet / Analyste SI)</strong></td><td><em>[Nom &amp; Prénom Membre 1 — Matricule]</em></td></tr>
      <tr><td><strong>Membre 2 (Modélisateur BPMN &amp; Tests)</strong></td><td><em>[Nom &amp; Prénom Membre 2 — Matricule]</em></td></tr>
      <tr><td><strong>Membre 3 (Intégrateur Bonita BPMS)</strong></td><td><em>[Nom &amp; Prénom Membre 3 — Matricule]</em></td></tr>
      <tr><td><strong>Date de remise</strong></td><td>28 Novembre 2026</td></tr>
    </table>
  </div>

  <div class="toc">
    <h3>Sommaire du rapport</h3>
    <ol>
      <li>Contexte, choix du thème et impact métier</li>
      <li>Analyse systémique et dimensions du SI (Chapitres I &amp; II)</li>
      <li>Cadrage des processus : SIPOC, IGOE et Process Scoping</li>
      <li>Cartographie de l'existant (« As-Is ») et discussion critique</li>
      <li>Décomposition (Token &amp; Arity) et Processus cibles (To-Be)</li>
      <li>Implémentation &amp; tests sous Bonita BPMS, choix et difficultés</li>
      <li>Gestion du projet sous Trello / Jira et répartition des tâches</li>
      <li>Recours aux outils d'Intelligence Artificielle (Section 8)</li>
    </ol>
  </div>
</section>

<!-- ==================== SECTION 1 & 2 ==================== -->
<h2>1. Contexte, choix du thème et impact attendu</h2>
<p>
  Dans le cadre du module <em>Systèmes d'Information Coopératifs (SIC)</em>, nous avons choisi de traiter la problématique de la
  <strong>réservation et du suivi des rendez-vous dans un cabinet médical</strong>, en prenant comme terrain d'étude réaliste un cabinet
  pluridisciplinaire de proximité (<strong>Cabinet Médical « El-Amel »</strong>, composé de deux praticiens — médecine générale et cardiologie —
  et d'une secrétaire médicale). Ce sujet figure parmi les pistes proposées dans le cahier des charges, mais il répond surtout à un constat que chacun
  a déjà vécu en tant que patient : standard téléphonique saturé entre 8h00 et 10h00, erreurs de report sur cahier papier, délais d'attente
  imprévisibles en salle d'attente et créneaux perdus lorsqu'un patient ne se présente pas sans prévenir.
</p>
<p>
  L'impact recherché par l'introduction d'une approche orientée processus (<em>As-Is → To-Be</em>) sous BPMS se mesure sur trois plans complémentaires :
  pour le <strong>patient</strong>, la possibilité de soumettre une demande de créneau et de recevoir une réponse rapide sans appel bloqué ;
  pour la <strong>secrétaire médicale</strong>, la disparition des saisies papier répétitives au profit de l'accueil humain et de la gestion des urgences ;
  et pour le <strong>médecin</strong>, une réduction tangible du taux d'absentéisme (<em>no-show</em>) grâce aux rappels J-1, à la réattribution via liste
  d'attente et au suivi de l'activité via le SIAD.
</p>

<h2>2. Analyse systémique et dimensions du SI (Méthode du cours)</h2>
<p>
  Conformément aux notions rappelées dans les chapitres I et II du cours, nous avons évité de réduire le projet à un simple formulaire informatique.
  Un <strong>Système Informatique (SIQ)</strong> n'est que l'ensemble des ressources techniques supportant le <strong>Système d'Information (SI)</strong> réel,
  lequel englobe les acteurs, les événements, les règles métier et la finalité de gestion du cabinet.
</p>

<h3>2.1 Découpage systémique : SP, SOP, SI et frontière SIA / SAI</h3>
<table class="std">
  <thead>
    <tr><th style="width:22%;">Sous-système</th><th style="width:38%;">Acteurs et rôle dans le cabinet</th><th style="width:40%;">Exemples de décisions et traitements</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Système de Pilotage (SP / SD)</strong></td>
      <td>Médecin responsable du cabinet : fixe les plages horaires, les règles d'absence et ajuste l'offre de soins.</td>
      <td>
        <strong>Programmables (SIA/SAI) :</strong> vérifier la disponibilité dans le BDM, déclencher les rappels à J-1, incrémenter le compteur d'absences.<br/>
        <strong>Non programmables (Humain) :</strong> insérer une urgence vitale sur une plage tampon ; décider de <em>réintégrer un patient suspendu</em> après 3 absences (analogie directe avec l'exemple du cours).
      </td>
    </tr>
    <tr>
      <td><strong>Système Opérant (SOP)</strong></td>
      <td>Secrétaire médicale (accueil, régulation des cas particuliers) et Médecins (consultations, prescriptions).</td>
      <td>Exécution physique et relationnelle : accueillir le patient, vérifier son identité, réaliser l'acte médical, rédiger l'ordonnance.</td>
    </tr>
    <tr>
      <td><strong>Système d'Information (SI &amp; SIAD)</strong></td>
      <td>Support des échanges entre SP, SOP et environnement externe (patients).</td>
      <td>Collecter, mémoriser, traiter et diffuser l'agenda via le BDM Bonita ; alimenter le <strong>SIAD</strong> (taux d'occupation, taux de no-show).</td>
    </tr>
  </tbody>
</table>

<h3>2.2 Qualité de l'information, notion de « Bruit » et passage à une culture horizontale</h3>
<p>
  Dans l'organisation manuelle (<em>As-Is</em>), deux phénomènes théoriques vus en chapitre II expliquent l'essentiel des dysfonctionnements :
  le <strong>bruit informationnel</strong> (un rendez-vous noté au crayon ou sur un post-it en attendant d'être recopié provoque une double réservation)
  et la perte de <strong>pertinence temporelle</strong> (un créneau annulé par téléphone le matin n'est connu ni des autres patients ni parfois du médecin à temps).
  De plus, la séparation entre accueil et consultation crée une logique verticale en silos. Notre cartographie cible (<em>To-Be</em>) instaure une
  <strong>logique horizontale (« entreprise aplatie »)</strong> centrée sur le patient, séparant le <strong>Front Office</strong> (demande patient) du
  <strong>Back Office</strong> (tâches humaines de la secrétaire et du médecin dans Bonita Portal) selon le <em>Cocktail Groupware</em> (1/3 management, 1/3 organisation, 1/3 technologie) et les 3C (Communication, Coordination, Collaboration).
</p>

<!-- ==================== SECTION 3 & 4 ==================== -->
<h2>3. Cadrage des processus : SIPOC, IGOE et Process Scoping</h2>
<p>
  Avant de dessiner les diagrammes BPMN, le chapitre IV recommande de délimiter rigoureusement les frontières du périmètre étudié afin d'éviter
  de modéliser au mauvais niveau d'abstraction. Nous avons donc combiné <strong>SIPOC</strong>, <strong>IGOE</strong> et le
  <strong>Process Scoping</strong> (« commencer par la fin »).
</p>

<table class="std">
  <thead>
    <tr><th>Fournisseurs (Suppliers)</th><th>Entrées (Inputs)</th><th>Processus global (Process)</th><th>Sorties (Outputs)</th><th>Clients (Customers)</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>Patients, Médecins (plannings), Secrétariat</td>
      <td>Demande de RDV, motif, urgence, disponibilités, confirmations J-1</td>
      <td>1. Réservation &amp; validation<br/>2. Rappel, annulation &amp; réattribution<br/>3. Accueil, consultation &amp; clôture</td>
      <td>RDV confirmé (code), rappel J-1, créneau réattribué, synthèse &amp; KPIs SIAD</td>
      <td>Patients, Médecins, Direction du cabinet</td>
    </tr>
  </tbody>
</table>

<p>
  L'analyse <strong>IGOE</strong> précise le cadre contextuel : la <strong>Gouvernance (Governance)</strong> regroupe le secret médical, la tolérance
  de retard de 15 minutes, le seuil de suspension après 3 absences non justifiées et le délai de confirmation J-1 de 12 heures ;
  les <strong>Facilitateurs (Enablers)</strong> réunissent le Modèle de Données Métier (BDM Bonita), le moteur d'exécution Bonita BPM et les notifications.
  En partant des résultats attendus (<em>Process Scoping</em>), nous visons trois cibles : zéro conflit de créneau, réattribution des désistements dès J-1,
  et traçabilité complète jusqu'au SIAD.
</p>

<h2>4. Cartographie de l'existant (« As-Is ») et discussion critique</h2>
<p>
  Lors de l'analyse de l'existant, nous avons modélisé en BPMN 2.0 (<em>Manual Tasks</em> et <em>Data Object</em> papier) le fonctionnement actuel
  du cabinet avant informatisation.
</p>

<figure>
  <img src="{img_asis}" alt="Cartographie As-Is du cabinet médical" />
  <figcaption>Figure 1 — Cartographie « As-Is » : gestion manuelle des rendez-vous par téléphone et registre papier.</figcaption>
</figure>

<div class="callout warn">
  <strong>Discussion critique de la cartographie « As-Is » :</strong> l'observation de ce modèle révèle quatre faiblesses structurelles majeures :
  (1) <em>Goulot d'étranglement humain</em> : la secrétaire absorbe manuellement la prise d'appel, la recherche dans le cahier et la négociation orale,
  saturant la ligne téléphonique ; (2) <em>Bruit et perte d'intégrité</em> : l'étape intermédiaire de prise de note provisoire engendre ratures et doubles
  réservations ; (3) <em>Absence de boucle de rétroaction J-1</em> : sans rappel ni liste d'attente structurée, chaque absence se traduit directement
  par un événement de fin « Créneau perdu (No-Show) » ; (4) <em>Cécité décisionnelle</em> : aucun journal d'exécution n'alimente le médecin en
  indicateurs fiables pour adapter ses horaires.
</div>

<!-- ==================== SECTION 5 ==================== -->
<div class="pb"></div>
<h2>5. Décomposition et Processus cibles (« To-Be »)</h2>

<h3>5.1 Décomposition rigoureuse par Token Analysis et Arity Analysis</h3>
<p>
  En interrogeant le fonctionnement souhaité du cabinet, nous avons d'abord obtenu une chaîne brute de neuf activités séquentielles.
  Plutôt que de les regrouper arbitrairement ou de tout fusionner dans un diagramme illisible, nous avons appliqué les deux techniques du chapitre IV :
  l'<strong>analyse des jetons (Token Analysis)</strong>, qui regroupe les activités manipulant le même objet sémantique, et l'<strong>analyse d'arité (Arity Analysis)</strong>,
  qui identifie les ruptures de multiplicité (<code>1:Many</code> / <code>Many:1</code>) constituant les frontières naturelles entre processus.
</p>

<div class="token-strip">
  <div class="t-step">1. Recevoir demande<br/><span class="t-badge tb-1">Jeton: Demande_RDV</span></div>
  <div class="t-sep">1:1</div>
  <div class="t-step">2. Vérifier règles<br/><span class="t-badge tb-1">Jeton: Demande_RDV</span></div>
  <div class="t-sep">1:1</div>
  <div class="t-step">3. Réserver / Attente<br/><span class="t-badge tb-1">Jeton: Demande_RDV</span></div>
  <div class="t-sep">|| 1:Many (J-1)</div>
  <div class="t-step">4. Rappel J-1<br/><span class="t-badge tb-2">Jeton: Rappel_PréVisite</span></div>
  <div class="t-sep">1:1</div>
  <div class="t-step">5. Confirmer / Annuler<br/><span class="t-badge tb-2">Jeton: Rappel_PréVisite</span></div>
  <div class="t-sep">1:Many</div>
  <div class="t-step">6. Réattribuer FIFO<br/><span class="t-badge tb-2">Jeton: Rappel_PréVisite</span></div>
  <div class="t-sep">|| Jour J</div>
  <div class="t-step">7. Accueil / No-Show<br/><span class="t-badge tb-3">Jeton: Visite_JourJ</span></div>
  <div class="t-sep">1:1</div>
  <div class="t-step">8. Consultation<br/><span class="t-badge tb-3">Jeton: Visite_JourJ</span></div>
  <div class="t-sep">1:1</div>
  <div class="t-step">9. Clôture &amp; SIAD<br/><span class="t-badge tb-3">Jeton: Visite_JourJ</span></div>
</div>

<p>
  Cette double analyse justifie de façon objective le découpage en <strong>exactement trois processus cibles (To-Be)</strong> — respectant
  ainsi la limite maximale de trois processus imposée par le cahier des charges — car chaque frontière correspond à un changement d'objet métier
  et à une rupture temporelle nette (demande immédiate, campagne asynchrone la veille à J-1, puis exécution physique le jour J).
</p>

<figure class="short">
  <img src="{img_glob}" alt="Cartographie globale des trois processus" />
  <figcaption>Figure 2 — Cartographie globale et articulation des trois processus retenus (P1, P2, P3).</figcaption>
</figure>

<h3>5.2 Processus Cible 1 (To-Be) : Prise et Confirmation de Rendez-vous</h3>
<p>
  Ce premier processus articule le Front Office (Pool <em>Patient</em>) et le Back Office (Pool <em>Cabinet Médical</em>). Dès réception de la demande,
  une <em>Business Rule Task</em> évalue automatiquement la disponibilité du créneau, le caractère urgent déclaré et le statut du patient (bloqué ou non
  après 3 absences). Dans le cas nominal, une <em>Service Task</em> réserve le créneau dans le BDM Bonita et une <em>Send Task</em> envoie la confirmation.
  Si le créneau est complet, le patient rejoint une liste d'attente FIFO. Enfin, en cas d'urgence ou de patient suspendu, le flux bascule vers la lane
  <em>Secrétaire Médicale</em> pour une décision humaine non programmable (insertion sur plage tampon ou réorientation).
</p>

<figure class="tall">
  <img src="{img_p1}" alt="Processus Cible 1 BPMN 2.0" />
  <figcaption>Figure 3 — Processus Cible 1 (To-Be) : Prise et Confirmation de Rendez-vous (BPMN 2.0).</figcaption>
</figure>

<h3>5.3 Processus Cible 2 (To-Be) : Rappel J-1, Confirmation, Annulation/Report et Réattribution</h3>
<p>
  Déclenché par un <em>Timer Start Event</em> à J-1 (09h00), le processus envoie un rappel puis attend la réaction du patient sur une
  <strong>passerelle basée sur événements (Event-Based Gateway)</strong> à trois branches exclusives : confirmation de présence, annulation/report
  (libérant le créneau pour le 1er patient en liste d'attente), ou expiration du délai de 12 heures déclenchant une tâche humaine de relance téléphonique
  par la secrétaire.
</p>

<figure class="tall">
  <img src="{img_p2}" alt="Processus Cible 2 BPMN 2.0" />
  <figcaption>Figure 4 — Processus Cible 2 (To-Be) : Rappel J-1, Event-Based Gateway et réattribution dynamique.</figcaption>
</figure>

<div class="pb"></div>
<h3>5.4 Processus Cible 3 (To-Be) : Accueil Jour J, Consultation, Clôture et SIAD</h3>
<p>
  Le jour de la consultation, la secrétaire vérifie la présence du patient dans la fenêtre de tolérance (15 minutes). En cas de <em>no-show</em>,
  le système incrémente le compteur d'absences et clôture l'instance par un <em>Terminate End Event</em>. À l'inverse, si le patient est accueilli,
  le médecin réalise la consultation, saisit sa synthèse, pré-planifie éventuellement un contrôle (appel P1), puis une <strong>passerelle parallèle (AND)</strong>
  exécute simultanément l'envoi du récapitulatif patient et la mise à jour des indicateurs décisionnels (<em>Script Task</em>) vers l'entrepôt SIAD.
</p>

<figure class="tall">
  <img src="{img_p3}" alt="Processus Cible 3 BPMN 2.0" />
  <figcaption>Figure 5 — Processus Cible 3 (To-Be) : Accueil, Consultation, Clôture parallèle et alimentation du SIAD.</figcaption>
</figure>

<!-- ==================== SECTION 6 ==================== -->
<h2>6. Implémentation &amp; tests sous Bonita BPMS, choix techniques et difficultés</h2>

<h3>6.1 Choix des outils : Bizagi Modeler, Bonita Studio &amp; Bonita Portal</h3>
<table class="std">
  <thead>
    <tr><th style="width:24%;">Volet du projet</th><th style="width:28%;">Outils étudiés (cahier des charges)</th><th style="width:48%;">Choix retenu et justification</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Modélisation BPMN 2.0 (As-Is &amp; To-Be)</strong></td>
      <td>Bizagi Modeler, Heflo, Camunda Modeler</td>
      <td>Modélisation au format standard <strong>BPMN 2.0 (.bpmn)</strong> validée et visualisée sous <strong>Bizagi Modeler</strong>, strictement alignée sur le guide <em>BPMN2-SymbolsSummary</em> du module.</td>
    </tr>
    <tr>
      <td><strong>Implémentation &amp; Tests des workflows</strong></td>
      <td>Bonita, Monday.com, Kissflow, Pipefy, ProcessMaker, Camunda</td>
      <td><strong>Bonita Studio &amp; Bonita User Application (Portal)</strong> : BPMS open source (FR) cité au cahier des charges, gratuit, offrant un moteur BPMN exécutable complet avec <strong>BDM</strong> (<code>DemandeRDV</code>), gestion des acteurs/Lanes, passerelles conditionnelles Groovy, timers et suivi des cas en temps réel.</td>
    </tr>
  </tbody>
</table>

<p>
  La mise en œuvre dans <strong>Bonita Studio</strong> a suivi les quatre étapes enseignées dans le cours : (1) importation des diagrammes BPMN 2.0
  dans Bonita Studio, (2) définition et déploiement du <em>Business Data Model</em> (<code>bom.xml</code> / objet <code>DemandeRDV</code>),
  (3) configuration des acteurs (organisation ACME, mappage des Lanes) et des expressions Groovy sur les passerelles XOR, et (4) déploiement et
  exécution pas-à-pas dans <strong>Bonita User Application</strong> (démarrage de cas, prise en charge et achèvement des tâches humaines).
</p>

<figure class="short">
  <img src="{img_bizagi}" alt="Modèle P1 sous Bizagi Modeler" />
  <figcaption>Figure 6 — Validation visuelle de la cartographie To-Be (P1) importée dans Bizagi Modeler.</figcaption>
</figure>

<div class="two-col">
  <figure>
    <img src="{img_bonita_studio}" alt="Workflow P3 importé dans Bonita Studio" />
    <figcaption>Figure 7 — Modèle P3 importé et validé (0 erreur) dans Bonita Studio.</figcaption>
  </figure>
  <figure>
    <img src="{img_bonita_done}" alt="Tâches terminées dans Bonita Portal" />
    <figcaption>Figure 8 — Exécution complète des 3 tâches de P3 dans Bonita Portal (Done tasks : 3/3).</figcaption>
  </figure>
</div>

<h3>6.2 Difficultés rencontrées lors de la réalisation</h3>
<ul>
  <li><strong>Granularité du découpage (1 vs 4 processus) :</strong> notre première ébauche regroupait toute la vie du rendez-vous dans un seul schéma géant, puis le scindait en 4 processus. L'<em>Arity Analysis</em> a permis d'intégrer la mise à jour SIAD dans la clôture parallèle de P3 et de converger proprement vers 3 processus.</li>
  <li><strong>Importation BPMN 2.0 et validation Bonita Studio :</strong> lors du passage de la modélisation vers Bonita, le moteur a signalé deux blocages précis dans l'onglet <em>Validation status</em> (flèches de passerelles XOR sans flux par défaut ni condition Groovy, et <em>Send Task</em> sans message cible configuré). La correction de ces règles a permis d'obtenir une validation propre et une exécution sans erreur dans Bonita Portal.</li>
  <li><strong>Sémantique de l'Event-Based Gateway (P2) :</strong> nous avons corrigé une première version où deux flèches sortaient directement de l'événement timer 12h, en introduisant une tâche de relance suivie d'un gateway exclusif (« Confirme ? »).</li>
</ul>

<!-- ==================== SECTION 7 & 8 ==================== -->
<h2>7. Gestion du mini-projet sous Trello / Jira et répartition des tâches</h2>
<p>
  Le mini-projet a été piloté de manière itérative sur quatre phases correspondant au cycle de vie BPM (Cadrage &amp; Analyse → Modélisation BPMN sous Bizagi →
  Implémentation &amp; tests sous Bonita → Rédaction &amp; Soutenance vidéo), à l'aide d'un tableau Kanban de 10 tickets géré sous <strong>Trello / Jira</strong>
  (importé via le fichier <code>tableau_taches_kanban.csv</code>).
</p>

<table class="std">
  <thead>
    <tr><th style="width:24%;">Membre de l'équipe</th><th style="width:22%;">Rôle principal</th><th style="width:54%;">Tâches réalisées et livrables pris en charge</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Membre 1</strong><br/><em>[Nom &amp; Prénom 1]</em></td>
      <td>Chef de projet &amp; Analyste SI</td>
      <td>Cadrage métier (SIPOC, IGOE, Scoping), découpage systémique (SP/SOP/SI), audit et critique de l'existant As-Is, suivi Trello/Jira et rédaction du rapport (Vidéo Partie 1).</td>
    </tr>
    <tr>
      <td><strong>Membre 2</strong><br/><em>[Nom &amp; Prénom 2]</em></td>
      <td>Modélisateur BPMN &amp; QA</td>
      <td>Décomposition Token &amp; Arity Analysis, conception des 4 schémas BPMN 2.0 (As-Is + To-Be P1/P2/P3) sous Bizagi Modeler, validation des cas T1–T5 (Vidéo Partie 2).</td>
    </tr>
    <tr>
      <td><strong>Membre 3</strong><br/><em>[Nom &amp; Prénom 3]</em></td>
      <td>Intégrateur Bonita BPMS</td>
      <td>Importation BPMN dans Bonita Studio, conception et déploiement du BDM (<code>DemandeRDV</code>), mapping des acteurs ACME, conditions Groovy et démonstration dans Bonita Portal (Vidéo Partie 3).</td>
    </tr>
  </tbody>
</table>

<div class="two-col">
  <figure class="short">
    <img src="{img_trello_board}" alt="Tableau Kanban Trello du mini-projet" />
    <figcaption>Figure 9 — Tableau Kanban réel sous Trello (4 phases, 10 cartes [SIC-01] à [SIC-10]).</figcaption>
  </figure>
  <figure class="short">
    <img src="{img_trello_table}" alt="Vue Tableau Trello des tâches achevées" />
    <figcaption>Figure 10 — Vue Tableau Trello confirmant l'achèvement des tâches de l'équipe.</figcaption>
  </figure>
</div>

<h2>8. Utilisation des outils d'Intelligence Artificielle (Section 8)</h2>
<p>
  Conformément aux consignes du cahier des charges (Section 8), nous précisons en toute transparence la contribution des outils d'IA utilisés
  en appui technique et méthodologique, tout en soulignant que l'analyse métier, les schémas, la configuration Bonita et les tests ont été réalisés et vérifiés par l'équipe :
</p>
<table class="std">
  <thead>
    <tr><th style="width:22%;">Problème rencontré</th><th style="width:24%;">Outil / Aide IA mobilisé</th><th style="width:30%;">Apport concret obtenu</th><th style="width:24%;">Validation &amp; raison du choix</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>Exportation de schémas BPMN 2.0 XML propres et importables sans erreur de référence dans Bizagi et Bonita</td>
      <td>Assistant IA conversationnel</td>
      <td>Structuration des balises XML <code>.bpmn</code> (Pools, Lanes, BPMNDI) et correction des références <code>flowNodeRef</code>.</td>
      <td>Importation manuelle et vérification visuelle de chaque symbole dans Bizagi Modeler et Bonita Studio.</td>
    </tr>
    <tr>
      <td>Rédaction du schéma XML BDM (<code>bom.xml</code>) et des expressions Groovy des passerelles Bonita</td>
      <td>Assistant IA (appui syntaxique Bonita/Groovy)</td>
      <td>Proposition du modèle <code>DemandeRDV</code> et des conditions booléennes sur les flux sortants.</td>
      <td>Déploiement réel du BDM, correction des erreurs de validation et exécution testée dans Bonita Portal.</td>
    </tr>
    <tr>
      <td>Vérification de la cohérence entre le découpage en 3 processus et l'<em>Arity Analysis</em></td>
      <td>Relecture critique assistée par IA</td>
      <td>Confirmation des points de coupure <code>1:Many</code> entre prise de RDV, campagne J-1 et consultation jour J.</td>
      <td>Arbitrage final effectué par l'équipe sur la base du chapitre IV du cours.</td>
    </tr>
  </tbody>
</table>

<h2>Conclusion</h2>
<p>
  Ce mini-projet nous a permis de mesurer concrètement que l'informatisation réussie d'un cabinet médical ne commence pas par l'outil, mais par la compréhension
  des flux d'information (<em>As-Is</em>), l'élimination du bruit et le respect des décisions humaines non programmables. Le passage d'un registre papier cloisonné
  à trois processus <em>To-Be</em> modélisés en BPMN 2.0 puis déployés et testés sous <strong>Bonita BPMS</strong> offre un workflow clair, traçable et directement exploitable.
</p>

</body>
</html>
"""


def build_pdf(html_str: str, pdf_path: str) -> int:
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome):
        chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    tmp_html = os.path.join(SRC_DIR, "_tmp_rapport.html")
    tmp_prof = tempfile.mkdtemp(prefix="rap_chr_", dir=SRC_DIR)
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_str)
    try:
        subprocess.run(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={tmp_prof}",
                "--print-to-pdf=" + pdf_path,
                "--no-pdf-header-footer",
                path_uri(tmp_html),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)
        shutil.rmtree(tmp_prof, ignore_errors=True)

    with open(pdf_path, "rb") as f:
        raw = f.read()
    return len(re.findall(rb"/Type\s*/Page\b", raw))


def build_docx(docx_path: str) -> None:
    """Construit un fichier .docx valide contenant le rapport complet et les 7 figures PNG."""
    images = [
        ("rIdImg1", os.path.join(SCHEMAS_DIR, "00_As_Is_Gestion_RDV_Papier.png"), 5800000, 2560000),
        ("rIdImg2", os.path.join(SCHEMAS_DIR, "00_Cartographie_Globale_3_Processus.png"), 5600000, 1885000),
        ("rIdImg3", os.path.join(SCHEMAS_DIR, "01_To_Be_Prise_Confirmation_RDV.png"), 5800000, 2900000),
        ("rIdImg4", os.path.join(SCHEMAS_DIR, "02_To_Be_Rappel_Annulation_Report_RDV.png"), 5800000, 2710000),
        ("rIdImg5", os.path.join(SCHEMAS_DIR, "03_To_Be_Accueil_Consultation_Cloture.png"), 5800000, 2900000),
        ("rIdImg6", os.path.join(SCHEMAS_DIR, "bizagi_p1.png"), 5600000, 3150000),
        ("rIdImg7", os.path.join(BONITA_DIR, "bonita_studio_p3.png"), 5600000, 3150000),
        ("rIdImg8", os.path.join(BONITA_DIR, "bonita_done_tasks.png"), 5600000, 3050000),
        ("rIdImg9", os.path.join(GEST_DIR, "trello_kanban.jpg"), 5600000, 2900000),
        ("rIdImg10", os.path.join(GEST_DIR, "trello_tableau.png"), 5600000, 2100000),
    ]

    def p_xml(text: str, bold: bool = False, size: int = 21, color: str = "1E293B", space_after: int = 120, align: str = "both") -> str:
        b_tag = "<w:b/>" if bold else ""
        return (
            f'<w:p><w:pPr><w:spacing w:after="{space_after}" w:line="260" w:lineRule="auto"/>'
            f'<w:jc w:val="{align}"/></w:pPr>'
            f'<w:r><w:rPr>{b_tag}<w:color w:val="{color}"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr>'
            f'<w:t xml:space="preserve">{xml_esc(text)}</w:t></w:r></w:p>'
        )

    def h_xml(text: str) -> str:
        return (
            f'<w:p><w:pPr><w:spacing w:before="200" w:after="100"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:color w:val="0F52BA"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>'
            f'<w:t xml:space="preserve">{xml_esc(text)}</w:t></w:r></w:p>'
        )

    def img_xml(rid: str, cx: int, cy: int, caption: str, doc_id: int) -> str:
        pic = (
            f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="80" w:after="40"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{doc_id}" name="Image{doc_id}"/>'
            f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{doc_id}" name="Image{doc_id}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
        )
        return pic + p_xml(caption, bold=False, size=17, color="475569", space_after=140, align="center")

    def table_xml(headers: list[str], rows: list[list[str]]) -> str:
        ncols = len(headers)
        col_w = int(9000 / ncols)
        t = ['<w:tbl><w:tblPr><w:tblW w:w="9000" w:type="dxa"/><w:tblBorders>'
             '<w:top w:val="single" w:sz="6" w:color="CBD5E1"/>'
             '<w:bottom w:val="single" w:sz="6" w:color="CBD5E1"/>'
             '<w:left w:val="single" w:sz="6" w:color="CBD5E1"/>'
             '<w:right w:val="single" w:sz="6" w:color="CBD5E1"/>'
             '<w:insideH w:val="single" w:sz="4" w:color="CBD5E1"/>'
             '<w:insideV w:val="single" w:sz="4" w:color="CBD5E1"/>'
             '</w:tblBorders></w:tblPr>']
        t.append("<w:tr>")
        for h in headers:
            t.append(f'<w:tc><w:tcPr><w:tcW w:w="{col_w}" w:type="dxa"/><w:shd w:val="clear" w:fill="EEF4FC"/></w:tcPr>' + p_xml(h, bold=True, size=18, space_after=40, align="left") + "</w:tc>")
        t.append("</w:tr>")
        for row in rows:
            t.append("<w:tr>")
            for cell in row:
                t.append(f'<w:tc><w:tcPr><w:tcW w:w="{col_w}" w:type="dxa"/></w:tcPr>' + p_xml(cell, bold=False, size=18, space_after=40, align="left") + "</w:tc>")
            t.append("</w:tr>")
        t.append("</w:tbl>")
        return "".join(t)

    body_parts = [
        p_xml("UNIVERSITÉ DES SCIENCES ET DE LA TECHNOLOGIE HOUARI BOUMEDIENE (USTHB)", bold=True, size=22, color="0F52BA", space_after=40, align="left"),
        p_xml("Faculté d'Informatique · Master 2 Ingénierie du Logiciel · Module SIC (2026–2027) · Pr. Latifa Mahdaoui", size=18, color="475569", space_after=180, align="left"),
        p_xml("RAPPORT DU MINI-PROJET SIC : Cartographie As-Is / To-Be en BPMN 2.0 et Mise en Œuvre sous Bonita BPMS (Cabinet Médical El-Amel)", bold=True, size=30, color="0F172A", space_after=140, align="left"),
        table_xml(
            ["Rôle dans l'équipe", "Nom, Prénom & Matricule"],
            [
                ["Membre 1 (Chef de projet / Analyste SI)", "[À compléter : Nom Prénom 1 — Matricule]"],
                ["Membre 2 (Modélisateur BPMN & Tests)", "[À compléter : Nom Prénom 2 — Matricule]"],
                ["Membre 3 (Intégrateur Bonita BPMS)", "[À compléter : Nom Prénom 3 — Matricule]"],
            ],
        ),
        '<w:p><w:r><w:br w:type="page"/></w:r></w:p>',
        h_xml("1. Contexte, choix du thème et impact métier"),
        p_xml("Dans le cadre du module Systèmes d'Information Coopératifs (SIC), nous avons choisi la thématique de la réservation et du suivi des rendez-vous médicaux au sein d'un cabinet pluridisciplinaire de proximité (Cabinet Médical « El-Amel » : deux médecins et une secrétaire médicale). Ce thème répond à des problèmes quotidiens concrets : saturation du standard téléphonique entre 8h et 10h, erreurs de report sur registre papier, attente subie et créneaux perdus par absences non prévenues (no-shows)."),
        h_xml("2. Analyse systémique et dimensions du SI (Chapitres I & II)"),
        p_xml("Conformément au cours, le Système Informatique (SIQ) ne doit pas être confondu avec le Système d'Information (SI). Le découpage systémique du cabinet distingue : le Système de Pilotage (SP), avec des décisions programmables (vérification disponibilité BDM, rappel J-1, compteur d'absences) et non programmables (insertion d'une urgence ou réintégration d'un patient suspendu après 3 absences) ; le Système Opérant (SOP : secrétaire et médecins) ; et le SI / SIAD."),
        h_xml("3. Cadrage des processus : SIPOC, IGOE et Process Scoping"),
        table_xml(
            ["Suppliers", "Inputs", "Process", "Outputs", "Customers"],
            [["Patients, Médecins, Secrétaire", "Demande RDV, motif, urgence, planning, confirmations J-1", "1. Réservation & validation\n2. Rappel & réattribution\n3. Accueil, consultation & SIAD", "Code RDV, rappel J-1, créneau réattribué, synthèse & KPIs SIAD", "Patients, Médecins, Direction"]],
        ),
        h_xml("4. Cartographie de l'existant (« As-Is ») et discussion critique"),
        p_xml("La cartographie As-Is met en évidence les limites du registre papier : goulot d'étranglement sur la secrétaire, double saisie génératrice de bruit, absence de rappel J-1 menant à des créneaux perdus et absence de données décisionnelles."),
        img_xml("rIdImg1", 5800000, 2560000, "Figure 1 — Cartographie As-Is : gestion manuelle actuelle.", 1),
        h_xml("5. Décomposition (Token & Arity) et Processus cibles (To-Be)"),
        p_xml("En appliquant l'analyse des jetons (Demande_RDV, Rappel_PréVisite, Visite_JourJ) et l'analyse d'arité (ruptures 1:Many entre prise de RDV immédiate, campagne de rappel J-1 et visite physique le jour J), la chaîne brute se décompose rigoureusement en exactement 3 processus cibles conformes au cahier des charges :"),
        img_xml("rIdImg2", 5600000, 1885000, "Figure 2 — Cartographie globale et articulation des trois processus retenus (P1, P2, P3).", 2),
        img_xml("rIdImg3", 5800000, 2900000, "Figure 3 — Processus Cible 1 (To-Be) : Prise et Confirmation de Rendez-vous.", 3),
        img_xml("rIdImg4", 5800000, 2710000, "Figure 4 — Processus Cible 2 (To-Be) : Rappel J-1, Event-Based Gateway et Réattribution.", 4),
        img_xml("rIdImg5", 5800000, 2900000, "Figure 5 — Processus Cible 3 (To-Be) : Accueil Jour J, Consultation, Clôture et SIAD.", 5),
        h_xml("6. Implémentation et tests sous Bonita BPMS"),
        p_xml("Les diagrammes As-Is et To-Be ont été modélisés au standard BPMN 2.0 sous Bizagi Modeler, puis importés et rendus exécutables dans Bonita Studio : création et déploiement du BDM (DemandeRDV), mappage des acteurs ACME sur les Lanes, écriture des conditions Groovy sur les passerelles XOR et exécution/validation dans Bonita User Application (Portal)."),
        img_xml("rIdImg6", 5600000, 3150000, "Figure 6 — Modèle P1 importé et validé dans Bizagi Modeler.", 6),
        img_xml("rIdImg7", 5600000, 3150000, "Figure 7 — Modèle P3 importé et validé (0 erreur) dans Bonita Studio.", 7),
        img_xml("rIdImg8", 5600000, 3050000, "Figure 8 — Exécution complète des 3 tâches de P3 dans Bonita Portal (Done tasks : 3/3).", 8),
        h_xml("7. Gestion du projet sous Trello et répartition des tâches"),
        table_xml(
            ["Membre", "Rôle", "Contributions"],
            [
                ["Membre 1", "Chef de projet / Analyste SI", "SIPOC, IGOE, découpage systémique, critique As-Is, suivi Trello, rapport (Vidéo Partie 1)"],
                ["Membre 2", "Modélisateur BPMN & QA", "Token & Arity Analysis, schémas BPMN 2.0 sous Bizagi, validation T1–T5 (Vidéo Partie 2)"],
                ["Membre 3", "Intégrateur Bonita BPMS", "Import Bonita Studio, BDM DemandeRDV, mapping acteurs, Groovy et démo Bonita Portal (Vidéo Partie 3)"],
            ],
        ),
        img_xml("rIdImg9", 5600000, 2900000, "Figure 9 — Tableau Kanban réel sous Trello (4 phases, 10 cartes).", 9),
        img_xml("rIdImg10", 5600000, 2100000, "Figure 10 — Vue Tableau Trello confirmant l'achèvement des tâches.", 10),
        h_xml("8. Ressources IA utilisées (Section 8 du cahier des charges)"),
        table_xml(
            ["Problème", "Outil IA", "Utilité apportée", "Raison du choix & vérification"],
            [
                ["Export XML BPMN 2.0 propre pour Bizagi et Bonita", "Assistant IA conversationnel", "Structuration des balises XML .bpmn et correction flowNodeRef", "Importation et vérification manuelle dans Bizagi et Bonita Studio"],
                ["Définition du schéma bom.xml et des expressions Groovy", "Assistant IA (appui Bonita/Groovy)", "Squelette DemandeRDV et conditions booléennes", "Déploiement du BDM et exécution réelle testée dans Bonita Portal"],
                ["Vérification découpage Token / Arity", "Relecture critique assistée par IA", "Confirmation des frontières 1:Many", "Arbitrage final selon le Chapitre IV du cours"],
            ],
        ),
    ]

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
        "<w:body>"
        + "".join(body_parts)
        + '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1000" w:right="1000" w:bottom="1000" w:left="1000"/></w:sectPr>'
        "</w:body></w:document>"
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        "</Types>"
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        "</Relationships>"
    )
    doc_rels_items = "".join(
        f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/img{idx}.png"/>'
        for idx, (rid, _, _, _) in enumerate(images, 1)
    )
    doc_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{doc_rels_items}</Relationships>'
    )

    with zipfile.ZipFile(docx_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/document.xml", document_xml)
        for idx, (_, img_path, _, _) in enumerate(images, 1):
            z.write(img_path, f"word/media/img{idx}.png")


def main():
    html_str = build_html()
    with open(os.path.join(SRC_DIR, "rapport.html"), "w", encoding="utf-8") as f:
        f.write(html_str)
    pdf_out = os.path.join(RAPPORT_DIR, "Rapport_MiniProjet_SIC_RDV_Cabinet.pdf")
    pages = build_pdf(html_str, pdf_out)
    docx_out = os.path.join(RAPPORT_DIR, "Rapport_MiniProjet_SIC_RDV_Cabinet.docx")
    build_docx(docx_out)
    print(f"Rapport PDF généré ({pages} pages) : {pdf_out}")
    print(f"Rapport DOCX généré : {docx_out}")


if __name__ == "__main__":
    main()
