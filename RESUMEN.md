# Cómo se construyó la búsqueda de licitaciones TIC

Objetivo: sacar todas las licitaciones de desarrollo web, software o IA publicadas en España el 24/11/2026 con presupuesto inferior a 70.000 € sin IVA. De cada una había que extraer, a partir de los pliegos, qué piden, cuánto pagan, el baremo y el cierre.

**Resultado:**
- 13 licitaciones: 1 de nivel A y 12 de nivel B, en [resultado.md](resultado.md).
- Publicado también como [documento compartible](https://claude.ai/artifact/T92FWC9r2ULBqVGFKhDKnk).

## Cómo relanzar la búsqueda

```powershell
python buscar.py --fecha 2026-11-24
```

Esto genera `salida/candidatas_20261124.md` (y `.json`): las licitaciones nuevas del día con CPV 72/48 o palabra clave TIC y menos de 70.000 € sin IVA. Cada fila lleva avisos para la revisión manual: importe 0, lotes, posible hardware o importe del feed 1044.

Después de revisar la lista, se bajan los pliegos de las elegidas:

```powershell
python buscar.py --fecha 2026-11-24 --pliegos 2026-065,310/26
```

Esto los deja en `salida/pliegos/<expediente>/`. Además escribe `salida/pliegos.md` con las páginas de cada PDF donde aparecen importe, duración, prórroga, pago, baremo, baja anormal y cierre.

**Opciones:**

| Opción | Para qué sirve |
| --- | --- |
| `--max 70000` | Cambia el importe máximo sin IVA. |
| `--pliegos todas` | Baja los pliegos de todas las candidatas. |
| `--refrescar` | Vuelve a descargar los ZIP aunque estén en caché (`datos/zips/`). |

**Requisitos:** Python 3 (solo biblioteca estándar) y `pdftotext` (poppler) en el PATH.

La primera ejecución de un mes nuevo descarga unos 200 MB, entre 15 y 20 minutos. Con los ZIP en caché, el comando completo tarda unos 2 minutos.

**Lo que el comando no hace (sigue siendo manual):**
- Decidir qué candidatas son realmente TIC y si son de nivel A o B.
- Redactar los 4 bloques de cada ficha.

El comando deja todo preparado para eso: la lista con avisos, los PDF y las páginas donde buscar.

## Qué se hizo, paso a paso

1. **Descarga** (02/12/2026): los dos ZIP mensuales de datos abiertos de PLACSP, noviembre de 2026.
   - `sindicacion_643` son los perfiles PLACSP (183 MB).
   - `sindicacion_1044` son las plataformas autonómicas agregadas (13 MB).
   - Una sola petición por fichero, con User-Agent propio `licitaciones-mvp/0.1`. Con el User-Agent por defecto, el servidor responde «Request Rejected».
2. **Parseo del Atom/CODICE** con `xml.etree` en streaming. Fecha de publicación = primera `IssueDate` de un `ValidNoticeInfo` con `DOC_CN` en «Perfil del contratante» (no `<updated>`). Duplicados por `<id>`: se queda la entrada con `<updated>` más reciente, y se descartan las de `at:deleted-entry`.
   - Resultado: 54.773 entradas en total, de las que 576 son licitaciones nuevas del 24/11.
3. **Preselección** por CPV 72\*/48\* y palabras clave en castellano y catalán: 86 coincidencias. Con el filtro de importe quedan 42 candidatas.
4. **Revisión manual** de títulos y objetos: quedan 13. Se descartaron, por ejemplo, la anonimización manual de documentos, un lote de portátiles, mantenimiento de hardware y un servicio de comunicación.
5. **Pliegos**, según lo que permite cada portal:
   - **PLACSP y Euskadi:** descarga directa con pausa entre peticiones.
   - **contractaciopublica.cat:** su robots.txt solo admite visitas automáticas de 18:00 a 07:00. Se esperó y se descargó el 03/12 a las 00:40.
   - **contratosdegalicia.gal:** su robots.txt prohíbe las visitas automáticas y cada descarga pasa por reCAPTCHA. Se buscaron fuentes alternativas: no había enlaces en el Atom y el RSS de datos abiertos de la Xunta no trae documentos. Al final, el usuario bajó los 3 PDF desde el navegador.
6. **Extracción**: `pdftotext -layout` y una búsqueda con número de página. Cada dato de las fichas cita su página del PCAP, PPT o anexo.
7. **Redacción** de `resultado.md`, con tabla resumen, 13 fichas, descartadas y limitaciones, y publicación del documento.

## Hallazgos que conviene recordar

- **El importe del feed 1044 no es fiable.** No trae el importe con IVA. En AMTEGA, el `TaxExclusiveAmount` (29.040 €) era en realidad el importe con IVA; el pliego da 24.000 € sin IVA. Hay que contrastar siempre con el pliego.
- **Varias fórmulas de precio son imágenes** dentro del PDF (Madrid, ICUB, AMB) o salen desordenadas al extraer el texto (GLPI, AMTEGA). Se transcribe lo que hay y se marca como reconstruido.
- **Algunos pliegos tienen erratas.** En Burgos, la fórmula tal como está escrita premia la baja menor, y el importe aparece como 30.942 € en el texto y 30.492 € en la tabla.
- **El filtro por CPV no basta:** Madrid publica una plataforma SaaS con CPV 30211300 (hardware). Por eso también se filtra por palabras clave.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `buscar.py` | El comando: descarga, parseo, preselección, pliegos y localización de datos por página. |
| `resultado.md` | Entregable: las 13 fichas con los 4 bloques. |
| `RESUMEN.md` | Este documento. |
| `datos/zips/` | Caché de los ZIP de PLACSP (unos 200 MB). |
| `salida/` | Lo que genera cada ejecución: candidatas, pliegos y páginas localizadas. |
