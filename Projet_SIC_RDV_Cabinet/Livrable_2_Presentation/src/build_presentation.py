# -*- coding: utf-8 -*-
"""
Générateur du Livrable 2 : Présentation (6 slides) + Script Vidéo (3 personnes / 3 parties)
100% centré sur As-Is / To-Be (Bizagi Modeler), Bonita Studio / Bonita Portal et Trello / Jira.
"""

import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from xml.sax.saxutils import escape as xml_esc

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
PRES_DIR = os.path.dirname(SRC_DIR)
ROOT_PROJ = os.path.dirname(PRES_DIR)
SCHEMAS_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "schemas_bpmn")
BONITA_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "guide_bonita")
GEST_DIR = os.path.join(ROOT_PROJ, "Livrable_3_Produit_BPMS", "gestion_projet")


def path_uri(p: str) -> str:
    return "file:///" + p.replace("\\", "/")


def chrome_pdf(html_str: str, pdf_path: str) -> int:
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome):
        chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    tmp_html = os.path.join(SRC_DIR, "_tmp_pres.html")
    tmp_prof = tempfile.mkdtemp(prefix="pres_chr_", dir=SRC_DIR)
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
        return len(re.findall(rb"/Type\s*/Page\b", f.read()))


def build_slides_html() -> str:
    img_asis = path_uri(os.path.join(SCHEMAS_DIR, "bizagi_00_As_Is.png"))
    img_p1 = path_uri(os.path.join(SCHEMAS_DIR, "bizagi_01_To_Be_P1.png"))
    img_p2 = path_uri(os.path.join(SCHEMAS_DIR, "bizagi_02_To_Be_P2.png"))
    img_p3 = path_uri(os.path.join(SCHEMAS_DIR, "bizagi_03_To_Be_P3.png"))
    img_bonita_studio = path_uri(os.path.join(BONITA_DIR, "bonita_studio_p3.png"))
    img_bonita_portal = path_uri(os.path.join(BONITA_DIR, "bonita_p1_p3_done_tasks.png"))
    img_kanban = path_uri(os.path.join(GEST_DIR, "trello_kanban.jpg"))

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Présentation Mini-Projet SIC — Cabinet Médical El-Amel</title>
<style>
  @page {{ size: 297mm 167mm; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #0f172a; background: #fff; }}
  .slide {{
    width: 297mm; height: 167mm; padding: 14mm 16mm 12mm;
    position: relative; page-break-after: always; overflow: hidden;
    background: #ffffff;
  }}
  .slide:last-child {{ page-break-after: auto; }}
  .slide.cover {{
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 65%, #0d9488 100%);
    color: #fff;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .top-bar {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 2px solid #e2e8f0; padding-bottom: 6px; margin-bottom: 10px;
  }}
  .top-bar h2 {{ margin: 0; font-size: 16.5pt; color: #0f52ba; }}
  .part-pill {{
    background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe;
    padding: 3px 11px; border-radius: 999px; font-size: 8.8pt; font-weight: 700;
  }}
  .part-pill.p2 {{ background: #f0fdfa; color: #115e59; border-color: #99f6e4; }}
  .part-pill.p3 {{ background: #fef3c7; color: #92400e; border-color: #fde68a; }}
  .footer {{
    position: absolute; bottom: 7mm; left: 16mm; right: 16mm;
    display: flex; justify-content: space-between; font-size: 8.5pt; color: #64748b;
    border-top: 1px solid #e2e8f0; padding-top: 4px;
  }}
  .cover .footer {{ color: #cbd5e1; border-top-color: rgba(255,255,255,0.2); }}

  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }}
  .card {{
    border: 1px solid #cbd5e1; border-radius: 8px; padding: 10px 13px; background: #f8fafc;
  }}
  .card h3 {{ margin: 0 0 6px; font-size: 11pt; color: #0f52ba; }}
  .card p, .card li {{ font-size: 9.5pt; line-height: 1.38; margin: 0 0 4px; }}
  .card ul {{ margin: 0; padding-left: 16px; }}
  .img-box {{
    border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; background: #fff; text-align: center;
  }}
  .img-box img {{ max-width: 100%; max-height: 76mm; height: auto; }}
  .img-box.tall img {{ max-height: 84mm; }}
  .img-box.compact img {{ max-height: 52mm; }}
  .cap {{ font-size: 8.4pt; color: #475569; margin-top: 4px; font-weight: 600; }}
  .badge-row {{ display: flex; gap: 10px; flex-wrap: wrap; margin-top: 10px; }}
  .hero-badge {{
    background: rgba(255,255,255,0.14); border: 1px solid rgba(255,255,255,0.28);
    padding: 6px 14px; border-radius: 8px; font-size: 9.8pt;
  }}
</style>
</head>
<body>

<!-- SLIDE 1 (Membre 1) -->
<section class="slide cover">
  <div>
    <div style="font-size:10.5pt; letter-spacing:0.06em; text-transform:uppercase; color:#93c5fd; font-weight:700;">
      USTHB · Faculté d'Informatique · Master 2 IL · Module SIC (2026–2027)
    </div>
    <h1 style="font-size:27pt; line-height:1.18; margin:18px 0 12px; max-width:92%;">
      Gestion des Rendez-vous en Cabinet Médical :<br/>Cartographie As-Is / To-Be &amp; Workflows Bonita
    </h1>
    <p style="font-size:12pt; color:#e2e8f0; max-width:84%; line-height:1.45;">
      Étude appliquée au <strong>Cabinet Médical « El-Amel »</strong> : modélisation BPMN 2.0 sous Bizagi Modeler,
      exécution sous Bonita Studio / Portal et gestion sous Trello / Jira.
    </p>
    <div class="badge-row">
      <div class="hero-badge"><strong>Partie 1 :</strong> CHARANE Mohamed Ilies — Cadrage SI &amp; As-Is</div>
      <div class="hero-badge"><strong>Partie 2 :</strong> SADEDDINE Yacine Red — Processus To-Be (BPMN)</div>
      <div class="hero-badge"><strong>Partie 3 :</strong> AITYOUNES Abdelmalek — Démo Bonita &amp; Trello</div>
    </div>
  </div>
  <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:12px; background:rgba(15,23,42,0.45); padding:12px 16px; border-radius:10px; border:1px solid rgba(255,255,255,0.18);">
    <div><strong style="color:#6ee7b7;">Problème terrain (As-Is)</strong><br/><span style="font-size:9.5pt;">Standard saturé 8h–10h, doublons papier (« bruit »), ~20% de no-shows non prévenus.</span></div>
    <div><strong style="color:#6ee7b7;">Méthode SIC</strong><br/><span style="font-size:9.5pt;">Découpage SP/SOP/SI, SIA/SAI, SIPOC/IGOE, Token &amp; Arity Analysis.</span></div>
    <div><strong style="color:#6ee7b7;">Outils retenus</strong><br/><span style="font-size:9.5pt;">Bizagi Modeler (As-Is/To-Be) · Bonita Studio &amp; Portal · Trello / Jira.</span></div>
  </div>
  <div class="footer"><span>Encadré par Pr. Latifa Mahdaoui</span><span>Slide 1 / 6</span></div>
</section>

<!-- SLIDE 2 (Membre 1) -->
<section class="slide">
  <div class="top-bar">
    <h2>2. Cadrage SIPOC/IGOE, Critique « As-Is » et Décomposition en 3 Processus</h2>
    <span class="part-pill">Partie 1 · Membre 1</span>
  </div>
  <div class="grid-2">
    <div>
      <div class="img-box">
        <img src="{img_asis}" alt="As-Is BPMN" />
        <div class="cap">Cartographie « As-Is » : appels manuels + post-it + registre papier</div>
      </div>
      <div class="card" style="margin-top:8px;">
        <h3>Critique de l'existant &amp; leviers du cours</h3>
        <ul>
          <li><strong>Bruit &amp; pertinence temporelle :</strong> double saisie papier = conflits de créneaux.</li>
          <li><strong>Silos verticaux :</strong> aucune boucle de rappel J-1 → créneaux perdus.</li>
          <li><strong>Cible :</strong> organisation horizontale (3C) + Front Office / Back Office.</li>
        </ul>
      </div>
    </div>
    <div style="display:flex; flex-direction:column; gap:10px;">
      <div class="card">
        <h3>Cadrage SIPOC &amp; IGOE</h3>
        <p><strong>Suppliers :</strong> Patients, Médecins · <strong>Inputs :</strong> Demande, urgence, planning.</p>
        <p><strong>Gouvernance :</strong> Secret médical, retard &lt;15 min, seuil 3 absences, délai J-1 12h.</p>
        <p><strong>Facilitateurs :</strong> BDM Bonita (<code>DemandeRDV</code>), moteur workflow, notifications.</p>
      </div>
      <div class="card">
        <h3>Découpage rigoureux : Token &amp; Arity Analysis</h3>
        <ul>
          <li><strong>P1 (Jeton Demande_RDV) :</strong> Réserver, vérifier règles, gérer exceptions.</li>
          <li><em>Rupture 1:Many (Campagne J-1)</em> ↓</li>
          <li><strong>P2 (Jeton Rappel_PréVisite) :</strong> Rappel J-1, confirmation/annulation, liste FIFO.</li>
          <li><em>Rupture temporelle (Jour J)</em> ↓</li>
          <li><strong>P3 (Jeton Visite_JourJ) :</strong> Accueil/No-Show, consultation, clôture SIAD.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer"><span>Cabinet Médical El-Amel · Méthode SIC (Chapitres I, II &amp; IV)</span><span>Slide 2 / 6</span></div>
</section>

<!-- SLIDE 3 (Membre 2) -->
<section class="slide">
  <div class="top-bar">
    <h2>3. Processus Cibles « To-Be » P1 &amp; P2 (Modélisés en BPMN 2.0)</h2>
    <span class="part-pill p2">Partie 2 · Membre 2</span>
  </div>
  <div class="grid-2">
    <div>
      <div class="img-box">
        <img src="{img_p1}" alt="P1 To-Be" />
        <div class="cap">P1 : Prise et Confirmation de Rendez-vous</div>
      </div>
      <div class="card" style="margin-top:8px;">
        <h3>Points clés de P1 (Programmable vs Humain)</h3>
        <ul>
          <li><strong>Business Rule Task :</strong> contrôle disponibilité + patient bloqué (≥3 absences) + urgence.</li>
          <li><strong>SIA/SAI :</strong> réservation dans BDM Bonita ou inscription liste d'attente FIFO.</li>
          <li><strong>Décision non programmable :</strong> urgence / patient suspendu escaladés vers la Secrétaire.</li>
        </ul>
      </div>
    </div>
    <div>
      <div class="img-box">
        <img src="{img_p2}" alt="P2 To-Be" />
        <div class="cap">P2 : Rappel J-1, Annulation/Report &amp; Réattribution FIFO</div>
      </div>
      <div class="card" style="margin-top:8px;">
        <h3>Points clés de P2 (Événements BPMN 2.0)</h3>
        <ul>
          <li><strong>Timer Start Event :</strong> campagne automatique chaque jour à J-1 (09h00).</li>
          <li><strong>Event-Based Gateway :</strong> attente exclusive entre <em>Confirmation</em>, <em>Annulation</em> ou <em>Timeout 12h</em>.</li>
          <li><strong>Zéro créneau gaspillé :</strong> toute place libérée est immédiatement offerte au 1er en attente.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer"><span>Modèles BPMN 2.0 compatibles Bizagi Modeler &amp; Bonita Studio</span><span>Slide 3 / 6</span></div>
</section>

<!-- SLIDE 4 (Membre 2) -->
<section class="slide">
  <div class="top-bar">
    <h2>4. Processus Cible « To-Be » P3 : Accueil Jour J, Consultation, Clôture et SIAD</h2>
    <span class="part-pill p2">Partie 2 · Membre 2</span>
  </div>
  <div class="img-box tall">
    <img src="{img_p3}" alt="P3 To-Be" />
    <div class="cap">P3 : Coordination horizontale Secrétaire — Médecin — Système BPMS / SIAD</div>
  </div>
  <div class="grid-3" style="margin-top:10px;">
    <div class="card">
      <h3>Accueil &amp; Gestion No-Show</h3>
      <p>Tolérance 15 min. Au-delà : marquage <em>No-Show</em>, compteur incrémenté (suspension à 3 absences) et <em>Terminate End Event</em>.</p>
    </div>
    <div class="card">
      <h3>Consultation &amp; Suivi</h3>
      <p>Le médecin saisit la synthèse clinique et peut pré-planifier un contrôle (ré-invoquant automatiquement P1).</p>
    </div>
    <div class="card">
      <h3>Clôture Parallèle (AND)</h3>
      <p>Exécution simultanée de l'envoi du récapitulatif patient et du calcul des KPIs dans l'entrepôt <strong>SIAD</strong>.</p>
    </div>
  </div>
  <div class="footer"><span>Liaison entre les 3 sous-systèmes : SOP (Accueil/Médecin) ↔ SI/SAI ↔ SP (SIAD)</span><span>Slide 4 / 6</span></div>
</section>

<!-- SLIDE 5 (Membre 3) -->
<section class="slide">
  <div class="top-bar">
    <h2>5. Mise en œuvre sous Bonita BPMS : Modèle BDM, Acteurs &amp; Tests</h2>
    <span class="part-pill p3">Partie 3 · Membre 3</span>
  </div>
  <div class="grid-2">
    <div style="display:flex; flex-direction:column; gap:10px;">
      <div class="card">
        <h3>Les 4 étapes dans Bonita Studio (Chapitre IV)</h3>
        <ul>
          <li><strong>1. Modélisation :</strong> import des schémas BPMN 2.0 (<code>.bpmn</code> → <code>.proc</code>) dans Bonita Studio.</li>
          <li><strong>2. Configuration BDM :</strong> création et déploiement de l'objet <code>DemandeRDV</code> (<code>bom.xml</code>).</li>
          <li><strong>3. Règles &amp; Acteurs :</strong> mapping ACME sur les Lanes + conditions Groovy sur les passerelles XOR.</li>
          <li><strong>4. Exécution &amp; Tests :</strong> lancement dans <strong>Bonita User Application</strong> (<em>Take / Execute / Cases</em>).</li>
        </ul>
      </div>
      <div class="card">
        <h3>Pourquoi Bonita BPMS ?</h3>
        <p>Outil open source recommandé dans le cours : séparation nette entre conception BPMN, données métier (BDM) et exécution des tâches humaines par rôle.</p>
      </div>
    </div>
    <div style="display:flex; flex-direction:column; gap:8px;">
      <div class="img-box compact">
        <img src="{img_bonita_studio}" alt="Bonita Studio P3" />
        <div class="cap">Bonita Studio : processus P3 importé et validé (0 erreur)</div>
      </div>
      <div class="img-box compact">
        <img src="{img_bonita_portal}" alt="Bonita Portal Test" />
        <div class="cap">Bonita User Application (Portal) : exécution des tâches en direct</div>
      </div>
    </div>
  </div>
  <div class="footer"><span>Outils : Bizagi Modeler (As-Is/To-Be) + Bonita Studio &amp; Portal (Workflows &amp; Tests)</span><span>Slide 5 / 6</span></div>
</section>

<!-- SLIDE 6 (Membre 3) -->
<section class="slide">
  <div class="top-bar">
    <h2>6. Scénario de Démonstration (Bonita + Trello/Jira) &amp; Conclusion</h2>
    <span class="part-pill p3">Partie 3 · Membre 3</span>
  </div>
  <div class="grid-2">
    <div style="display:flex; flex-direction:column; gap:10px;">
      <div class="card">
        <h3>Démonstration Live (Bonita &amp; Trello/Jira)</h3>
        <ul>
          <li><strong>1. Bonita Studio :</strong> vue du BDM <code>DemandeRDV</code>, du mapping acteurs et des conditions Groovy.</li>
          <li><strong>2. Bonita Portal (Exécution) :</strong> démarrage d'un cas, prise en charge de la tâche humaine (<em>Take → Execute</em>) et clôture dans <em>Cases / Done tasks</em>.</li>
          <li><strong>3. Trello / Jira :</strong> présentation du tableau Kanban (10 tâches, 4 phases, répartition M1/M2/M3).</li>
        </ul>
      </div>
      <div class="card">
        <h3>Bilan &amp; Perspectives</h3>
        <p>Passage réussi d'un <em>As-Is</em> papier vers 3 processus <em>To-Be</em> exécutables sous Bonita, avec gestion transparente des aides IA dans le rapport (Section 8).</p>
      </div>
    </div>
    <div>
      <div class="img-box">
        <img src="{img_kanban}" alt="Kanban Trello Jira" />
        <div class="cap">Suivi du projet (Trello / Jira) : 10 tâches sur 4 phases</div>
      </div>
      <div class="card" style="margin-top:8px;">
        <h3>Répartition de l'équipe (G2)</h3>
        <p><strong>CHARANE M. Ilies :</strong> Cadrage SI, As-Is, Rapport · <strong>SADEDDINE Y. Red :</strong> Token/Arity, BPMN Bizagi · <strong>AITYOUNES Abdelmalek :</strong> Bonita BDM, Groovy &amp; Tests Portal.</p>
      </div>
    </div>
  </div>
  <div class="footer"><span>Merci de votre attention — Place à la démonstration sous Bonita et Trello/Jira !</span><span>Slide 6 / 6</span></div>
</section>

</body>
</html>
"""


def build_pptx(pptx_path: str) -> None:
    imgs = [
        ("rIdImg1", os.path.join(SCHEMAS_DIR, "bizagi_00_As_Is.png")),
        ("rIdImg2", os.path.join(SCHEMAS_DIR, "bizagi_01_To_Be_P1.png")),
        ("rIdImg3", os.path.join(SCHEMAS_DIR, "bizagi_02_To_Be_P2.png")),
        ("rIdImg4", os.path.join(SCHEMAS_DIR, "bizagi_03_To_Be_P3.png")),
        ("rIdImg5", os.path.join(BONITA_DIR, "bonita_studio_p3.png")),
        ("rIdImg6", os.path.join(BONITA_DIR, "bonita_p1_p3_done_tasks.png")),
        ("rIdImg7", os.path.join(GEST_DIR, "trello_kanban.jpg")),
    ]

    def txt_box(sid: int, name: str, x: int, y: int, cx: int, cy: int, paragraphs: list[tuple[str, int, bool, str]], fill_hex: str | None = None) -> str:
        sp_pr = (
            f'<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom>'
        )
        if fill_hex:
            sp_pr += f'<a:solidFill><a:srgbClr val="{fill_hex}"/></a:solidFill>'
        else:
            sp_pr += '<a:noFill/>'
        sp_pr += '</p:spPr>'

        paras_xml = []
        for text, sz_pt, bold, col in paragraphs:
            b = ' b="1"' if bold else ''
            paras_xml.append(
                f'<a:p><a:r><a:rPr lang="fr-FR" sz="{sz_pt*100}"{b}><a:solidFill><a:srgbClr val="{col}"/></a:solidFill></a:rPr>'
                f'<a:t>{xml_esc(text)}</a:t></a:r></a:p>'
            )
        return (
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'{sp_pr}<p:txBody><a:bodyPr wrap="square"/><a:lstStyle/>{"".join(paras_xml)}</p:txBody></p:sp>'
        )

    def pic_box(sid: int, name: str, rid: str, x: int, y: int, cx: int, cy: int) -> str:
        return (
            f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
        )

    def wrap_slide(shapes_xml: str, bg_hex: str = "FFFFFF") -> str:
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            f'<p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="{bg_hex}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
            f'<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            f'<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            f'{shapes_xml}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
        )

    slides = [
        (
            wrap_slide(
                txt_box(2, "Hdr", 600000, 500000, 11000000, 600000, [("USTHB · Master 2 IL · Module SIC (2026–2027) · Pr. Latifa Mahdaoui", 14, True, "93C5FD")])
                + txt_box(3, "Title", 600000, 1200000, 11000000, 1600000, [
                    ("Gestion des Rendez-vous en Cabinet Médical", 34, True, "FFFFFF"),
                    ("Cartographie As-Is / To-Be (Bizagi) & Workflows Bonita — Cabinet « El-Amel »", 20, False, "E2E8F0"),
                ])
                + txt_box(4, "Team", 600000, 3400000, 11000000, 2200000, [
                    ("Partie 1 — CHARANE Mohamed Ilies : Contexte, Découpage SI, SIPOC/IGOE & Critique As-Is", 16, True, "6EE7B7"),
                    ("Partie 2 — SADEDDINE Yacine Red : Token/Arity Analysis & Processus To-Be (P1, P2, P3)", 16, True, "6EE7B7"),
                    ("Partie 3 — AITYOUNES Abdelmalek : Démo Bonita Studio/Portal & Suivi Trello", 16, True, "6EE7B7"),
                ], fill_hex="1E293B"),
                bg_hex="0F172A",
            ),
            [],
        ),
        (
            wrap_slide(
                txt_box(2, "T2", 400000, 250000, 11300000, 550000, [("2. Cadrage SIPOC/IGOE, Critique « As-Is » & Décomposition", 22, True, "0F52BA")])
                + pic_box(3, "ImgAsIs", "rIdImg1", 400000, 950000, 6200000, 2750000)
                + txt_box(4, "Crit", 400000, 3900000, 6200000, 2400000, [
                    ("Critique de l'As-Is (Registre papier)", 14, True, "B45309"),
                    ("• Goulot sur la secrétaire (appels 8h–10h) et bruit informationnel (post-it).", 12, False, "1E293B"),
                    ("• Aucune boucle de rappel J-1 → ~20% de créneaux perdus (No-Show).", 12, False, "1E293B"),
                    ("• Passage vers une culture horizontale (3C) + Front/Back Office.", 12, False, "1E293B"),
                ], fill_hex="FFFBEB")
                + txt_box(5, "Scope", 6850000, 950000, 4950000, 5350000, [
                    ("Cadrage & Token / Arity Analysis", 15, True, "0F52BA"),
                    ("• SIPOC & IGOE : gouvernance (retard 15m, seuil 3 absences, délai 12h).", 12, False, "1E293B"),
                    ("• P1 (Jeton Demande_RDV) : Prise & Confirmation RDV.", 12, True, "1D4ED8"),
                    ("• Rupture 1:Many (J-1) → P2 (Jeton Rappel_PréVisite).", 12, True, "B45309"),
                    ("• Rupture Jour J → P3 (Jeton Visite_JourJ & SIAD).", 12, True, "0F766E"),
                ], fill_hex="F8FAFC"),
            ),
            [("rIdImg1", imgs[0][1])],
        ),
        (
            wrap_slide(
                txt_box(2, "T3", 400000, 250000, 11300000, 550000, [("3. Processus Cibles « To-Be » P1 & P2 (BPMN 2.0)", 22, True, "0F52BA")])
                + pic_box(3, "ImgP1", "rIdImg2", 400000, 950000, 5600000, 2800000)
                + pic_box(4, "ImgP2", "rIdImg3", 6200000, 950000, 5600000, 2610000)
                + txt_box(5, "TxtP1", 400000, 3950000, 5600000, 2350000, [
                    ("P1 : Prise & Confirmation de RDV", 14, True, "1E40AF"),
                    ("• Business Rule Task : disponibilité + patient bloqué + urgence.", 12, False, "1E293B"),
                    ("• BDM Bonita (DemandeRDV) ou liste d'attente FIFO.", 12, False, "1E293B"),
                    ("• Escalade humaine non programmable vers la Secrétaire.", 12, False, "1E293B"),
                ], fill_hex="EFF6FF")
                + txt_box(6, "TxtP2", 6200000, 3950000, 5600000, 2350000, [
                    ("P2 : Rappel J-1 & Réattribution", 14, True, "92400E"),
                    ("• Timer Start Event à J-1 (09h00).", 12, False, "1E293B"),
                    ("• Event-Based Gateway : Confirme / Annule / Timeout 12h.", 12, False, "1E293B"),
                    ("• Promotion automatique du 1er patient en liste d'attente.", 12, False, "1E293B"),
                ], fill_hex="FFFBEB"),
            ),
            [("rIdImg2", imgs[1][1]), ("rIdImg3", imgs[2][1])],
        ),
        (
            wrap_slide(
                txt_box(2, "T4", 400000, 250000, 11300000, 550000, [("4. Processus Cible « To-Be » P3 : Accueil, Consultation & SIAD", 22, True, "0F52BA")])
                + pic_box(3, "ImgP3", "rIdImg4", 800000, 900000, 10500000, 4200000)
                + txt_box(4, "TxtP3", 400000, 5250000, 11300000, 1200000, [
                    ("• Accueil Secrétaire (<15 min) vs No-Show (compteur absences + Terminate End Event).", 12, False, "1E293B"),
                    ("• Consultation Médecin + pré-planification contrôle (appel P1) + Parallel Gateway (KPIs SIAD & Récapitulatif).", 12, False, "1E293B"),
                ], fill_hex="F0FDFA"),
            ),
            [("rIdImg4", imgs[3][1])],
        ),
        (
            wrap_slide(
                txt_box(2, "T5", 400000, 250000, 11300000, 550000, [("5. Mise en œuvre sous Bonita Studio & Bonita Portal", 22, True, "0F52BA")])
                + txt_box(3, "Txt5", 400000, 950000, 5400000, 5350000, [
                    ("Les 4 étapes dans Bonita (Chapitre IV)", 15, True, "0F52BA"),
                    ("1. Modélisation : import BPMN 2.0 (.bpmn → .proc).", 12, False, "1E293B"),
                    ("2. BDM : création et déploiement de DemandeRDV (bom.xml).", 12, False, "1E293B"),
                    ("3. Configuration : acteurs ACME + conditions Groovy XOR.", 12, False, "1E293B"),
                    ("4. Exécution : tests des tâches dans Bonita User Application.", 12, False, "1E293B"),
                    ("Choix Bonita : open source, standard BPMN 2.0, séparation rôles/données.", 12, True, "0F766E"),
                ], fill_hex="F8FAFC")
                + pic_box(4, "ImgBS", "rIdImg5", 6050000, 950000, 5750000, 2600000)
                + pic_box(5, "ImgBP", "rIdImg6", 6050000, 3700000, 5750000, 2600000),
            ),
            [("rIdImg5", imgs[4][1]), ("rIdImg6", imgs[5][1])],
        ),
        (
            wrap_slide(
                txt_box(2, "T6", 400000, 250000, 11300000, 550000, [("6. Démonstration (Bonita + Trello/Jira) & Conclusion", 22, True, "0F52BA")])
                + txt_box(3, "Demo", 400000, 950000, 5400000, 5350000, [
                    ("Démonstration Live dans les outils", 15, True, "92400E"),
                    ("1. Bonita Studio : BDM DemandeRDV, acteurs & conditions Groovy.", 12, False, "1E293B"),
                    ("2. Bonita Portal : exécution en direct (Take → Execute → Cases).", 12, False, "1E293B"),
                    ("3. Trello / Jira : suivi des 10 tâches sur 4 phases.", 12, False, "1E293B"),
                    ("Conclusion : passage réussi d'un As-Is papier vers 3 To-Be exécutables.", 12, True, "0F52BA"),
                ], fill_hex="FFFBEB")
                + pic_box(4, "ImgKB", "rIdImg7", 6050000, 950000, 5750000, 2450000)
                + txt_box(5, "Team6", 6050000, 3600000, 5750000, 2700000, [
                    ("Répartition de l'équipe (Trello — Groupe 2)", 14, True, "0F52BA"),
                    ("• CHARANE Mohamed Ilies : Cadrage SI, As-Is, Rapport.", 12, False, "1E293B"),
                    ("• SADEDDINE Yacine Red : Token/Arity, BPMN Bizagi.", 12, False, "1E293B"),
                    ("• AITYOUNES Abdelmalek : Bonita Studio/Portal & Tests.", 12, False, "1E293B"),
                ], fill_hex="F8FAFC"),
            ),
            [("rIdImg7", imgs[6][1])],
        ),
    ]

    pres_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rIdMaster"/></p:sldMasterIdLst>'
        '<p:sldIdLst>'
        + "".join(f'<p:sldId id="{256+i}" r:id="rIdSld{i}"/>' for i in range(1, len(slides) + 1))
        + '</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>'
    )
    pres_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rIdMaster" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
        + "".join(f'<Relationship Id="rIdSld{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>' for i in range(1, len(slides) + 1))
        + '</Relationships>'
    )
    master_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr/></p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
        '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rIdLayout"/></p:sldLayoutIdLst></p:sldMaster>'
    )
    master_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rIdLayout" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        '</Relationships>'
    )
    layout_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank">'
        '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr/></p:spTree></p:cSld></p:sldLayout>'
    )
    layout_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rIdM" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
        '</Relationships>'
    )
    ct_slides = "".join(
        f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for i in range(1, len(slides) + 1)
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.presentationml.relationships"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Default Extension="jpg" ContentType="image/jpeg"/>'
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
        f'{ct_slides}</Types>'
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
        '</Relationships>'
    )

    with zipfile.ZipFile(pptx_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("ppt/presentation.xml", pres_xml)
        z.writestr("ppt/_rels/presentation.xml.rels", pres_rels)
        z.writestr("ppt/slideMasters/slideMaster1.xml", master_xml)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", master_rels)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", layout_xml)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", layout_rels)
        for idx, (sxml, simgs) in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{idx}.xml", sxml)
            rel_items = ['<Relationship Id="rIdL" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>']
            for rid, ipath in simgs:
                mname = os.path.basename(ipath)
                rel_items.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{mname}"/>')
                if f"ppt/media/{mname}" not in z.namelist():
                    z.write(ipath, f"ppt/media/{mname}")
            z.writestr(
                f"ppt/slides/_rels/slide{idx}.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                + "".join(rel_items)
                + "</Relationships>",
            )


def build_script_pdf(md_path: str, pdf_path: str) -> int:
    with open(md_path, "r", encoding="utf-8") as f:
        md = f.read()
    lines_html = []
    for raw in md.splitlines():
        s = raw.strip()
        if s.startswith("# "):
            lines_html.append(f"<h1>{xml_esc(s[2:])}</h1>")
        elif s.startswith("## "):
            lines_html.append(f"<h2>{xml_esc(s[3:])}</h2>")
        elif s.startswith("### "):
            lines_html.append(f"<h3>{xml_esc(s[4:])}</h3>")
        elif s.startswith("> "):
            lines_html.append(f"<blockquote>{xml_esc(s[2:])}</blockquote>")
        elif s.startswith("- "):
            lines_html.append(f"<p class='bul'>• {xml_esc(s[2:])}</p>")
        elif s == "---":
            lines_html.append("<hr/>")
        elif s:
            lines_html.append(f"<p>{xml_esc(s)}</p>")
    html_str = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><style>
      @page {{ size: A4; margin: 15mm; }}
      body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 9.8pt; line-height: 1.45; color: #1e293b; }}
      h1 {{ font-size: 16pt; color: #0f52ba; margin: 0 0 8px; border-bottom: 2px solid #cbd5e1; padding-bottom: 4px; }}
      h2 {{ font-size: 12pt; color: #0f172a; background: #eff6ff; padding: 5px 10px; border-left: 4px solid #0f52ba; margin: 14px 0 6px; }}
      h3 {{ font-size: 10.3pt; color: #0f766e; margin: 8px 0 4px; }}
      blockquote {{ background: #fffbeb; border-left: 3.5px solid #d97706; margin: 6px 0; padding: 6px 10px; font-size: 9.2pt; color: #78350f; }}
      p {{ margin: 0 0 6px; text-align: justify; }}
      p.bul {{ padding-left: 12px; margin-bottom: 3px; }}
      hr {{ border: none; border-top: 1px dashed #cbd5e1; margin: 10px 0; }}
    </style></head><body>{''.join(lines_html)}</body></html>"""
    return chrome_pdf(html_str, pdf_path)


def main():
    slides_html = build_slides_html()
    with open(os.path.join(SRC_DIR, "slides.html"), "w", encoding="utf-8") as f:
        f.write(slides_html)
    pdf_pres = os.path.join(PRES_DIR, "Presentation_SIC_RDV_Cabinet.pdf")
    n_pages = chrome_pdf(slides_html, pdf_pres)
    pptx_pres = os.path.join(PRES_DIR, "Presentation_SIC_RDV_Cabinet.pptx")
    build_pptx(pptx_pres)
    script_md = os.path.join(PRES_DIR, "Script_Video_3_Personnes.md")
    script_pdf = os.path.join(PRES_DIR, "Script_Video_3_Personnes.pdf")
    if os.path.exists(script_md):
        build_script_pdf(script_md, script_pdf)
    print(f"Presentation PDF ({n_pages} slides) : {pdf_pres}")
    print(f"Presentation PPTX : {pptx_pres}")


if __name__ == "__main__":
    main()
