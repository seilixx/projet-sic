# -*- coding: utf-8 -*-
"""Génère le diagramme simple d'articulation des 3 processus (Cartographie globale)."""

import os
import shutil
import subprocess
import tempfile

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 330" width="980" height="330" style="background:#FFFFFF">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.2 L 10 5 L 0 8.8 z" fill="#334E68"/>
    </marker>
  </defs>

  <!-- Flèche boucle retour en haut : P3 -> P1 -->
  <path d="M 818 125 L 818 48 L 152 48 L 152 125" fill="none" stroke="#334E68" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="485" y="36" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-style="italic" fill="#486581">
    RDV de contrôle prescrit par le médecin : ré-invocation de P1
  </text>

  <!-- Flèche directe en bas : P1 -> P3 -->
  <path d="M 152 205 L 152 278 L 818 278 L 818 205" fill="none" stroke="#334E68" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="485" y="298" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-style="italic" fill="#486581">
    RDV le jour même ou urgence insérée sur plage tampon : passage direct à l'accueil
  </text>

  <!-- Flèche P1 -> P2 -->
  <line x1="265" y1="165" x2="375" y2="165" stroke="#334E68" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="320" y="153" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" font-style="italic" fill="#486581">
    RDV fixé (J-1)
  </text>

  <!-- Flèche P2 -> P3 -->
  <line x1="595" y1="165" x2="705" y2="165" stroke="#334E68" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="650" y="138" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" font-style="italic" fill="#486581">
    RDV confirmé
  </text>
  <text x="650" y="154" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" font-style="italic" fill="#486581">
    ou réattribué
  </text>

  <!-- Boîte P1 -->
  <rect x="40" y="125" width="225" height="80" rx="11" ry="11" fill="#F0F5FA" stroke="#243B53" stroke-width="2"/>
  <text x="152.5" y="158" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700" fill="#102A43">
    P1 — Prise de RDV
  </text>
  <text x="152.5" y="182" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" fill="#486581">
    Règles BDM, FIFO, exception
  </text>

  <!-- Boîte P2 -->
  <rect x="375" y="125" width="220" height="80" rx="11" ry="11" fill="#F0F5FA" stroke="#243B53" stroke-width="2"/>
  <text x="485" y="158" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700" fill="#102A43">
    P2 — Suivi &amp; Rappel J-1
  </text>
  <text x="485" y="182" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" fill="#486581">
    Rappel, annulation, FIFO
  </text>

  <!-- Boîte P3 -->
  <rect x="705" y="125" width="235" height="80" rx="11" ry="11" fill="#F0F5FA" stroke="#243B53" stroke-width="2"/>
  <text x="822.5" y="158" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700" fill="#102A43">
    P3 — Accueil &amp; Consultation
  </text>
  <text x="822.5" y="182" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12.5" fill="#486581">
    Accueil, No-Show, SIAD
  </text>
</svg>
"""


def main():
    svg_path = os.path.join(OUT_DIR, "00_Cartographie_Globale_3_Processus.svg")
    png_path = os.path.join(OUT_DIR, "00_Cartographie_Globale_3_Processus.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(SVG)

    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome):
        chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    tmp_html = png_path + ".tmp.html"
    prof = tempfile.mkdtemp(prefix="cg_", dir=OUT_DIR)
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html><body style="margin:0;padding:0;background:#fff;overflow:hidden">{SVG}</body></html>')
    try:
        subprocess.run(
            [chrome, "--headless", "--disable-gpu", "--no-sandbox", f"--user-data-dir={prof}", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=980,330", f"--screenshot={png_path}", "file:///" + tmp_html.replace("\\", "/")],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)
        shutil.rmtree(prof, ignore_errors=True)
    print("Generated:", svg_path, png_path)


if __name__ == "__main__":
    main()
