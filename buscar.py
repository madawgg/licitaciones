"""Buscador de licitaciones TIC en los datos abiertos de PLACSP.

Uso:
    python buscar.py --fecha 2026-11-24
    python buscar.py --fecha 2026-11-24 --pliegos 2026-065,310/26
    python buscar.py --fecha 2026-11-24 --pliegos todas

Pasos:
  1. Descarga (una sola vez, con caché) los ZIP mensuales 643 y 1044 de PLACSP.
  2. Saca las licitaciones nuevas del día: primera IssueDate de un DOC_CN
     publicado en «Perfil del contratante». Deduplica por <id> y aplica los
     at:deleted-entry.
  3. Preselecciona por CPV 72*/48* y palabras clave (castellano y catalán) y
     por importe sin IVA inferior a --max.
  4. Escribe salida/candidatas_<fecha>.md y .json para la revisión manual.
  5. Con --pliegos, descarga el PCAP y el PPT de las elegidas respetando el
     robots.txt de cada portal, extrae el texto con pdftotext y anota en qué
     página aparecen el importe, la duración, el baremo, la baja anormal y el
     cierre.

Solo usa la biblioteca estándar de Python y el binario pdftotext (poppler).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime

UA = "licitaciones-mvp/0.1"
BASE = "https://contrataciondelestado.es/sindicacion"
FEEDS = {
    "643": "sindicacion_643/licitacionesPerfilesContratanteCompleto3_{mes}.zip",
    "1044": "sindicacion_1044/PlataformasAgregadasSinMenores_{mes}.zip",
}
PAUSA = 1.5  # segundos entre peticiones a un mismo portal

KW = re.compile(
    r"software|programari|aplicaci|\bapps?\b|\bweb\b|portal|plataforma|desarroll|desenvolupament|"
    r"inteligencia artificial|intel.lig.ncia artificial|\bIA\b|\bAI\b|saas|licencia|llic.ncia|"
    r"inform.tic|digital|sede electr|seu electr|\berp\b|\bcrm\b|chatbot|xatbot|"
    r"sistema de (informaci|gesti)|gestor|base de datos|cloud|nube|n.vol|datos|dades",
    re.I,
)
# Señales de que probablemente no es software (solo marcan; la decisión es manual).
NO_TIC = re.compile(
    r"ordenador|port.til|equip(o|ament)s? inform|megafon|fibra|firewall|cableado|"
    r"hardware|impresora|telecomunicaci|alimentos|transporte|limpieza|obras?\b",
    re.I,
)
CLAVES_PLIEGO = {
    "importe": r"valor estimad|valor estimat|presupuesto base|pressupost base|IVA (incluido|inclòs)",
    "duracion": r"duraci[oó]n|durada|plazo de ejecuci|termini d.execuci",
    "prorroga": r"pr[oóò]rrog",
    "pago": r"forma de pago|r[eè]gimen de pago|pagament|abono|factura",
    "baremo": r"criterios? de adjudicaci|criteris d.adjudicaci|puntos|punts|f[oó]rmula",
    "baja_anormal": r"anormal|desproporcionad|temerari",
    "cierre": r"plazo de presentaci|termini de presentaci|presentaci[oó] d.ofertes|lugar de presentaci",
}


# ---------------------------------------------------------------- descarga
def descargar(url, destino):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=600) as r, open(destino + ".part", "wb") as f:
        shutil.copyfileobj(r, f)
    os.replace(destino + ".part", destino)


def obtener_zips(mes, dir_zips, refrescar=False):
    os.makedirs(dir_zips, exist_ok=True)
    rutas = {}
    for fuente, patron in FEEDS.items():
        rel = patron.format(mes=mes)
        ruta = os.path.join(dir_zips, os.path.basename(rel))
        if refrescar or not os.path.exists(ruta):
            print(f"[zip] descargando {fuente}: {rel} (puede tardar varios minutos)")
            descargar(f"{BASE}/{rel}", ruta)
        else:
            print(f"[zip] en caché: {ruta}")
        zipfile.ZipFile(ruta).testzip()
        rutas[fuente] = ruta
    return rutas


# ---------------------------------------------------------------- parseo Atom/CODICE
def ln(tag):
    return tag.rsplit("}", 1)[-1]


def kids(el, name):
    return [c for c in el if ln(c.tag) == name]


def kid(el, name):
    return next((c for c in el if ln(c.tag) == name), None) if el is not None else None


def path(el, *names):
    for n in names:
        el = kid(el, n)
    return el


def txt(el):
    return el.text.strip() if el is not None and el.text else None


def fecha_cn(cfs):
    for vni in kids(cfs, "ValidNoticeInfo"):
        if txt(kid(vni, "NoticeTypeCode")) != "DOC_CN":
            continue
        for aps in kids(vni, "AdditionalPublicationStatus"):
            if txt(kid(aps, "PublicationMediaName")) != "Perfil del contratante":
                continue
            for ref in kids(aps, "AdditionalPublicationDocumentReference"):
                d = txt(kid(ref, "IssueDate"))
                if d:
                    return d
    return None


def docs(cfs, name):
    return [{"nombre": txt(kid(d, "ID")), "uri": txt(path(d, "Attachment", "ExternalReference", "URI"))}
            for d in kids(cfs, name)]


def parse_entry(e, fuente):
    cfs = next((c for c in e.iter() if ln(c.tag) == "ContractFolderStatus"), None)
    if cfs is None:
        return None
    pp = kid(cfs, "ProcurementProject")
    ba = kid(pp, "BudgetAmount")
    tp = kid(cfs, "TenderingProcess")
    dl = kid(tp, "TenderSubmissionDeadlinePeriod")
    link = kid(e, "link")
    lotes = []
    for lot in kids(cfs, "ProcurementProjectLot"):
        lp = kid(lot, "ProcurementProject")
        lotes.append({"id": txt(kid(lot, "ID")), "nombre": txt(kid(lp, "Name")),
                      "sin_iva": txt(path(lp, "BudgetAmount", "TaxExclusiveAmount")),
                      "cpv": [txt(x) for x in lot.iter() if ln(x.tag) == "ItemClassificationCode"]})
    return {
        "fuente": fuente,
        "id": txt(kid(e, "id")),
        "updated": txt(kid(e, "updated")),
        "enlace": link.get("href") if link is not None else None,
        "titulo": txt(kid(e, "title")),
        "expediente": txt(kid(cfs, "ContractFolderID")),
        "estado": txt(kid(cfs, "ContractFolderStatusCode")),
        "organo": txt(path(cfs, "LocatedContractingParty", "Party", "PartyName", "Name")),
        "objeto": txt(kid(pp, "Name")),
        "sin_iva": txt(kid(ba, "TaxExclusiveAmount")),
        "con_iva": txt(kid(ba, "TotalAmount")),
        "cpv": [txt(x) for x in pp.iter() if ln(x.tag) == "ItemClassificationCode"] if pp is not None else [],
        "lotes": lotes,
        "cierre_fecha": txt(kid(dl, "EndDate")),
        "cierre_hora": txt(kid(dl, "EndTime")),
        "pcap": docs(cfs, "LegalDocumentReference"),
        "ppt": docs(cfs, "TechnicalDocumentReference"),
        "fecha_publicacion": fecha_cn(cfs),
    }


def licitaciones_del_dia(zips, fecha):
    mejor, borradas = {}, {}
    for fuente, ruta in zips.items():
        with zipfile.ZipFile(ruta) as z:
            for nombre in z.namelist():
                if not nombre.endswith(".atom"):
                    continue
                with z.open(nombre) as f:
                    for _, el in ET.iterparse(f, events=("end",)):
                        t = ln(el.tag)
                        if t == "entry":
                            r = parse_entry(el, fuente)
                            el.clear()
                            if r and r["id"]:
                                cur = mejor.get(r["id"])
                                if cur is None or (r["updated"] or "") > (cur["updated"] or ""):
                                    mejor[r["id"]] = r
                        elif t == "deleted-entry":
                            ref, when = el.get("ref"), el.get("when") or ""
                            if ref and when > borradas.get(ref, ""):
                                borradas[ref] = when
                            el.clear()
        print(f"[parse] {fuente}: acumuladas {len(mejor)} entradas, {len(borradas)} borradas")
    res = [r for i, r in mejor.items()
           if r["fecha_publicacion"] == fecha and not (i in borradas and borradas[i] >= (r["updated"] or ""))]
    return res


# ---------------------------------------------------------------- filtro
def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def preseleccionar(rows, maximo):
    out = []
    for r in rows:
        cpvs = r["cpv"] + [c for l in r["lotes"] for c in l["cpv"]]
        texto = " ".join(filter(None, [r["titulo"], r["objeto"]] + [l["nombre"] or "" for l in r["lotes"]]))
        cpv_tic = any(c and c[:2] in ("72", "48") for c in cpvs)
        kw = bool(KW.search(texto))
        if not (cpv_tic or kw):
            continue
        imp = num(r["sin_iva"])
        if imp is not None and imp >= maximo:
            continue
        avisos = []
        if not imp:
            avisos.append("importe 0 o vacío: revisar a mano")
        if r["lotes"]:
            avisos.append(f"{len(r['lotes'])} lotes: revisar a mano")
        if NO_TIC.search(texto):
            avisos.append("posible hardware/no TIC")
        if r["fuente"] == "1044":
            avisos.append("1044: el importe con IVA no viene en el Atom; contrastar con el pliego")
        r.update(importe=imp, cpv_tic=cpv_tic, palabra_clave=kw, avisos=avisos)
        out.append(r)
    out.sort(key=lambda r: (not r["cpv_tic"], "posible hardware/no TIC" in r["avisos"], r["importe"] or 0))
    return out


def escribir_candidatas(cands, fecha, dir_salida, maximo):
    os.makedirs(dir_salida, exist_ok=True)
    base = os.path.join(dir_salida, f"candidatas_{fecha.replace('-', '')}")
    json.dump(cands, open(base + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    eur = lambda v: f"{v:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".") if v else "no consta"
    lineas = [f"# Candidatas del {fecha} (< {eur(maximo)} sin IVA)", "",
              f"{len(cands)} candidatas por CPV 72/48 o palabra clave. Revisa a mano título y pliegos, "
              "clasifica en A/B y pasa los expedientes elegidos a `--pliegos`.", "",
              "| # | Fuente | CPV TIC | Expediente | Órgano | Título | Sin IVA | Cierre | Avisos |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for i, r in enumerate(cands, 1):
        tit = (r["titulo"] or "").replace("|", "/").replace("\n", " ")[:140]
        exp = f"[{r['expediente']}]({r['enlace']})" if r["enlace"] else r["expediente"]
        cierre = f"{r['cierre_fecha'] or ''} {(r['cierre_hora'] or '')[:5]}".strip() or "no consta"
        lineas.append(f"| {i} | {r['fuente']} | {'sí' if r['cpv_tic'] else 'no'} | {exp} | {r['organo']} | "
                      f"{tit} | {eur(r['importe'])} | {cierre} | {'; '.join(r['avisos'])} |")
    open(base + ".md", "w", encoding="utf-8").write("\n".join(lineas) + "\n")
    return base + ".md"


# ---------------------------------------------------------------- pliegos
def permitido(uri):
    """Devuelve (True, '') o (False, motivo) según el robots.txt conocido de cada portal."""
    if "contratosdegalicia.gal" in uri:
        return False, "contratosdegalicia.gal prohíbe visitas automáticas y usa reCAPTCHA: descarga manual"
    if "contractaciopublica.cat" in uri:
        h = datetime.now().hour
        if 7 <= h < 18:
            return False, "contractaciopublica.cat solo admite visitas automáticas de 18:00 a 07:00"
    return True, ""


def paginas_con(texto, patron):
    rx = re.compile(patron, re.I)
    return sorted({n for n, p in enumerate(texto.split("\f"), 1) if rx.search(p)})


def bajar_pliegos(cands, elegidos, dir_salida):
    sel = cands if elegidos == ["todas"] else [r for r in cands if r["expediente"] in elegidos]
    faltan = set(elegidos) - {r["expediente"] for r in sel} - {"todas"}
    if faltan:
        print(f"[pliegos] expedientes no encontrados entre las candidatas: {', '.join(sorted(faltan))}")
    tiene_pdftotext = shutil.which("pdftotext") is not None
    if not tiene_pdftotext:
        print("[pliegos] aviso: pdftotext no está en el PATH; se descargan los PDF sin extraer texto")
    informe = []
    for r in sel:
        carpeta = os.path.join(dir_salida, "pliegos", re.sub(r"[^\w.-]+", "_", r["expediente"]))
        os.makedirs(carpeta, exist_ok=True)
        docs_ = [("PCAP", d) for d in r["pcap"]] + [("PPT", d) for d in r["ppt"]]
        if not docs_:
            informe.append((r, "PCAP/PPT", None, "el Atom no enlaza pliegos; buscar en el portal de origen"))
        for tipo, d in docs_:
            uri = d["uri"]
            if not uri:
                continue
            ok, motivo = permitido(uri)
            if not ok:
                informe.append((r, tipo, None, motivo))
                continue
            destino = os.path.join(carpeta, f"{tipo}_{re.sub(r'[^\w.-]+', '_', d['nombre'] or 'doc')}")
            if not destino.lower().endswith(".pdf"):
                destino += ".pdf"
            try:
                if not os.path.exists(destino):
                    descargar(uri, destino)
                    time.sleep(PAUSA)
                with open(destino, "rb") as f:
                    if f.read(5) != b"%PDF-":
                        informe.append((r, tipo, destino, "lo descargado no es un PDF"))
                        continue
                claves = {}
                if tiene_pdftotext:
                    txt_ = destino[:-4] + ".txt"
                    subprocess.run(["pdftotext", "-enc", "UTF-8", "-layout", destino, txt_],
                                   check=False, capture_output=True)
                    texto = open(txt_, encoding="utf-8", errors="replace").read()
                    claves = {k: paginas_con(texto, p)[:8] for k, p in CLAVES_PLIEGO.items()}
                informe.append((r, tipo, destino, claves))
                print(f"[pliegos] {r['expediente']} {tipo}: ok")
            except Exception as ex:  # noqa: BLE001
                informe.append((r, tipo, None, f"error: {ex}"))
                print(f"[pliegos] {r['expediente']} {tipo}: {ex}")
    lineas = ["# Pliegos descargados", "",
              "Páginas de cada PDF donde aparece cada dato, para rellenar las fichas (qué piden, cuánto pagan, "
              "baremo y cierre).", ""]
    for r, tipo, destino, info in informe:
        lineas.append(f"## {r['expediente']} · {tipo}")
        lineas.append(f"{r['titulo']}")
        if isinstance(info, dict):
            lineas.append(f"- Archivo: `{destino}`")
            for k, pags in info.items():
                lineas.append(f"- {k}: págs. {', '.join(map(str, pags)) or 'no encontrado'}")
        else:
            lineas.append(f"- No descargado: {info}")
        lineas.append("")
    ruta = os.path.join(dir_salida, "pliegos.md")
    open(ruta, "w", encoding="utf-8").write("\n".join(lineas))
    return ruta


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Busca licitaciones TIC de un día en los datos abiertos de PLACSP.")
    ap.add_argument("--fecha", required=True, help="Día de publicación, AAAA-MM-DD")
    ap.add_argument("--max", type=float, default=70000, help="Importe máximo sin IVA (por defecto 70000)")
    ap.add_argument("--pliegos", help="Expedientes separados por comas, o 'todas', para bajar sus pliegos")
    ap.add_argument("--zips", default="datos/zips", help="Carpeta de caché de los ZIP (por defecto datos/zips)")
    ap.add_argument("--salida", default="salida", help="Carpeta de resultados (por defecto salida)")
    ap.add_argument("--refrescar", action="store_true", help="Vuelve a descargar los ZIP aunque estén en caché")
    a = ap.parse_args()

    fecha = datetime.strptime(a.fecha, "%Y-%m-%d").strftime("%Y-%m-%d")
    zips = obtener_zips(fecha[:7].replace("-", ""), a.zips, a.refrescar)
    dia = licitaciones_del_dia(zips, fecha)
    print(f"[filtro] {len(dia)} licitaciones nuevas publicadas el {fecha}")
    cands = preseleccionar(dia, a.max)
    md = escribir_candidatas(cands, fecha, a.salida, a.max)
    print(f"[filtro] {len(cands)} candidatas TIC < {a.max:.0f} € sin IVA -> {md}")
    if a.pliegos:
        elegidos = [x.strip() for x in a.pliegos.split(",") if x.strip()]
        print(f"[pliegos] informe -> {bajar_pliegos(cands, elegidos, a.salida)}")


if __name__ == "__main__":
    sys.exit(main())
