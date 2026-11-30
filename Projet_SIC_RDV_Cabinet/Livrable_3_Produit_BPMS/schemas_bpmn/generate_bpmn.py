# -*- coding: utf-8 -*-
"""
Générateur des schémas BPMN 2.0 (XML standard .bpmn + SVG haute résolution)
conforme au guide BPMN2-SymbolsSummary.pdf (USTHB - Module SIC).

Produit 4 modèles :
  00_As_Is_Gestion_RDV_Papier
  01_To_Be_Prise_Confirmation_RDV
  02_To_Be_Rappel_Annulation_Report_RDV
  03_To_Be_Accueil_Consultation_Cloture
"""

import os
import html
import subprocess
import xml.etree.ElementTree as ET

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Palette & géométrie BPMN 2.0 fidèle au cours
# ---------------------------------------------------------------------------
COLORS = {
    "pool_bg": "#FFFFFF",
    "pool_header": "#EBF2FA",
    "pool_stroke": "#334155",
    "lane_stroke": "#94A3B8",
    "task_bg": "#F8FAFC",
    "task_stroke": "#1E40AF",
    "task_manual_bg": "#FFFBEB",
    "task_manual_stroke": "#B45309",
    "start_fill": "#ECFDF5",
    "start_stroke": "#059669",
    "inter_fill": "#FFFBEB",
    "inter_stroke": "#D97706",
    "end_fill": "#FEF2F2",
    "end_stroke": "#DC2626",
    "gw_fill": "#FEFCE8",
    "gw_stroke": "#CA8A04",
    "data_fill": "#F1F5F9",
    "data_stroke": "#475569",
    "seq_stroke": "#1E293B",
    "msg_stroke": "#0369A1",
    "assoc_stroke": "#64748B",
    "text": "#0F172A",
    "muted": "#475569",
    "title": "#0F172A",
}


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def wrap_text(text: str, max_chars: int = 16) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= max_chars:
            cur = f"{cur} {w}".strip()
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def render_task_icon(kind: str, x: float, y: float) -> str:
    ix, iy = x + 6, y + 5
    if kind == "userTask":
        return (
            f'<g stroke="#1E40AF" fill="none" stroke-width="1.2">'
            f'<circle cx="{ix+6}" cy="{iy+4}" r="2.8"/>'
            f'<path d="M{ix+1.5},{iy+11.5} C{ix+1.5},{iy+8} {ix+10.5},{iy+8} {ix+10.5},{iy+11.5}"/>'
            f'</g>'
        )
    if kind == "serviceTask":
        return (
            f'<g stroke="#1E40AF" fill="none" stroke-width="1.2">'
            f'<circle cx="{ix+6}" cy="{iy+6}" r="3.2"/>'
            f'<circle cx="{ix+6}" cy="{iy+6}" r="5.2" stroke-dasharray="1.8 1.5"/>'
            f'</g>'
        )
    if kind == "scriptTask":
        return (
            f'<g stroke="#1E40AF" fill="none" stroke-width="1.2">'
            f'<path d="M{ix+3},{iy+2} L{ix+10},{iy+2} C{ix+11.5},{iy+2} {ix+11.5},{iy+5} {ix+10},{iy+5} '
            f'L{ix+9},{iy+5} L{ix+9},{iy+11} L{ix+2},{iy+11} L{ix+2},{iy+3.5} Z"/>'
            f'<line x1="{ix+4}" y1="{iy+7}" x2="{ix+7.5}" y2="{iy+7}"/>'
            f'<line x1="{ix+4}" y1="{iy+9}" x2="{ix+7.5}" y2="{iy+9}"/>'
            f'</g>'
        )
    if kind == "businessRuleTask":
        return (
            f'<g stroke="#1E40AF" fill="none" stroke-width="1.1">'
            f'<rect x="{ix+1}" y="{iy+2}" width="11" height="9" rx="1"/>'
            f'<rect x="{ix+1}" y="{iy+2}" width="11" height="3" fill="#DBEAFE"/>'
            f'<line x1="{ix+4.5}" y1="{iy+5}" x2="{ix+4.5}" y2="{iy+11}"/>'
            f'<line x1="{ix+1}" y1="{iy+8}" x2="{ix+12}" y2="{iy+8}"/>'
            f'</g>'
        )
    if kind == "sendTask":
        return (
            f'<g stroke="#1E40AF" fill="#1E40AF" stroke-width="1.1">'
            f'<rect x="{ix+1}" y="{iy+2.5}" width="11" height="7.5" rx="1"/>'
            f'<path d="M{ix+1},{iy+2.5} L{ix+6.5},{iy+6.8} L{ix+12},{iy+2.5}" fill="none" stroke="#FFFFFF"/>'
            f'</g>'
        )
    if kind == "receiveTask":
        return (
            f'<g stroke="#1E40AF" fill="#FFFFFF" stroke-width="1.2">'
            f'<rect x="{ix+1}" y="{iy+2.5}" width="11" height="7.5" rx="1"/>'
            f'<path d="M{ix+1},{iy+2.5} L{ix+6.5},{iy+6.8} L{ix+12},{iy+2.5}" fill="none"/>'
            f'</g>'
        )
    if kind == "manualTask":
        return (
            f'<g stroke="#B45309" fill="none" stroke-width="1.15">'
            f'<path d="M{ix+2},{iy+7} L{ix+2},{iy+4.5} M{ix+4.5},{iy+7} L{ix+4.5},{iy+2.5} '
            f'M{ix+7},{iy+7} L{ix+7},{iy+2.5} M{ix+9.5},{iy+7} L{ix+9.5},{iy+4} '
            f'M{ix+2},{iy+7} C{ix+2},{iy+10.5} {ix+10.5},{iy+10.5} {ix+10.5},{iy+7} L{ix+10.5},{iy+5.5}"/>'
            f'</g>'
        )
    return ""


def render_event_marker(marker: str, cx: float, cy: float, filled: bool = False, stroke: str = "#059669") -> str:
    if marker == "message":
        fill_c = stroke if filled else "none"
        inner_s = "#FFFFFF" if filled else stroke
        return (
            f'<g stroke="{stroke}" fill="{fill_c}" stroke-width="1.3">'
            f'<rect x="{cx-7}" y="{cy-5}" width="14" height="10" rx="1"/>'
            f'<path d="M{cx-7},{cy-5} L{cx},{cy+0.8} L{cx+7},{cy-5}" fill="none" stroke="{inner_s}"/>'
            f'</g>'
        )
    if marker == "timer":
        return (
            f'<g stroke="{stroke}" fill="none" stroke-width="1.3">'
            f'<circle cx="{cx}" cy="{cy}" r="7"/>'
            f'<path d="M{cx},{cy-4.5} L{cx},{cy} L{cx+3.5},{cy+1.8}"/>'
            f'</g>'
        )
    if marker == "terminate":
        return f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="{stroke}"/>'
    return ""


def render_node_svg(node: dict) -> str:
    t = node["type"]
    x, y = node["x"], node["y"]
    w, h = node["w"], node["h"]
    label = node.get("name", "")
    parts = []

    if t in ("task", "userTask", "serviceTask", "scriptTask", "businessRuleTask", "sendTask", "receiveTask", "manualTask"):
        is_manual = (t == "manualTask")
        bg = COLORS["task_manual_bg"] if is_manual else COLORS["task_bg"]
        st = COLORS["task_manual_stroke"] if is_manual else COLORS["task_stroke"]
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" ry="8" '
            f'fill="{bg}" stroke="{st}" stroke-width="1.6"/>'
        )
        parts.append(render_task_icon(t, x, y))
        lines = wrap_text(label, max_chars=17)
        line_h = 13
        start_y = y + h / 2 - (len(lines) - 1) * line_h / 2 + 5
        for i, ln in enumerate(lines):
            parts.append(
                f'<text x="{x + w/2}" y="{start_y + i*line_h}" text-anchor="middle" '
                f'font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="600" fill="{COLORS["text"]}">{esc(ln)}</text>'
            )

    elif t == "startEvent":
        cx, cy = x + w / 2, y + h / 2
        r = w / 2
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{COLORS["start_fill"]}" stroke="{COLORS["start_stroke"]}" stroke-width="2"/>')
        if node.get("marker"):
            parts.append(render_event_marker(node["marker"], cx, cy, filled=False, stroke=COLORS["start_stroke"]))
        if label:
            lines = wrap_text(label, 18)
            for i, ln in enumerate(lines):
                parts.append(
                    f'<text x="{cx}" y="{y + h + 13 + i*12}" text-anchor="middle" '
                    f'font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="{COLORS["text"]}">{esc(ln)}</text>'
                )

    elif t in ("intermediateCatchEvent", "intermediateThrowEvent"):
        cx, cy = x + w / 2, y + h / 2
        r = w / 2
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{COLORS["inter_fill"]}" stroke="{COLORS["inter_stroke"]}" stroke-width="1.6"/>')
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r-3.2}" fill="none" stroke="{COLORS["inter_stroke"]}" stroke-width="1.4"/>')
        if node.get("marker"):
            filled = (t == "intermediateThrowEvent")
            parts.append(render_event_marker(node["marker"], cx, cy, filled=filled, stroke=COLORS["inter_stroke"]))
        if label:
            lines = wrap_text(label, 18)
            dy = node.get("label_dy", h + 13)
            for i, ln in enumerate(lines):
                parts.append(
                    f'<text x="{cx}" y="{y + dy + i*12}" text-anchor="middle" '
                    f'font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="{COLORS["text"]}">{esc(ln)}</text>'
                )

    elif t == "endEvent":
        cx, cy = x + w / 2, y + h / 2
        r = w / 2
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{COLORS["end_fill"]}" stroke="{COLORS["end_stroke"]}" stroke-width="3.2"/>')
        if node.get("marker"):
            parts.append(render_event_marker(node["marker"], cx, cy, filled=True, stroke=COLORS["end_stroke"]))
        if label:
            lines = wrap_text(label, 18)
            for i, ln in enumerate(lines):
                parts.append(
                    f'<text x="{cx}" y="{y + h + 13 + i*12}" text-anchor="middle" '
                    f'font-family="Segoe UI, Arial, sans-serif" font-size="10" fill="{COLORS["text"]}">{esc(ln)}</text>'
                )

    elif t in ("exclusiveGateway", "parallelGateway", "eventBasedGateway"):
        cx, cy = x + w / 2, y + h / 2
        pts = f"{cx},{y} {x+w},{cy} {cx},{y+h} {x},{cy}"
        parts.append(f'<polygon points="{pts}" fill="{COLORS["gw_fill"]}" stroke="{COLORS["gw_stroke"]}" stroke-width="1.8"/>')
        if t == "exclusiveGateway":
            parts.append(
                f'<g stroke="#92400E" stroke-width="2.4" stroke-linecap="round">'
                f'<line x1="{cx-6}" y1="{cy-6}" x2="{cx+6}" y2="{cy+6}"/>'
                f'<line x1="{cx+6}" y1="{cy-6}" x2="{cx-6}" y2="{cy+6}"/>'
                f'</g>'
            )
        elif t == "parallelGateway":
            parts.append(
                f'<g stroke="#92400E" stroke-width="2.6" stroke-linecap="round">'
                f'<line x1="{cx}" y1="{cy-8}" x2="{cx}" y2="{cy+8}"/>'
                f'<line x1="{cx-8}" y1="{cy}" x2="{cx+8}" y2="{cy}"/>'
                f'</g>'
            )
        elif t == "eventBasedGateway":
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="#92400E" stroke-width="1.3"/>')
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="8.5" fill="none" stroke="#92400E" stroke-width="1.2"/>')
            # pentagon inside
            pent = (
                f"{cx},{cy-6} {cx+5.7},{cy-1.8} {cx+3.5},{cy+5} "
                f"{cx-3.5},{cy+5} {cx-5.7},{cy-1.8}"
            )
            parts.append(f'<polygon points="{pent}" fill="none" stroke="#92400E" stroke-width="1.3"/>')
        if label:
            lines = wrap_text(label, 18)
            if node.get("label_pos"):
                lx, ly = node["label_pos"]
                for i, ln in enumerate(lines):
                    parts.append(
                        f'<text x="{lx}" y="{ly + i*12}" text-anchor="middle" '
                        f'font-family="Segoe UI, Arial, sans-serif" font-size="10" font-weight="600" fill="{COLORS["text"]}">{esc(ln)}</text>'
                    )
            else:
                dy = node.get("label_dy", h + 13)
                for i, ln in enumerate(lines):
                    parts.append(
                        f'<text x="{cx}" y="{y + dy + i*12}" text-anchor="middle" '
                        f'font-family="Segoe UI, Arial, sans-serif" font-size="10" font-weight="600" fill="{COLORS["text"]}">{esc(ln)}</text>'
                    )

    elif t == "dataObject":
        fold = 10
        path = f"M{x},{y} L{x+w-fold},{y} L{x+w},{y+fold} L{x+w},{y+h} L{x},{y+h} Z"
        parts.append(f'<path d="{path}" fill="{COLORS["data_fill"]}" stroke="{COLORS["data_stroke"]}" stroke-width="1.4"/>')
        parts.append(f'<path d="M{x+w-fold},{y} L{x+w-fold},{y+fold} L{x+w},{y+fold}" fill="none" stroke="{COLORS["data_stroke"]}" stroke-width="1.2"/>')
        lines = wrap_text(label, 14)
        for i, ln in enumerate(lines):
            parts.append(
                f'<text x="{x + w/2}" y="{y + h + 12 + i*11}" text-anchor="middle" '
                f'font-family="Segoe UI, Arial, sans-serif" font-size="9.5" fill="{COLORS["muted"]}">{esc(ln)}</text>'
            )

    elif t == "dataStore":
        parts.append(
            f'<path d="M{x},{y+7} L{x},{y+h-7} A{w/2},7 0 0,0 {x+w},{y+h-7} L{x+w},{y+7} Z" '
            f'fill="{COLORS["data_fill"]}" stroke="{COLORS["data_stroke"]}" stroke-width="1.4"/>'
        )
        parts.append(f'<ellipse cx="{x+w/2}" cy="{y+7}" rx="{w/2}" ry="7" fill="#E2E8F0" stroke="{COLORS["data_stroke"]}" stroke-width="1.4"/>')
        parts.append(f'<path d="M{x},{y+13} A{w/2},6 0 0,0 {x+w},{y+13}" fill="none" stroke="{COLORS["data_stroke"]}" stroke-width="1.1"/>')
        lines = wrap_text(label, 18)
        for i, ln in enumerate(lines):
            parts.append(
                f'<text x="{x + w/2}" y="{y + h + 13 + i*11}" text-anchor="middle" '
                f'font-family="Segoe UI, Arial, sans-serif" font-size="9.5" font-weight="600" fill="{COLORS["muted"]}">{esc(ln)}</text>'
            )

    elif t == "annotation":
        parts.append(f'<path d="M{x+10},{y} L{x},{y} L{x},{y+h} L{x+10},{y+h}" fill="none" stroke="{COLORS["assoc_stroke"]}" stroke-width="1.5"/>')
        lines = wrap_text(label, 28)
        for i, ln in enumerate(lines):
            parts.append(
                f'<text x="{x+8}" y="{y+14+i*12}" font-family="Segoe UI, Arial, sans-serif" '
                f'font-size="9.5" font-style="italic" fill="{COLORS["muted"]}">{esc(ln)}</text>'
            )

    return "\n".join(parts)


def render_edge_svg(edge: dict) -> str:
    pts = edge["points"]
    d = "M " + " L ".join(f"{px},{py}" for px, py in pts)
    kind = edge.get("type", "sequenceFlow")
    parts = []
    if kind == "sequenceFlow":
        parts.append(f'<path d="{d}" fill="none" stroke="{COLORS["seq_stroke"]}" stroke-width="1.6" marker-end="url(#arrow-seq)"/>')
    elif kind == "messageFlow":
        parts.append(
            f'<path d="{d}" fill="none" stroke="{COLORS["msg_stroke"]}" stroke-width="1.5" '
            f'stroke-dasharray="6 4" marker-start="url(#circle-msg)" marker-end="url(#arrow-msg)"/>'
        )
    elif kind == "association":
        parts.append(f'<path d="{d}" fill="none" stroke="{COLORS["assoc_stroke"]}" stroke-width="1.3" stroke-dasharray="2.5 3.5"/>')

    if edge.get("name"):
        lx, ly = edge.get("label_pos", ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2 - 6))
        color = COLORS["msg_stroke"] if kind == "messageFlow" else COLORS["text"]
        parts.append(
            f'<rect x="{lx - len(edge["name"])*3 - 4}" y="{ly - 10}" width="{len(edge["name"])*6 + 8}" height="14" '
            f'rx="3" fill="#FFFFFF" fill-opacity="0.88"/>'
        )
        parts.append(
            f'<text x="{lx}" y="{ly}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="9.5" font-weight="600" fill="{color}">{esc(edge["name"])}</text>'
        )
    return "\n".join(parts)


def build_svg(model: dict) -> str:
    w, h = model["width"], model["height"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="background:#FFFFFF">',
        "<defs>",
        '  <marker id="arrow-seq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">',
        f'    <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="{COLORS["seq_stroke"]}"/>',
        "  </marker>",
        '  <marker id="arrow-msg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">',
        f'    <path d="M 0 1.5 L 9.5 5 L 0 8.5 z" fill="#FFFFFF" stroke="{COLORS["msg_stroke"]}" stroke-width="1.4"/>',
        "  </marker>",
        '  <marker id="circle-msg" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6">',
        f'    <circle cx="5" cy="5" r="3.5" fill="#FFFFFF" stroke="{COLORS["msg_stroke"]}" stroke-width="1.5"/>',
        "  </marker>",
        "</defs>",
        f'<text x="20" y="26" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700" fill="{COLORS["title"]}">{esc(model["title"])}</text>',
        f'<text x="20" y="43" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="{COLORS["muted"]}">{esc(model["subtitle"])}</text>',
    ]

    # Pools and Lanes
    for pool in model["pools"]:
        px, py, pw, ph = pool["x"], pool["y"], pool["w"], pool["h"]
        out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{COLORS["pool_bg"]}" stroke="{COLORS["pool_stroke"]}" stroke-width="1.8"/>')
        out.append(f'<rect x="{px}" y="{py}" width="32" height="{ph}" fill="{COLORS["pool_header"]}" stroke="{COLORS["pool_stroke"]}" stroke-width="1.8"/>')
        out.append(
            f'<text x="{px+20}" y="{py + ph/2}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
            f'font-size="12" font-weight="700" fill="{COLORS["pool_stroke"]}" transform="rotate(-90 {px+20} {py+ph/2})">{esc(pool["name"])}</text>'
        )
        if pool.get("blackbox"):
            out.append(
                f'<text x="{px + 32 + (pw-32)/2}" y="{py + ph/2 + 4}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
                f'font-size="11.5" font-style="italic" fill="{COLORS["muted"]}">{esc(pool.get("blackbox_note", "Participant externe (Boîte noire)"))}</text>'
            )
        for lane in pool.get("lanes", []):
            lx, ly, lw, lh = lane["x"], lane["y"], lane["w"], lane["h"]
            out.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" fill="none" stroke="{COLORS["lane_stroke"]}" stroke-width="1.1"/>')
            out.append(f'<rect x="{lx}" y="{ly}" width="28" height="{lh}" fill="#F8FAFC" stroke="{COLORS["lane_stroke"]}" stroke-width="1.1"/>')
            out.append(
                f'<text x="{lx+18}" y="{ly + lh/2}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
                f'font-size="10.5" font-weight="600" fill="{COLORS["text"]}" transform="rotate(-90 {lx+18} {ly+lh/2})">{esc(lane["name"])}</text>'
            )

    for edge in model["edges"]:
        out.append(render_edge_svg(edge))
    for node in model["nodes"]:
        out.append(render_node_svg(node))

    # Mini légende discrète en bas à droite
    ly = h - 14
    out.append(
        f'<text x="{w-16}" y="{ly}" text-anchor="end" font-family="Segoe UI, Arial, sans-serif" '
        f'font-size="9.5" fill="{COLORS["muted"]}">Notation BPMN 2.0 conforme au guide USTHB — Trait plein : Flux de séquence | Pointillés : Flux de message | Doubles cercles : Événements intermédiaires</text>'
    )
    out.append("</svg>")
    return "\n".join(out)


def build_bpmn_xml(model: dict) -> str:
    """Construit un fichier XML BPMN 2.0 standard ouvrable dans Camunda / Heflo / Bizagi / bpmn.io."""
    NS = {
        "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
        "dc": "http://www.omg.org/spec/DD/20100524/DC",
        "di": "http://www.omg.org/spec/DD/20100524/DI",
    }
    for prefix, uri in NS.items():
        ET.register_namespace(prefix, uri)

    defs = ET.Element(f"{{{NS['bpmn']}}}definitions", {
        "id": f"Definitions_{model['id']}",
        "targetNamespace": "http://usthb.dz/sic/cabinet-medical",
        "exporter": "SIC-BPMN-Generator",
        "exporterVersion": "2.0",
    })
    collab = ET.SubElement(defs, f"{{{NS['bpmn']}}}collaboration", {"id": f"Collab_{model['id']}"})

    nodes_by_id = {n["id"]: n for n in model["nodes"]}

    for pool in model["pools"]:
        pid = f"Process_{pool['id']}"
        part_attrs = {"id": pool["id"], "name": pool["name"]}
        if not pool.get("blackbox"):
            part_attrs["processRef"] = pid
        ET.SubElement(collab, f"{{{NS['bpmn']}}}participant", part_attrs)

        if not pool.get("blackbox"):
            proc = ET.SubElement(defs, f"{{{NS['bpmn']}}}process", {"id": pid, "isExecutable": "true"})
            if pool.get("lanes"):
                lset = ET.SubElement(proc, f"{{{NS['bpmn']}}}laneSet", {"id": f"LaneSet_{pool['id']}"})
                for lane in pool["lanes"]:
                    le = ET.SubElement(lset, f"{{{NS['bpmn']}}}lane", {"id": lane["id"], "name": lane["name"]})
                    for nid in lane.get("nodes", []):
                        if nodes_by_id[nid]["type"] in ("dataObject", "dataStore", "annotation"):
                            continue
                        ref = ET.SubElement(le, f"{{{NS['bpmn']}}}flowNodeRef")
                        ref.text = nid

            # Elements belonging to this pool
            pool_node_ids = set()
            for lane in pool.get("lanes", []):
                pool_node_ids.update(lane.get("nodes", []))
            if not pool.get("lanes"):
                pool_node_ids.update(pool.get("nodes", []))

            for nid in pool_node_ids:
                n = nodes_by_id[nid]
                nt = n["type"]
                if nt in ("dataObject", "dataStore", "annotation"):
                    continue
                tag = nt
                el = ET.SubElement(proc, f"{{{NS['bpmn']}}}{tag}", {"id": nid, "name": n.get("name", "")})
                if n.get("marker") == "message":
                    ET.SubElement(el, f"{{{NS['bpmn']}}}messageEventDefinition", {"id": f"MsgDef_{nid}"})
                elif n.get("marker") == "timer":
                    ET.SubElement(el, f"{{{NS['bpmn']}}}timerEventDefinition", {"id": f"TimerDef_{nid}"})
                elif n.get("marker") == "terminate":
                    ET.SubElement(el, f"{{{NS['bpmn']}}}terminateEventDefinition", {"id": f"TermDef_{nid}"})

            for edge in model["edges"]:
                if edge.get("type", "sequenceFlow") == "sequenceFlow" and edge.get("pool") == pool["id"]:
                    attrs = {
                        "id": edge["id"],
                        "sourceRef": edge["source"],
                        "targetRef": edge["target"],
                    }
                    if edge.get("name"):
                        attrs["name"] = edge["name"]
                    ET.SubElement(proc, f"{{{NS['bpmn']}}}sequenceFlow", attrs)

    for edge in model["edges"]:
        if edge.get("type") == "messageFlow":
            attrs = {
                "id": edge["id"],
                "sourceRef": edge["source"],
                "targetRef": edge["target"],
            }
            if edge.get("name"):
                attrs["name"] = edge["name"]
            ET.SubElement(collab, f"{{{NS['bpmn']}}}messageFlow", attrs)

    # BPMNDI layout
    diag = ET.SubElement(defs, f"{{{NS['bpmndi']}}}BPMNDiagram", {"id": f"Diagram_{model['id']}"})
    plane = ET.SubElement(diag, f"{{{NS['bpmndi']}}}BPMNPlane", {
        "id": f"Plane_{model['id']}",
        "bpmnElement": f"Collab_{model['id']}",
    })

    for pool in model["pools"]:
        sh = ET.SubElement(plane, f"{{{NS['bpmndi']}}}BPMNShape", {
            "id": f"Shape_{pool['id']}",
            "bpmnElement": pool["id"],
            "isHorizontal": "true",
        })
        ET.SubElement(sh, f"{{{NS['dc']}}}Bounds", {
            "x": str(pool["x"]), "y": str(pool["y"]), "width": str(pool["w"]), "height": str(pool["h"])
        })
        for lane in pool.get("lanes", []):
            lsh = ET.SubElement(plane, f"{{{NS['bpmndi']}}}BPMNShape", {
                "id": f"Shape_{lane['id']}",
                "bpmnElement": lane["id"],
                "isHorizontal": "true",
            })
            ET.SubElement(lsh, f"{{{NS['dc']}}}Bounds", {
                "x": str(lane["x"]), "y": str(lane["y"]), "width": str(lane["w"]), "height": str(lane["h"])
            })

    for n in model["nodes"]:
        if n["type"] in ("dataObject", "dataStore", "annotation"):
            continue
        nsh = ET.SubElement(plane, f"{{{NS['bpmndi']}}}BPMNShape", {
            "id": f"Shape_{n['id']}",
            "bpmnElement": n["id"],
        })
        ET.SubElement(nsh, f"{{{NS['dc']}}}Bounds", {
            "x": str(n["x"]), "y": str(n["y"]), "width": str(n["w"]), "height": str(n["h"])
        })

    for edge in model["edges"]:
        if edge.get("type") == "association":
            continue
        ed = ET.SubElement(plane, f"{{{NS['bpmndi']}}}BPMNEdge", {
            "id": f"Edge_{edge['id']}",
            "bpmnElement": edge["id"],
        })
        for px, py in edge["points"]:
            ET.SubElement(ed, f"{{{NS['di']}}}waypoint", {"x": str(px), "y": str(py)})

    ET.indent(defs, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(defs, encoding="unicode")


# ===========================================================================
# DÉFINITION DES 4 MODÈLES BPMN 2.0
# ===========================================================================

def model_as_is():
    return {
        "id": "00_As_Is_Gestion_RDV_Papier",
        "title": "Cartographie « As-Is » — Gestion actuelle (manuelle) des rendez-vous au cabinet",
        "subtitle": "Situation initiale : appels téléphoniques, registre papier, aucune automatisation de rappel ni liste d'attente",
        "width": 1220,
        "height": 540,
        "pools": [
            {
                "id": "Pool_Patient_AsIs",
                "name": "Patient",
                "x": 20, "y": 60, "w": 1180, "h": 72,
                "blackbox": True,
                "blackbox_note": "Patient (appels téléphoniques / déplacement physique au cabinet)",
            },
            {
                "id": "Pool_Cabinet_AsIs",
                "name": "Cabinet Médical (Existant)",
                "x": 20, "y": 152, "w": 1180, "h": 356,
                "lanes": [
                    {
                        "id": "Lane_Secretaire_AsIs",
                        "name": "Secrétaire Médicale",
                        "x": 52, "y": 152, "w": 1148, "h": 220,
                        "nodes": [
                            "as_start", "as_rec_appel", "as_verif_cahier", "as_gw_libre",
                            "as_proposer_autre", "as_noter_postit", "as_reporter_registre",
                            "as_confirmer_tel", "as_accueil_j", "as_gw_present",
                            "as_perte_creneau", "as_data_registre"
                        ],
                    },
                    {
                        "id": "Lane_Medecin_AsIs",
                        "name": "Médecin",
                        "x": 52, "y": 372, "w": 1148, "h": 136,
                        "nodes": ["as_consulter", "as_noter_suivi", "as_end_ok"],
                    },
                ],
            },
        ],
        "nodes": [
            {"id": "as_start", "type": "startEvent", "marker": "message", "name": "Appel reçu", "x": 100, "y": 215, "w": 36, "h": 36},
            {"id": "as_rec_appel", "type": "manualTask", "name": "Répondre au téléphone et noter motif", "x": 170, "y": 203, "w": 116, "h": 60},
            {"id": "as_verif_cahier", "type": "manualTask", "name": "Consulter le registre papier", "x": 318, "y": 203, "w": 112, "h": 60},
            {"id": "as_gw_libre", "type": "exclusiveGateway", "name": "Créneau libre ?", "x": 462, "y": 213, "w": 40, "h": 40},
            {"id": "as_proposer_autre", "type": "manualTask", "name": "Négocier autre date par oral", "x": 424, "y": 295, "w": 116, "h": 56},
            {"id": "as_noter_postit", "type": "manualTask", "name": "Noter provisoirement (risque bruit)", "x": 544, "y": 203, "w": 118, "h": 60},
            {"id": "as_reporter_registre", "type": "manualTask", "name": "Reporter sur cahier (risque doublon)", "x": 692, "y": 203, "w": 118, "h": 60},
            {"id": "as_confirmer_tel", "type": "manualTask", "name": "Confirmer oralement sans rappel J-1", "x": 838, "y": 203, "w": 116, "h": 60},
            {"id": "as_accueil_j", "type": "manualTask", "name": "Attendre arrivée le jour J", "x": 982, "y": 203, "w": 104, "h": 60},
            {"id": "as_gw_present", "type": "exclusiveGateway", "name": "Présent ?", "x": 1014, "y": 298, "w": 40, "h": 40, "label_pos": (985, 322)},
            {"id": "as_perte_creneau", "type": "endEvent", "name": "Créneau perdu (No-show)", "x": 1125, "y": 300, "w": 36, "h": 36},
            {"id": "as_data_registre", "type": "dataObject", "name": "Registre papier / Post-it", "x": 730, "y": 298, "w": 40, "h": 48},

            {"id": "as_consulter", "type": "manualTask", "name": "Réaliser la consultation (dossier papier)", "x": 968, "y": 402, "w": 132, "h": 60},
            {"id": "as_noter_suivi", "type": "manualTask", "name": "Rédiger ordonnance / prochain RDV", "x": 800, "y": 402, "w": 132, "h": 60},
            {"id": "as_end_ok", "type": "endEvent", "name": "Visite terminée", "x": 710, "y": 414, "w": 36, "h": 36},
        ],
        "edges": [
            {"id": "e_as_m1", "type": "messageFlow", "source": "Pool_Patient_AsIs", "target": "as_start", "name": "Appel patient", "points": [(118, 132), (118, 215)], "label_pos": (158, 146)},
            {"id": "e_as_m2", "type": "messageFlow", "source": "as_confirmer_tel", "target": "Pool_Patient_AsIs", "name": "Confirmation orale", "points": [(896, 203), (896, 132)], "label_pos": (948, 146)},
            {"id": "e_as_1", "pool": "Pool_Cabinet_AsIs", "source": "as_start", "target": "as_rec_appel", "points": [(136, 233), (170, 233)]},
            {"id": "e_as_2", "pool": "Pool_Cabinet_AsIs", "source": "as_rec_appel", "target": "as_verif_cahier", "points": [(286, 233), (318, 233)]},
            {"id": "e_as_3", "pool": "Pool_Cabinet_AsIs", "source": "as_verif_cahier", "target": "as_gw_libre", "points": [(430, 233), (462, 233)]},
            {"id": "e_as_4", "pool": "Pool_Cabinet_AsIs", "source": "as_gw_libre", "target": "as_noter_postit", "name": "Oui", "points": [(502, 233), (544, 233)], "label_pos": (522, 224)},
            {"id": "e_as_5", "pool": "Pool_Cabinet_AsIs", "source": "as_gw_libre", "target": "as_proposer_autre", "name": "Non", "points": [(482, 253), (482, 295)], "label_pos": (498, 276)},
            {"id": "e_as_6", "pool": "Pool_Cabinet_AsIs", "source": "as_proposer_autre", "target": "as_verif_cahier", "points": [(424, 323), (374, 323), (374, 263)]},
            {"id": "e_as_7", "pool": "Pool_Cabinet_AsIs", "source": "as_noter_postit", "target": "as_reporter_registre", "points": [(662, 233), (692, 233)]},
            {"id": "e_as_8", "pool": "Pool_Cabinet_AsIs", "source": "as_reporter_registre", "target": "as_confirmer_tel", "points": [(810, 233), (838, 233)]},
            {"id": "e_as_9", "pool": "Pool_Cabinet_AsIs", "source": "as_confirmer_tel", "target": "as_accueil_j", "points": [(954, 233), (982, 233)]},
            {"id": "e_as_10", "pool": "Pool_Cabinet_AsIs", "source": "as_accueil_j", "target": "as_gw_present", "points": [(1034, 263), (1034, 298)]},
            {"id": "e_as_11", "pool": "Pool_Cabinet_AsIs", "source": "as_gw_present", "target": "as_perte_creneau", "name": "Absent", "points": [(1054, 318), (1125, 318)], "label_pos": (1088, 309)},
            {"id": "e_as_12", "pool": "Pool_Cabinet_AsIs", "source": "as_gw_present", "target": "as_consulter", "name": "Présent", "points": [(1034, 338), (1034, 402)], "label_pos": (1062, 366)},
            {"id": "e_as_13", "pool": "Pool_Cabinet_AsIs", "source": "as_consulter", "target": "as_noter_suivi", "points": [(968, 432), (932, 432)]},
            {"id": "e_as_14", "pool": "Pool_Cabinet_AsIs", "source": "as_noter_suivi", "target": "as_end_ok", "points": [(800, 432), (746, 432)]},
            {"id": "e_as_a1", "type": "association", "source": "as_reporter_registre", "target": "as_data_registre", "points": [(750, 263), (750, 298)]},
        ],
    }


def model_p1():
    return {
        "id": "01_To_Be_Prise_Confirmation_RDV",
        "title": "Processus Cible 1 (To-Be) — Prise et Confirmation de Rendez-vous",
        "subtitle": "Front Office Patient & Back Office Cabinet (Zéro double-réservation, règles automatisées et liste d'attente)",
        "width": 1240,
        "height": 620,
        "pools": [
            {
                "id": "Pool_Patient_P1",
                "name": "Patient",
                "x": 20, "y": 60, "w": 1200, "h": 115,
                "nodes": ["p1_pat_start", "p1_pat_form", "p1_pat_wait", "p1_pat_end"],
            },
            {
                "id": "Pool_Cabinet_P1",
                "name": "Cabinet Médical (BPMS)",
                "x": 20, "y": 195, "w": 1200, "h": 390,
                "lanes": [
                    {
                        "id": "Lane_BPMS_P1",
                        "name": "Système BPMS / Workflow",
                        "x": 52, "y": 195, "w": 1168, "h": 245,
                        "nodes": [
                            "p1_sys_start", "p1_sys_rules", "p1_gw_disp", "p1_sys_lock",
                            "p1_sys_notify_ok", "p1_sys_end_ok", "p1_sys_waitlist",
                            "p1_sys_notify_wl", "p1_sys_end_wl", "p1_datastore"
                        ],
                    },
                    {
                        "id": "Lane_Secretaire_P1",
                        "name": "Secrétaire Médicale",
                        "x": 52, "y": 440, "w": 1168, "h": 145,
                        "nodes": ["p1_sec_cas", "p1_gw_urgence", "p1_sec_force", "p1_sec_refus"],
                    },
                ],
            },
        ],
        "nodes": [
            # Pool Patient
            {"id": "p1_pat_start", "type": "startEvent", "name": "Besoin de consultation", "x": 85, "y": 96, "w": 36, "h": 36},
            {"id": "p1_pat_form", "type": "userTask", "name": "Saisir demande (médecin, motif, créneau)", "x": 165, "y": 84, "w": 150, "h": 60},
            {"id": "p1_pat_wait", "type": "intermediateCatchEvent", "marker": "message", "name": "Recevoir réponse", "x": 760, "y": 96, "w": 36, "h": 36, "label_dy": -10},
            {"id": "p1_pat_end", "type": "endEvent", "name": "RDV fixé ou en attente", "x": 1060, "y": 96, "w": 36, "h": 36},

            # Lane BPMS
            {"id": "p1_sys_start", "type": "startEvent", "marker": "message", "name": "Demande reçue", "x": 222, "y": 245, "w": 36, "h": 36},
            {"id": "p1_sys_rules", "type": "businessRuleTask", "name": "Vérifier règles & disponibilité (anti-conflit)", "x": 300, "y": 233, "w": 156, "h": 60},
            {"id": "p1_gw_disp", "type": "exclusiveGateway", "name": "Créneau disponible ?", "x": 495, "y": 243, "w": 40, "h": 40},
            {"id": "p1_sys_lock", "type": "serviceTask", "name": "Réserver créneau (BDM Bonita)", "x": 585, "y": 233, "w": 148, "h": 60},
            {"id": "p1_sys_notify_ok", "type": "sendTask", "name": "Envoyer confirmation + code RDV", "x": 775, "y": 233, "w": 142, "h": 60},
            {"id": "p1_sys_end_ok", "type": "endEvent", "marker": "message", "name": "RDV confirmé", "x": 970, "y": 245, "w": 36, "h": 36},

            {"id": "p1_sys_waitlist", "type": "serviceTask", "name": "Inscrire en liste d'attente FIFO", "x": 585, "y": 345, "w": 148, "h": 60},
            {"id": "p1_sys_notify_wl", "type": "sendTask", "name": "Notifier rang en liste d'attente", "x": 775, "y": 345, "w": 142, "h": 60},
            {"id": "p1_sys_end_wl", "type": "endEvent", "name": "En attente", "x": 970, "y": 357, "w": 36, "h": 36},
            {"id": "p1_datastore", "type": "dataStore", "name": "BDD Agenda & Patients", "x": 1090, "y": 295, "w": 56, "h": 48},

            # Lane Secrétaire (Cas non programmable : urgence / patient suspendu)
            {"id": "p1_sec_cas", "type": "userTask", "name": "Évaluer demande urgente ou exception", "x": 445, "y": 480, "w": 150, "h": 60},
            {"id": "p1_gw_urgence", "type": "exclusiveGateway", "name": "Exception OK ?", "x": 635, "y": 490, "w": 40, "h": 40, "label_pos": (655, 548)},
            {"id": "p1_sec_force", "type": "userTask", "name": "Insérer sur plage tampon", "x": 725, "y": 455, "w": 138, "h": 54},
            {"id": "p1_sec_refus", "type": "sendTask", "name": "Proposer réorientation", "x": 725, "y": 522, "w": 138, "h": 50},
        ],
        "edges": [
            # Pool Patient
            {"id": "e1_p1", "pool": "Pool_Patient_P1", "source": "p1_pat_start", "target": "p1_pat_form", "points": [(121, 114), (165, 114)]},
            {"id": "e1_p2", "pool": "Pool_Patient_P1", "source": "p1_pat_form", "target": "p1_pat_wait", "points": [(315, 114), (760, 114)]},
            {"id": "e1_p3", "pool": "Pool_Patient_P1", "source": "p1_pat_wait", "target": "p1_pat_end", "points": [(796, 114), (1060, 114)]},

            # Message flows
            {"id": "e1_m1", "type": "messageFlow", "source": "p1_pat_form", "target": "p1_sys_start", "name": "Demande RDV", "points": [(240, 144), (240, 245)], "label_pos": (286, 184)},
            {"id": "e1_m2", "type": "messageFlow", "source": "p1_sys_notify_ok", "target": "p1_pat_wait", "name": "Confirmation / Rang", "points": [(846, 233), (846, 184), (778, 184), (778, 132)], "label_pos": (882, 178)},

            # Lane BPMS & Secrétaire
            {"id": "e1_1", "pool": "Pool_Cabinet_P1", "source": "p1_sys_start", "target": "p1_sys_rules", "points": [(258, 263), (300, 263)]},
            {"id": "e1_2", "pool": "Pool_Cabinet_P1", "source": "p1_sys_rules", "target": "p1_gw_disp", "points": [(456, 263), (495, 263)]},
            {"id": "e1_3", "pool": "Pool_Cabinet_P1", "source": "p1_gw_disp", "target": "p1_sys_lock", "name": "Libre", "points": [(535, 263), (585, 263)], "label_pos": (558, 254)},
            {"id": "e1_4", "pool": "Pool_Cabinet_P1", "source": "p1_sys_lock", "target": "p1_sys_notify_ok", "points": [(733, 263), (775, 263)]},
            {"id": "e1_5", "pool": "Pool_Cabinet_P1", "source": "p1_sys_notify_ok", "target": "p1_sys_end_ok", "points": [(917, 263), (970, 263)]},

            {"id": "e1_6", "pool": "Pool_Cabinet_P1", "source": "p1_gw_disp", "target": "p1_sys_waitlist", "name": "Complet", "points": [(515, 283), (515, 375), (585, 375)], "label_pos": (548, 366)},
            {"id": "e1_7", "pool": "Pool_Cabinet_P1", "source": "p1_sys_waitlist", "target": "p1_sys_notify_wl", "points": [(733, 375), (775, 375)]},
            {"id": "e1_8", "pool": "Pool_Cabinet_P1", "source": "p1_sys_notify_wl", "target": "p1_sys_end_wl", "points": [(917, 375), (970, 375)]},

            {"id": "e1_9", "pool": "Pool_Cabinet_P1", "source": "p1_gw_disp", "target": "p1_sec_cas", "name": "Urgence / Bloqué", "points": [(515, 283), (515, 480)], "label_pos": (566, 424)},
            {"id": "e1_10", "pool": "Pool_Cabinet_P1", "source": "p1_sec_cas", "target": "p1_gw_urgence", "points": [(595, 510), (635, 510)]},
            {"id": "e1_11", "pool": "Pool_Cabinet_P1", "source": "p1_gw_urgence", "target": "p1_sec_force", "name": "Oui", "points": [(655, 490), (655, 482), (725, 482)], "label_pos": (690, 474)},
            {"id": "e1_12", "pool": "Pool_Cabinet_P1", "source": "p1_sec_force", "target": "p1_sys_notify_ok", "points": [(846, 455), (846, 293)]},
            {"id": "e1_13", "pool": "Pool_Cabinet_P1", "source": "p1_gw_urgence", "target": "p1_sec_refus", "name": "Non", "points": [(655, 530), (655, 547), (725, 547)], "label_pos": (690, 560)},
            {"id": "e1_14", "pool": "Pool_Cabinet_P1", "source": "p1_sec_refus", "target": "p1_sys_end_wl", "points": [(863, 547), (1035, 547), (1035, 375), (1006, 375)]},

            {"id": "e1_a1", "type": "association", "source": "p1_sys_lock", "target": "p1_datastore", "points": [(733, 280), (1090, 315)]},
        ],
    }


def model_p2():
    return {
        "id": "02_To_Be_Rappel_Annulation_Report_RDV",
        "title": "Processus Cible 2 (To-Be) — Rappel J-1, Confirmation, Annulation/Report et Réattribution",
        "subtitle": "Déclenchement temporel automatique à J-1, passerelle basée sur événements (Event-Based Gateway) et libération dynamique",
        "width": 1240,
        "height": 580,
        "pools": [
            {
                "id": "Pool_Patient_P2",
                "name": "Patient",
                "x": 20, "y": 60, "w": 1200, "h": 72,
                "blackbox": True,
                "blackbox_note": "Patient (reçoit rappel J-1 ; confirme, annule ou reporte ; ou patient en liste d'attente)",
            },
            {
                "id": "Pool_Cabinet_P2",
                "name": "Cabinet Médical (BPMS)",
                "x": 20, "y": 152, "w": 1200, "h": 395,
                "lanes": [
                    {
                        "id": "Lane_BPMS_P2",
                        "name": "Système BPMS / Workflow",
                        "x": 52, "y": 152, "w": 1168, "h": 275,
                        "nodes": [
                            "p2_timer_start", "p2_send_rappel", "p2_gw_event",
                            "p2_ev_conf", "p2_srv_conf", "p2_end_conf",
                            "p2_ev_annul", "p2_ev_timeout", "p2_srv_free",
                            "p2_gw_wl", "p2_send_wl", "p2_end_wl", "p2_end_libre"
                        ],
                    },
                    {
                        "id": "Lane_Secretaire_P2",
                        "name": "Secrétaire Médicale",
                        "x": 52, "y": 427, "w": 1168, "h": 120,
                        "nodes": ["p2_sec_appel", "p2_gw_joign", "p2_sec_end"],
                    },
                ],
            },
        ],
        "nodes": [
            {"id": "p2_timer_start", "type": "startEvent", "marker": "timer", "name": "J-1 (09h00)", "x": 90, "y": 255, "w": 36, "h": 36},
            {"id": "p2_send_rappel", "type": "sendTask", "name": "Envoyer rappel J-1 (SMS / Portail)", "x": 165, "y": 243, "w": 144, "h": 60},
            {"id": "p2_gw_event", "type": "eventBasedGateway", "name": "Attente réponse", "x": 350, "y": 251, "w": 44, "h": 44, "label_pos": (325, 298)},

            # Branche 1 : Confirmation
            {"id": "p2_ev_conf", "type": "intermediateCatchEvent", "marker": "message", "name": "Confirmation reçue", "x": 455, "y": 178, "w": 36, "h": 36, "label_dy": 46},
            {"id": "p2_srv_conf", "type": "serviceTask", "name": "Marquer RDV « Confirmé J-1 »", "x": 545, "y": 166, "w": 156, "h": 58},
            {"id": "p2_end_conf", "type": "endEvent", "name": "Prêt pour visite", "x": 760, "y": 178, "w": 36, "h": 36},

            # Branche 2 : Annulation / Report
            {"id": "p2_ev_annul", "type": "intermediateCatchEvent", "marker": "message", "name": "Annulation / Report", "x": 455, "y": 255, "w": 36, "h": 36, "label_dy": 46},
            # Branche 3 : Délai expiré
            {"id": "p2_ev_timeout", "type": "intermediateCatchEvent", "marker": "timer", "name": "Délai 12h expiré", "x": 455, "y": 335, "w": 36, "h": 36, "label_dy": 46},

            {"id": "p2_srv_free", "type": "serviceTask", "name": "Libérer créneau & journaliser", "x": 565, "y": 270, "w": 146, "h": 58},
            {"id": "p2_gw_wl", "type": "exclusiveGateway", "name": "Liste d'attente ?", "x": 755, "y": 279, "w": 40, "h": 40},
            {"id": "p2_send_wl", "type": "sendTask", "name": "Proposer créneau au 1er en attente", "x": 850, "y": 270, "w": 156, "h": 58},
            {"id": "p2_end_wl", "type": "endEvent", "marker": "message", "name": "Créneau réattribué", "x": 1065, "y": 281, "w": 36, "h": 36},
            {"id": "p2_end_libre", "type": "endEvent", "name": "Créneau remis libre", "x": 880, "y": 360, "w": 36, "h": 36},

            # Secrétaire relance téléphonique si timeout
            {"id": "p2_sec_appel", "type": "userTask", "name": "Relancer patient par téléphone", "x": 545, "y": 458, "w": 148, "h": 58},
            {"id": "p2_gw_joign", "type": "exclusiveGateway", "name": "Confirme ?", "x": 740, "y": 467, "w": 40, "h": 40, "label_pos": (760, 522)},
            {"id": "p2_sec_end", "type": "endEvent", "name": "RDV maintenu", "x": 850, "y": 469, "w": 36, "h": 36},
        ],
        "edges": [
            {"id": "e2_m1", "type": "messageFlow", "source": "p2_send_rappel", "target": "Pool_Patient_P2", "name": "Rappel J-1", "points": [(237, 243), (237, 132)], "label_pos": (272, 144)},
            {"id": "e2_m2", "type": "messageFlow", "source": "Pool_Patient_P2", "target": "p2_ev_conf", "name": "Confirme", "points": [(473, 132), (473, 178)], "label_pos": (504, 144)},
            {"id": "e2_m3", "type": "messageFlow", "source": "Pool_Patient_P2", "target": "p2_ev_annul", "name": "Annule/Reporte", "points": [(405, 132), (405, 240), (473, 240), (473, 255)], "label_pos": (428, 144)},
            {"id": "e2_m4", "type": "messageFlow", "source": "p2_send_wl", "target": "Pool_Patient_P2", "name": "Offre créneau", "points": [(928, 270), (928, 132)], "label_pos": (974, 144)},

            {"id": "e2_1", "pool": "Pool_Cabinet_P2", "source": "p2_timer_start", "target": "p2_send_rappel", "points": [(126, 273), (165, 273)]},
            {"id": "e2_2", "pool": "Pool_Cabinet_P2", "source": "p2_send_rappel", "target": "p2_gw_event", "points": [(309, 273), (350, 273)]},

            {"id": "e2_3", "pool": "Pool_Cabinet_P2", "source": "p2_gw_event", "target": "p2_ev_conf", "points": [(372, 251), (372, 196), (455, 196)]},
            {"id": "e2_4", "pool": "Pool_Cabinet_P2", "source": "p2_ev_conf", "target": "p2_srv_conf", "points": [(491, 196), (545, 196)]},
            {"id": "e2_5", "pool": "Pool_Cabinet_P2", "source": "p2_srv_conf", "target": "p2_end_conf", "points": [(701, 196), (760, 196)]},

            {"id": "e2_6", "pool": "Pool_Cabinet_P2", "source": "p2_gw_event", "target": "p2_ev_annul", "points": [(394, 273), (455, 273)]},
            {"id": "e2_7", "pool": "Pool_Cabinet_P2", "source": "p2_gw_event", "target": "p2_ev_timeout", "points": [(372, 295), (372, 353), (455, 353)]},

            {"id": "e2_8", "pool": "Pool_Cabinet_P2", "source": "p2_ev_annul", "target": "p2_srv_free", "points": [(491, 273), (530, 273), (530, 299), (565, 299)]},
            {"id": "e2_9", "pool": "Pool_Cabinet_P2", "source": "p2_ev_timeout", "target": "p2_sec_appel", "points": [(473, 371), (473, 487), (545, 487)]},
            {"id": "e2_10", "pool": "Pool_Cabinet_P2", "source": "p2_sec_appel", "target": "p2_gw_joign", "points": [(693, 487), (740, 487)]},
            {"id": "e2_10b", "pool": "Pool_Cabinet_P2", "source": "p2_gw_joign", "target": "p2_sec_end", "name": "Oui", "points": [(780, 487), (850, 487)], "label_pos": (814, 478)},
            {"id": "e2_11", "pool": "Pool_Cabinet_P2", "source": "p2_gw_joign", "target": "p2_srv_free", "name": "Non / Injoignable", "points": [(760, 467), (760, 412), (638, 412), (638, 328)], "label_pos": (698, 404)},

            {"id": "e2_12", "pool": "Pool_Cabinet_P2", "source": "p2_srv_free", "target": "p2_gw_wl", "points": [(711, 299), (755, 299)]},
            {"id": "e2_13", "pool": "Pool_Cabinet_P2", "source": "p2_gw_wl", "target": "p2_send_wl", "name": "Oui", "points": [(795, 299), (850, 299)], "label_pos": (822, 290)},
            {"id": "e2_14", "pool": "Pool_Cabinet_P2", "source": "p2_send_wl", "target": "p2_end_wl", "points": [(1006, 299), (1065, 299)]},
            {"id": "e2_15", "pool": "Pool_Cabinet_P2", "source": "p2_gw_wl", "target": "p2_end_libre", "name": "Non", "points": [(775, 319), (775, 378), (880, 378)], "label_pos": (812, 370)},
        ],
    }


def model_p3():
    return {
        "id": "03_To_Be_Accueil_Consultation_Cloture",
        "title": "Processus Cible 3 (To-Be) — Accueil Jour J, Consultation, Clôture et SIAD",
        "subtitle": "Coordination horizontale Secrétaire–Médecin–BPMS, gestion des absences (No-Show) et tableau de bord décisionnel",
        "width": 1240,
        "height": 620,
        "pools": [
            {
                "id": "Pool_Patient_P3",
                "name": "Patient",
                "x": 20, "y": 60, "w": 1200, "h": 72,
                "blackbox": True,
                "blackbox_note": "Patient présent au cabinet (ou absent à l'heure prévue)",
            },
            {
                "id": "Pool_Cabinet_P3",
                "name": "Cabinet Médical (BPMS)",
                "x": 20, "y": 152, "w": 1200, "h": 430,
                "lanes": [
                    {
                        "id": "Lane_Secretaire_P3",
                        "name": "Secrétaire Médicale",
                        "x": 52, "y": 152, "w": 1168, "h": 140,
                        "nodes": ["p3_start", "p3_gw_arr", "p3_user_checkin", "p3_srv_noshow", "p3_end_noshow"],
                    },
                    {
                        "id": "Lane_Medecin_P3",
                        "name": "Médecin",
                        "x": 52, "y": 292, "w": 1168, "h": 145,
                        "nodes": ["p3_med_consult", "p3_med_notes", "p3_gw_suivi", "p3_med_next"],
                    },
                    {
                        "id": "Lane_BPMS_P3",
                        "name": "Système BPMS / SIAD",
                        "x": 52, "y": 437, "w": 1168, "h": 145,
                        "nodes": ["p3_gw_par", "p3_srv_siad", "p3_send_bilan", "p3_gw_join", "p3_end_ok", "p3_datastore_siad"],
                    },
                ],
            },
        ],
        "nodes": [
            {"id": "p3_start", "type": "startEvent", "name": "Heure du RDV", "x": 95, "y": 202, "w": 36, "h": 36},
            {"id": "p3_gw_arr", "type": "exclusiveGateway", "name": "Patient arrivé (<15min) ?", "x": 180, "y": 200, "w": 40, "h": 40},
            {"id": "p3_user_checkin", "type": "userTask", "name": "Enregistrer arrivée & orienter salle d'attente", "x": 285, "y": 190, "w": 165, "h": 60},
            {"id": "p3_srv_noshow", "type": "serviceTask", "name": "Marquer No-Show & MAJ compteur absence", "x": 540, "y": 180, "w": 165, "h": 60},
            {"id": "p3_end_noshow", "type": "endEvent", "marker": "terminate", "name": "Clôture absence", "x": 780, "y": 192, "w": 36, "h": 36},

            # Médecin
            {"id": "p3_med_consult", "type": "manualTask", "name": "Réaliser la consultation médicale", "x": 285, "y": 334, "w": 165, "h": 60},
            {"id": "p3_med_notes", "type": "userTask", "name": "Saisir synthèse & clôturer acte", "x": 500, "y": 334, "w": 156, "h": 60},
            {"id": "p3_gw_suivi", "type": "exclusiveGateway", "name": "RDV contrôle ?", "x": 700, "y": 344, "w": 40, "h": 40},
            {"id": "p3_med_next", "type": "serviceTask", "name": "Pré-planifier RDV de suivi (appel P1)", "x": 790, "y": 334, "w": 168, "h": 60},

            # BPMS / SIAD (Parallel Gateway for concurrent closing & KPI update)
            {"id": "p3_gw_par", "type": "parallelGateway", "name": "Clôture parallèle", "x": 698, "y": 488, "w": 40, "h": 40, "label_pos": (650, 504)},
            {"id": "p3_srv_siad", "type": "scriptTask", "name": "Calculer KPIs SIAD (durée, remplissage)", "x": 790, "y": 448, "w": 168, "h": 54},
            {"id": "p3_send_bilan", "type": "sendTask", "name": "Envoyer récapitulatif patient", "x": 790, "y": 514, "w": 168, "h": 52},
            {"id": "p3_gw_join", "type": "parallelGateway", "name": "", "x": 1005, "y": 488, "w": 40, "h": 40},
            {"id": "p3_end_ok", "type": "endEvent", "name": "Consultation clôturée", "x": 1105, "y": 490, "w": 36, "h": 36},
            {"id": "p3_datastore_siad", "type": "dataStore", "name": "Entrepôt SIAD", "x": 1000, "y": 335, "w": 56, "h": 48},
        ],
        "edges": [
            {"id": "e3_m1", "type": "messageFlow", "source": "Pool_Patient_P3", "target": "p3_user_checkin", "name": "Arrivée physique", "points": [(367, 132), (367, 190)], "label_pos": (416, 144)},
            {"id": "e3_m2", "type": "messageFlow", "source": "p3_send_bilan", "target": "Pool_Patient_P3", "name": "Récapitulatif / Ordonnance", "points": [(874, 566), (874, 574), (1182, 574), (1182, 132)], "label_pos": (1110, 144)},

            {"id": "e3_1", "pool": "Pool_Cabinet_P3", "source": "p3_start", "target": "p3_gw_arr", "points": [(131, 220), (180, 220)]},
            {"id": "e3_2", "pool": "Pool_Cabinet_P3", "source": "p3_gw_arr", "target": "p3_user_checkin", "name": "Présent", "points": [(220, 220), (285, 220)], "label_pos": (250, 211)},
            {"id": "e3_3", "pool": "Pool_Cabinet_P3", "source": "p3_gw_arr", "target": "p3_srv_noshow", "name": "Absent >15min", "points": [(200, 200), (200, 166), (622, 166), (622, 180)], "label_pos": (420, 160)},
            {"id": "e3_4", "pool": "Pool_Cabinet_P3", "source": "p3_srv_noshow", "target": "p3_end_noshow", "points": [(705, 210), (780, 210)]},

            {"id": "e3_5", "pool": "Pool_Cabinet_P3", "source": "p3_user_checkin", "target": "p3_med_consult", "points": [(367, 250), (367, 334)]},
            {"id": "e3_6", "pool": "Pool_Cabinet_P3", "source": "p3_med_consult", "target": "p3_med_notes", "points": [(450, 364), (500, 364)]},
            {"id": "e3_7", "pool": "Pool_Cabinet_P3", "source": "p3_med_notes", "target": "p3_gw_suivi", "points": [(656, 364), (700, 364)]},
            {"id": "e3_8", "pool": "Pool_Cabinet_P3", "source": "p3_gw_suivi", "target": "p3_med_next", "name": "Oui", "points": [(740, 364), (790, 364)], "label_pos": (764, 354)},
            {"id": "e3_9", "pool": "Pool_Cabinet_P3", "source": "p3_gw_suivi", "target": "p3_gw_par", "name": "Non", "points": [(720, 384), (720, 488)], "label_pos": (736, 422)},
            {"id": "e3_10", "pool": "Pool_Cabinet_P3", "source": "p3_med_next", "target": "p3_gw_par", "points": [(874, 394), (874, 420), (718, 420), (718, 488)]},

            {"id": "e3_11", "pool": "Pool_Cabinet_P3", "source": "p3_gw_par", "target": "p3_srv_siad", "points": [(718, 488), (718, 475), (790, 475)]},
            {"id": "e3_12", "pool": "Pool_Cabinet_P3", "source": "p3_gw_par", "target": "p3_send_bilan", "points": [(718, 528), (718, 540), (790, 540)]},
            {"id": "e3_13", "pool": "Pool_Cabinet_P3", "source": "p3_srv_siad", "target": "p3_gw_join", "points": [(958, 475), (1025, 475), (1025, 488)]},
            {"id": "e3_14", "pool": "Pool_Cabinet_P3", "source": "p3_send_bilan", "target": "p3_gw_join", "points": [(958, 540), (1025, 540), (1025, 528)]},
            {"id": "e3_15", "pool": "Pool_Cabinet_P3", "source": "p3_gw_join", "target": "p3_end_ok", "points": [(1045, 508), (1105, 508)]},

            {"id": "e3_a1", "type": "association", "source": "p3_srv_siad", "target": "p3_datastore_siad", "points": [(940, 448), (1010, 383)]},
        ],
    }


def render_png(svg_content: str, png_path: str, width: int, height: int) -> None:
    import tempfile, shutil
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome):
        chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    tmp_html = png_path + ".tmp.html"
    tmp_prof = tempfile.mkdtemp(prefix="chr_prof_", dir=os.path.dirname(png_path))
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html><body style="margin:0;padding:0;background:#fff;overflow:hidden">{svg_content}</body></html>')
    try:
        subprocess.run(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={tmp_prof}",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                f"--window-size={width},{height}",
                f"--screenshot={png_path}",
                "file:///" + tmp_html.replace("\\", "/"),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)
        shutil.rmtree(tmp_prof, ignore_errors=True)


def main():
    models = [model_as_is(), model_p1(), model_p2(), model_p3()]
    for m in models:
        svg_path = os.path.join(OUT_DIR, f"{m['id']}.svg")
        bpmn_path = os.path.join(OUT_DIR, f"{m['id']}.bpmn")
        png_path = os.path.join(OUT_DIR, f"{m['id']}.png")
        svg_str = build_svg(m)
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(svg_str)
        with open(bpmn_path, "w", encoding="utf-8") as f:
            f.write(build_bpmn_xml(m))
        render_png(svg_str, png_path, m["width"], m["height"])
        print(f"Generated {m['id']}.svg, .png & .bpmn")


if __name__ == "__main__":
    main()
