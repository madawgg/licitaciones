# Licitaciones TIC publicadas el 24/11/2026 (< 70.000 € sin IVA)

**Fuente:** datos abiertos PLACSP (Ley 37/2007), ZIP mensuales de noviembre de 2026:
`sindicacion_643` (perfiles PLACSP) y `sindicacion_1044` (plataformas autonómicas agregadas).
Se descargaron una vez el 02/12/2026 con el User-Agent `licitaciones-mvp/0.1`.

**Método:**
- Fecha de publicación: primera `cbc:IssueDate` de un `ValidNoticeInfo` con `DOC_CN` y `PublicationMediaName` igual a «Perfil del contratante».
- Deduplicado por `<id>`: se conserva la entrada con `<updated>` más reciente y se descartan los `at:deleted-entry` posteriores.
- Resultado del parseo: 643 tiene 39.375 entradas, de las que 414 son del 24/11. 1044 tiene 15.398 entradas, de las que 162 son del 24/11.
- Preselección por CPV 72\*/48\* y por palabras clave en castellano y catalán: 86 candidatas. Tras la revisión manual de títulos y pliegos quedan **13**.

**Niveles:**
- **A:** desarrollo de software, web, apps o IA a medida.
- **B:** otros servicios de software (mantenimiento, SaaS, plataformas, oficina técnica web, licencias con servicios).

**Cómo citar:** «PCAP p.N» o «Anexo p.N» remite a la página del PDF extraído con `pdftotext`. «Atom» indica que el dato sale del XML de PLACSP.

## Tabla resumen

| # | Nivel | Expediente | Órgano | Título (resumido) | Sin IVA | Con IVA | Cierre | Pliegos leídos |
|---|---|---|---|---|---|---|---|---|
| 1 | A | CONMIX-0310/2026 | Ajuntament de Reus | Digitalización y clasificación automática con IA del archivo de RRHH + chatbot con IA generativa | 28.181,76 € | 34.099,93 € | 09/12/2026 23:59 | Sí |
| 2 | B | 006_26001719 | Institut de Cultura de Barcelona | Oficina técnica de proyectos web del ICUB | 57.953,80 € | 70.124,10 € | 28/12/2026 12:00 | Sí |
| 3 | B | 8004330008-2026-0011604 | Diputació de Tarragona | Plataforma GLPI en modalidad SaaS + mantenimiento y soporte | 57.600,00 € | 69.696,00 € | 02/12/2026 14:00 (vencido) | Sí |
| 4 | B | 2026-065 | Gerencia Calvià 2000 | SaaS A3innuva (RRHH y nóminas): implantación, migración y mantenimiento | 60.450,00 € | 73.144,50 € | 09/12/2026 23:59 | Sí |
| 5 | B | 300/2026/00590 | Ayto. Madrid – Área de Cultura, Turismo y Deporte | Plataforma de clubes de lectura virtuales + licencias de ebooks | 28.820,96 € | 34.873,36 € | 11/12/2026 23:59 | Sí |
| 6 | B | 2026000129/SERV/HAC | Ayto. Burgos – Modernización y Digitalización | Mantenimiento de la firma biométrica VIDsigner y del control de presencia Evalos (2 lotes) | 25.200,00 € | 30.492,00 € | 10/12/2026 23:59 | Sí |
| 7 | B | 310/26 | Ayto. Santander | Licencias DocuWare + bolsa de 50 h técnicas | 23.170,00 € | 28.035,70 € | 10/12/2026 23:59 | Sí |
| 8 | B | 2026/CO_SSUM/0046 | Ayto. Vitoria-Gasteiz – Modernización | Soporte y mantenimiento de 10 licencias CA-Plex | 44.628,09 € | 54.000,00 € | 16/12/2026 14:00 | Sí |
| 9 | B | 2026CONTRA000112 | Ayto. Antequera | 3 licencias Autodesk AEC Collection (3 años) + soporte técnico | 33.600,00 € | 40.656,00 € | 09/12/2026 23:59 | Sí |
| 10 | B | 26/ANT/59252 | Universidad de Sevilla | Licencia ChemDraw University con mantenimiento y soporte | 21.098,00 € | 25.528,58 € | 10/12/2026 18:00 | Sí |
| 11 | B | 914787/26 | Àrea Metropolitana de Barcelona | Suscripción de licencias BIMcollab (36 meses) | 32.793,00 € | 39.679,53 € | 09/12/2026 14:00 | Sí |
| 12 | B | 2611MS04 | CCMA, SA | Renovación de suscripciones Red Hat (RHEL + JBoss EAP) | 22.000,00 € | 26.620,00 € | 09/12/2026 13:00 | Sí |
| 13 | B | PcPG/2026/829652 (AMT-2027-0009) | AMTEGA (Xunta de Galicia) | Suscripciones del software de dictado Invox (IML de Galicia), 3 años | 24.000,00 € | 29.040,00 € | 11/12/2026 14:00 | Sí (descarga manual) |

**Total:** 1 de nivel A y 12 de nivel B. Las 13 tienen la ficha completa a partir de los pliegos.

Los pliegos de contractaciopublica.cat se descargaron el 03/12/2026 a las 00:40, dentro de la franja `Visit-time: 18:00-07:00` de su robots.txt.

---

## Fichas

### 1. [A] Reus: sistema de digitalización y clasificación con IA y chatbot de RRHH
- **Expediente:** CONMIX-0310/2026 · **Órgano:** Ajuntament de Reus · **Fuente:** 1044
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/d1a0b606-81fb-462d-b1c7-4766eb3b33f6/300948441
- **Qué piden** (PCAP p.4; PPT):
  - Suministrar e implantar un sistema que digitalice y clasifique automáticamente con IA el archivo en papel de RRHH; la digitalización la hará el personal municipal.
  - Un asistente virtual web o chatbot conversacional, integrado en la intranet, que use IA generativa sobre la normativa, las instrucciones y el convenio laboral.
  - Un año de soporte, mantenimiento y servicio en la nube.
  - Exige cumplir el RGPD, el ENS y el Reglamento (UE) 2024/1689 de IA (PCAP p.16).
- **Cuánto pagan:**
  - Importe: 28.181,76 € sin IVA; presupuesto base de 34.099,93 € con IVA (PCAP p.5).
  - Desglose con IVA: 22.746,19 € para el sistema de digitalización, 4.549,24 € para el chatbot y 6.804,51 € para el año de soporte y nube.
  - Valor estimado: 33.818,11 €, que incluye un 20 % de modificaciones.
  - El precio se calculó por horas: 53,71 €/h para el jefe de proyecto, 44,76 €/h para el consultor de IA y 35,81 €/h para el programador sénior web, sin IVA (PCAP p.6).
  - Duración: 1 año y 6 meses; 6 meses de implantación y 1 año de soporte (PCAP p.9).
  - Prórroga: no consta en el apartado D.
  - Pago: cada sistema se factura con el acta de recepción; el soporte y la nube, trimestralmente por servicios prestados (PPT p.35, apartado 18).
- **Baremo** (PCAP p.13; procedimiento abierto simplificado sumario, todos los criterios automáticos, 100 puntos):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio del sistema de digitalización y clasificación (máx. 18.798,50 € sin IVA) | 67 | Fórmula literal: «Pi = Pmax * (IMax – Ov ) / (IMax – Om)». Om = importe más bajo ofertado, Ov = importe del licitador, IMax = importe máximo de licitación (todo sin IVA). Se redondea a dos decimales. |
| Precio del asistente virtual o chatbot (máx. 3.759,70 € sin IVA) | 13 | Misma fórmula. |
| Precio del soporte, mantenimiento y nube (máx. 5.623,56 € sin IVA) | 20 | Misma fórmula. |

  - **Baja anormal** (PCAP p.15), sobre el precio global (suma de los tres precios):
    - con un licitador, más de 25 puntos porcentuales por debajo del presupuesto base;
    - con dos, más de 20 puntos por debajo de la otra oferta;
    - con tres, más de 10 puntos por debajo de la media, excluyendo de la media la oferta más alta si la supera en más de 10 puntos;
    - con cuatro o más, más de 10 puntos por debajo de la media, con una regla de exclusión análoga.
- **Cierre:** 09/12/2026 a las 23:59 (Atom). El PCAP p.18 fija 10 días hábiles desde la publicación. Presentación con la herramienta «presentació telemàtica d'ofertes» del Perfil del Contractant del Ajuntament de Reus (eLicita AOC), sin acto público de apertura (PCAP p.18, 26).
- **Pliegos:**
  - PCAP: https://contractaciopublica.cat/portal-api/descarrega-document/302831738/E999FA2A65356B7BF6DAA741DECA3B64
  - PPT: https://contractaciopublica.cat/portal-api/descarrega-document/302831740/26E0714757E8ACC66A0232185C227FD5

### 2. [B] ICUB: oficina técnica de proyectos web
- **Expediente:** 006_26001719 · **Órgano:** Institut de Cultura de Barcelona · **Fuente:** 1044
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/11d02b68-ffda-455e-9986-2ff66b62ef0f/300946888
- **Qué piden** (PPT p.1; PCAP p.9–10):
  - Una oficina técnica que planifique, coordine y haga el seguimiento de los proyectos web, aplicaciones y servicios digitales del ICUB.
  - Capacidad de análisis y de definición de soluciones tecnológicas.
  - Perfiles: un ingeniero sénior/coordinador y un ingeniero júnior, con formación en Drupal 10 o superior (mínimo 40 h).
- **Cuánto pagan:**
  - Importe: 57.953,80 € sin IVA, más 12.170,30 € de IVA, total 70.124,10 € (PCAP p.4).
  - Sistema de precio: precios unitarios, como máximo 66,44 €/h el sénior/coordinador y 27,18 €/h el júnior (PCAP p.21).
  - Valor estimado: 278.178,24 €, con prórrogas y modificaciones (PCAP p.6). Por eso el contrato está sujeto a regulación armonizada.
  - Duración: 1 año desde el 01/01/2027 (PCAP p.7).
  - Prórroga: hasta 3 años adicionales (PCAP p.7).
  - Pago: factura electrónica mensual por las prestaciones ejecutadas, conformada en un máximo de 10 días naturales (PCAP p.28).
- **Baremo** (PCAP p.17–23):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| B1 Propuesta metodológica y organización del servicio | 15 | Juicio de valor; plan de trabajo de 15 páginas como máximo. |
| B2 Propuesta de coordinación y gobernanza | 15 | Juicio de valor. |
| B3 Propuesta técnica en definición de soluciones digitales | 15 | Juicio de valor. |
| C1 Oferta económica | 25 | 15 puntos al precio/hora sénior y 10 al júnior. El precio unitario más bajo admisible se lleva el máximo y el resto se reparte con la fórmula municipal (Decreto de Alcaldía del 22/06/2017, modificado el 22/02/2018). La fórmula es una imagen en el PDF y no se pudo extraer literalmente. |
| C2 Mejora del seguimiento de proyectos | 10 | 5 puntos por sistema de KPI o cuadros de mando; 5 por monitorización automatizada o dashboards. |
| C3 Periodicidad y detalle del reporting | 10 | Informe quincenal adicional = 3 o semanal = 5; informes ejecutivos para dirección, hasta 5. |
| C4 Gestión de riesgos e incidencias | 10 | Clasificación y priorización = 3; procedimientos de respuesta y escalado = 3; resto hasta 10 según el PCAP p.22. |

  - **Baja anormal:** oferta un 10 % por debajo de la media aritmética de las ofertas presentadas; con un único licitador, bajada de precio superior al 20 % sobre el presupuesto neto (PCAP p.23).
- **Cierre:** 28/12/2026 a las 12:00 (Atom; el PCAP p.14 fija el límite a las 12:00 del último día). Presentación exclusiva en el Portal de licitación electrónica del Ajuntament de Barcelona, https://seuelectronica.ajuntament.barcelona.cat/licitacioelectronica (PCAP p.14).
- **Pliegos:**
  - PCAP: https://contractaciopublica.cat/portal-api/descarrega-document/302826009/E8190E4A7D8E7BD2CB13D6FB2B32D99A
  - PPT: https://contractaciopublica.cat/portal-api/descarrega-document/302826013/5B3033364B2C3E6B5036D7301CFB97A9

### 3. [B] Diputació de Tarragona: GLPI en SaaS
- **Expediente:** 8004330008-2026-0011604 · **Órgano:** Diputació de Tarragona · **Fuente:** 1044
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/eed8f7af-3fd6-4bdd-b7a7-de98a64f5c05/300948818
- **Qué piden** (PPT p.3):
  - Plataforma de gestión de tickets GLPI en SaaS: licencias de uso para un máximo de 50 técnicos, hosting y mantenimiento avanzado.
  - Da servicio a la Diputació y a los Consells Comarcals del Camp de Tarragona, Terres de l'Ebre y Baix Penedès.
  - Incluye ventanas de mantenimiento programado, copias de seguridad, sesiones informativas y requisitos de soberanía del dato y de transición.
- **Cuánto pagan:**
  - Importe: 57.600,00 € sin IVA, más 12.096,00 € de IVA, total 69.696,00 € (PCAP p.3).
  - Valor estimado: 59.904 €, que incluye un 4 % de modificaciones.
  - Duración: 4 años desde el 01/01/2027 (PCAP p.4).
  - Prórroga: no (PCAP p.4).
  - Pago: anual al inicio de cada suscripción (2027–2030), una vez activada y comprobada; factura electrónica Facturae o e.Fact (PCAP p.5–6).
- **Baremo** (PCAP Annex XII p.41–43; todos los criterios automáticos):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica | 20 | Fórmula extraída por `pdftotext`: «Pv = [1 − (Ov −ILOm) × 1 × P (VP)]», con «VP= 1» e «IL = 57.600,00 €». El maquetado no se lee bien; parece Pv = [1 − (Ov − Om)/IL × 1/VP] × P. La mayor baja obtiene 20 puntos. |
| 2.1 Disponibilidad de la plataforma | 10 | 99,01–99,49 % = 2; 99,50–99,74 % = 5; 99,75 % o más = 10, con documento del proveedor de nube. |
| 2.2 Mejoras de mantenimiento | 15 | Horario ampliado, paradas fuera del horario laboral y política de backups: 2, 3,5 o 5 puntos cada una. |
| 2.3 Plugins adicionales | 30 | Control remoto integrado = 10; IA de clasificación y enrutado de tickets = 10; chatbot con IA generativa = 5; mantenimiento predictivo de activos = 5. |
| 2.4 Explotación de datos e integración | 15 | Analítica integrada = 10; API con SITMUN = 5. |
| 2.5 Movilidad | 10 | Notificaciones push o por chat = 7; gestión documental móvil = 3. |

  - **Baja anormal** (Annex XII p.43–44), calculada sobre la puntuación total:
    - con un licitador: precio un 25 % por debajo del presupuesto y, además, más del 80 % de los puntos no económicos;
    - con dos: puntuación total más de un 20 % superior a la más baja;
    - con tres o más: puntuación más de un 10 % superior a la media, excluyendo antes las inferiores al 90 % de la media.
- **Cierre:** 02/12/2026 a las 14:00 (Atom). **Ya ha vencido.** Presentación electrónica en la Plataforma de contratación electrónica de la Diputació, con alta previa en su Registro de licitadores y su software de sobres (PCAP p.13).
- **Pliegos:**
  - PCAP: https://contractaciopublica.cat/portal-api/descarrega-document/302833707/406E60BB62A68B7FB33DFBB90FC218CB
  - PPT: https://contractaciopublica.cat/portal-api/descarrega-document/302833708/F0D0A561A41B7722591273E3D01DBEE3

### 4. [B] Calvià 2000: SaaS A3innuva de RRHH y nóminas
- **Expediente:** 2026-065 · **Órgano:** Gerencia Calvià 2000 · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OBl0NRQx0YEmMOlAXxDEjw%3D%3D
- **Qué piden** (PPT p.1):
  - Implantar A3innuva Laboral–Nóminas (hasta 800 trabajadores), con los módulos de formación y WebServices, en suscripción SaaS para 8 usuarios concurrentes.
  - Análisis funcional, configuración, migración de datos desde A3EQUIPO y puesta en marcha.
  - Mantenimiento con soporte, actualizaciones y formación continua durante todo el contrato. Se exige ser Partner Gold de Wolters Kluwer.
- **Cuánto pagan:**
  - Importe: 60.450,00 € sin IVA, más 12.694,50 € de IVA, total 73.144,50 € (PCAP p.2). El valor estimado es igual, 60.450 € (PCAP p.3).
  - Sistema de precio: precios unitarios máximos según el modelo de oferta (PCAP p.2).
  - Duración: 3 años desde la formalización (PCAP p.3).
  - Prórroga: no se admite (PCAP p.4).
  - Pago: factura mensual por correo a facturas@calvia2000.es; Calvià 2000 aprueba la conformidad en 30 días desde la entrega (PCAP p.8).
- **Baremo** (PCAP p.12–14):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Valoración económica | 80 | Fórmula literal: «(OfM / OfP) x PUN». OfM = oferta menor válida, OfP = oferta del licitante, PUN = puntos del criterio precio. |
| 2.1 Conocimiento funcional de la aplicación | 4 | Juicio de valor sobre una demostración práctica, por niveles (100/75/50/25/0 %). |
| 2.2 Diagnóstico y resolución de incidencias | 5 | Juicio de valor sobre la demostración. |
| 2.3 Normativa laboral, fiscal y de Seguridad Social | 3 | Juicio de valor sobre la demostración. |
| 2.4 Organización del soporte, priorización y escalado | 5 | Juicio de valor sobre la demostración. |
| 2.5 Comunicación y atención al usuario | 3 | Juicio de valor sobre la demostración. |

  - **Baja anormal:** «Los indicados reglamentariamente» (PCAP p.7, apartado K).
- **Cierre:** 09/12/2026 a las 23:59 (Atom). Presentación electrónica por PLACSP; las consultas se admiten hasta 2 días hábiles antes del cierre (PCAP p.7).

### 5. [B] Madrid: plataforma de clubes de lectura virtuales
- **Expediente:** 300/2026/00590 · **Órgano:** Área de Gobierno de Cultura, Turismo y Deporte (Ayto. Madrid) · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8B%2BBQLiuBxw3vLk2DU2Ddg%3D%3D
- **Qué piden** (PPT p.1; PCAP Anexo I p.35):
  - Arrendar una plataforma de gestión de clubes de lectura virtual de las bibliotecas municipales, con las salas de lectura, las licencias de libros electrónicos y el mantenimiento.
  - Software, hardware y comunicaciones incluidos.
  - Servicio de asistencia técnica con tiempos máximos de respuesta.
- **Cuánto pagan:**
  - Importe: 28.820,96 € sin IVA, más 6.052,40 € de IVA, total 34.873,36 € (Anexo I p.37). El valor estimado, 57.641,92 €, incluye la prórroga.
  - Duración: 24 meses, con inicio previsto el 01/12/2026 (Anexo I p.39).
  - Prórroga: hasta 24 meses más; duración máxima de 4 años (Anexo I p.39).
  - Pago: factura trimestral por 1/8 del importe adjudicado, a través de FACe si supera 5.000 € (Anexo I p.38–39).
- **Baremo** (Anexo I p.40–43):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica (descuento sobre el PBL sin IVA) | 35 | 35 puntos al mayor descuento y 0 a quien no descuente; el resto, proporcional. La fórmula del pliego es una imagen y no se pudo extraer. Variables literales: «Y: Puntuación resultante… M= Máxima puntuación (35 puntos). X: Descuento ofertado sobre el PBL sin IVA. K: Mayor descuento ofertado». |
| Plazo de resolución de incidencias | 20 | Por gravedad. Alta: <1 h = 12, 1–2 h = 10, 2–3 h = 8. Media: <8 h = 6, 8–12 h = 4, 12–24 h = 3. Baja: <24 h = 2, 24–72 h = 1. |
| Plazo de disponibilidad de ebooks | 15 | <8 h = 15, 8–12 h = 10, 12–16 h = 5, 16–20 h = 3, 20–24 h = 1, 24 h = 0. |
| Contenidos adicionales | 30 | 7,5 puntos por cada uno: audio y vídeo, videoconferencia, programación de contenidos/chat/foros por sala y foro general permanente. |

  - **Baja anormal** (Anexo I p.43–44): se suma a la baja en precio una «baja adicional» por cada mejora (de 0,02 % a 0,50 %). Umbrales:
    - con un licitador, baja total superior a 25 puntos porcentuales;
    - con dos, más de 20 puntos sobre la otra oferta;
    - con tres o más, al menos 10 puntos por encima de la media aritmética de las bajas totales.
    - Hay 5 días hábiles para justificarla.
- **Cierre:** 11/12/2026 a las 23:59 (Atom). Único sobre electrónico en PLACSP. Si el envío es en dos fases, se presenta en el Registro del Área de Cultura, Turismo y Deporte (Anexo I p.40).

### 6. [B] Burgos: mantenimiento de VIDsigner y del control de presencia Evalos
- **Expediente:** 2026000129/SERV/HAC · **Órgano:** Concejalía de Modernización Administrativa y Digitalización, Ayto. Burgos · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O9%2BDVW%2BvRuY4NavIWzMcHA%3D%3D
- **Qué piden** (PPT p.5–6, 9):
  - Mantenimiento correctivo, preventivo y adaptativo, nuevas versiones y soporte de dos sistemas.
  - Lote 1: firma electrónica biométrica VIDsigner (Validated ID) y sus tabletas de firma.
  - Lote 2: aplicación de control de presencia Evalos 8 (Primion-Digitek), con bolsa de horas técnicas.
  - Incluye acuerdos de nivel de servicio (ANS) por lote.
- **Cuánto pagan** (PCAP p.4):
  - Importe: 25.200,00 € sin IVA, total 30.492,00 € con IVA, para 3 años.
  - Por lote: el lote 1 cuesta 3.975 €/año sin IVA y el lote 2, 4.425 €/año sin IVA.
  - Valor estimado: 42.000 € con prórrogas.
  - Errata del propio pliego: el texto dice «30.942,00 €» y la tabla, 30.492 €.
  - Duración: 3 años (PCAP p.5).
  - Prórroga: anual, hasta 2 años (PCAP p.5).
  - Pago: abonos mensuales por las prestaciones realizadas, con factura conformada (PCAP p.15).
- **Baremo** (PCAP p.8–9):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Proposición económica (por lote, sobre el precio anual) | 100 | Fórmula literal: «Pi = Pmax (Ofx/Ofi)». Ofx = mayor porcentaje de baja que no incurra en temeridad, Ofi = porcentaje de baja de la oferta a valorar. |

  - Nota: tal como está escrita, la fórmula premia la baja menor. Parece una errata del pliego; se transcribe literal.
  - **Baja anormal:** criterios del art. 85 del RGLCAP (RD 1098/2001) y procedimiento del art. 149.4 LCSP (PCAP p.9).
- **Cierre:** 10/12/2026 a las 23:59 (Atom). El PCAP p.9 fija el 10.º día hábil a las 23:59. Presentación electrónica en PLACSP con la Herramienta de Preparación y Presentación de Ofertas.

### 7. [B] Santander: licencias DocuWare y bolsa de horas
- **Expediente:** 310/26 · **Órgano:** Junta de Gobierno del Ayto. de Santander · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3eYPthX%2B0J4ZDGvgaZEVxQ%3D%3D
- **Qué piden** (PPT p.1; Cuadro p.1–2):
  - Renovar las licencias, suscripciones, actualizaciones y soporte de la plataforma de gestión documental DocuWare ya implantada.
  - Como accesorio, una bolsa de 50 h de consultoría técnica para actualización, adaptación o migración de la plataforma.
- **Cuánto pagan** (Cuadro p.4–5, 14):
  - Importe: 23.170,00 € sin IVA, total 28.035,70 € con IVA.
  - Desglose sin IVA: licencias de 2027 por 5.600 €, de 2028 por 5.720 € y de 2029 por 5.850 €; bolsa de horas por 6.000 €.
  - Duración: 36 meses (del 01/01/2027 al 31/12/2029, según el PPT p.1).
  - Ampliación de plazo: «no procede». Prórroga: no consta.
  - Pago: una factura por año de licencia más las horas consumidas justificadas, por FACe o por la sede electrónica.
- **Baremo** (Cuadro p.8–10):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio | 75 | Fórmula literal: «P = 75 * (PL-Pov) / (PL-Pob)». PL = precio de licitación, Pov = oferta a valorar, Pob = oferta más baja. |
| Años como partner DocuWare | 10 | Más de 5 años = 2, más de 10 = 5, más de 15 = 8, más de 20 = 10. |
| Experiencia en entornos on premise equivalentes | 10 | 1–2 entornos = 2, 3–4 = 4, 6–7 = 8, 8 o más = 10. |
| Técnicos certificados | 5 | 1 = 1, 2 = 3, 3 = 4, 4 o más = 5. |

  - **Baja anormal:** oferta inferior en más de 10 puntos porcentuales a la media aritmética de las ofertas admitidas, con el procedimiento del art. 149 LCSP (Cuadro p.11).
- **Cierre:** 10/12/2026 a las 23:59 (Atom). El Cuadro p.6 fija 10 días hábiles desde la publicación, hasta las 23:59. Presentación electrónica en PLACSP (Cuadro p.7).

### 8. [B] Vitoria-Gasteiz: soporte y mantenimiento de 10 licencias CA-Plex
- **Expediente:** 2026/CO_SSUM/0046 · **Órgano:** Ayto. de Vitoria-Gasteiz, Concejala Delegada de Modernización de la Administración · **Fuente:** 1044
- **Enlace:** https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766529/es_doc/index.html
- **Qué piden** (PPT p.2):
  - Soporte y mantenimiento de primer nivel, en castellano, de 10 licencias perpetuas de CA-Plex 7.x, del 01/01/2027 al 31/12/2029.
  - El Ayuntamiento tiene aplicaciones desarrolladas en CA Plex 7.2.x.
  - Se exige ser distribuidor autorizado y estar homologado por Broadcom.
- **Cuánto pagan** (PCAP p.6, 8):
  - Importe: 44.628,09 € sin IVA, más 9.371,91 € de IVA, total 54.000,00 €.
  - Anualidades: 18.000 € con IVA en cada uno de 2027, 2028 y 2029.
  - Duración: 36 meses.
  - Prórroga: no.
  - Pago: anual, sin abonos a cuenta.
- **Baremo** (PCAP p.11):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Oferta económica | 75 | Fórmula literal: «Puntuación oferta = puntuación máxima x (Baja oferta / Baja máxima)». Si la baja máxima es inferior al 10 %, se toma el 10 %. |
| Mejora 2.1: experiencia | 10 | 2 puntos por cada año de experiencia por encima de 5 años (sin fracciones). |
| Mejora 2.2: consultas fuera del soporte oficial | 15 | 0,5 puntos por cada consulta. |

  - **Baja anormal:** criterios objetivos del art. 85 del RGLCAP. En ofertas de un mismo grupo se toma solo la más baja (PCAP p.13).
- **Cierre:** 16/12/2026 a las 14:00 (Atom). Presentación electrónica exclusiva en la Plataforma de contratación de Euskadi (PCAP p.5).

### 9. [B] Antequera: licencias Autodesk AEC Collection con soporte
- **Expediente:** 2026CONTRA000112 · **Órgano:** Teniente de Alcalde de Contratación, Ayto. de Antequera · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Qyvu%2BZ7rojcaF6cS8TCh%2FA%3D%3D
- **Qué piden** (PPT p.1): suscripción de 3 licencias de Autodesk Architecture, Engineering & Construction Collection (AutoCAD, Revit, Civil 3D, InfraWorks, Navisworks…) durante 3 años para implantar BIM en Urbanismo y Obras. Incluye el soporte técnico de instalación y mantenimiento durante ese periodo.
- **Cuánto pagan:**
  - Importe: 33.600,00 € sin IVA, más 7.056,00 € de IVA, total 40.656,00 € (PCAP p.4). El valor estimado es de 33.600 € (PCAP p.5).
  - Duración: 36 meses desde la formalización, sin prórroga (PCAP p.5).
  - Pago: el suministro se paga a la entrega, con factura y acta de recepción. El soporte y mantenimiento anual se abona al final de cada periodo (PCAP p.20).
- **Baremo** (PCAP p.10–11):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Menor oferta económica | 100 | Fórmula literal: «Pt=(Ofx/Oft) x Pmax». Ofx = oferta más baja, Oft = oferta que se valora, Pmax = 100. Se toman dos decimales. |

  - **Baja anormal:** «De acuerdo con los parámetros establecidos en el artículo 85 del RGLCAP», con 5 días hábiles para justificarla (PCAP p.12).
- **Cierre:** 09/12/2026 a las 23:59 (Atom). Presentación electrónica en PLACSP (PCAP p.8).

### 10. [B] Universidad de Sevilla: licencia ChemDraw con mantenimiento y soporte
- **Expediente:** 26/ANT/59252 · **Órgano:** Rectorado de la Universidad de Sevilla · **Fuente:** 643
- **Enlace:** https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QbMA4HVOSVV9PLkba5eRog%3D%3D
- **Qué piden** (PPT p.1): renovar 1 año la licencia Signals ChemDraw University Edition Medium (151–300 usuarios) para docencia. Incluye soporte telefónico y actualización automática de versiones durante la vigencia.
- **Cuánto pagan** (Anexo I p.1):
  - Importe: 21.098,00 € sin IVA, más 4.430,58 € de IVA, total 25.528,58 €.
  - Sistema de precio: tanto alzado.
  - Duración: desde el 11/11/2026 (o la formalización) hasta el 10/11/2027.
  - Prórroga: no procede.
  - Pago: facturación anual anticipada a partir del 01/01/2027, por FACe.
- **Baremo** (Anexo III p.5):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Valoración económica del precio | 100 | Fórmula literal: «Puntos = Puntuación máxima x Oferta más baja / Oferta licitador». |

  - **Baja anormal:** supuestos del art. 85 del RGLCAP (RD 1098/2001) (Anexo III p.5).
- **Cierre:** 10/12/2026 a las 18:00 (Atom). Presentación electrónica exclusiva con la herramienta de PLACSP, en un archivo único (Anexo p.4).

### 11. [B] AMB: suscripción de licencias BIMcollab
- **Expediente:** 914787/26 · **Órgano:** Àrea Metropolitana de Barcelona · **Fuente:** 1044
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/570d7a9a-2ec6-4a26-89d0-4990beadccff/300948704
- **Qué piden** (PPT p.1–2): renovar las suscripciones de BIMcollab Zoom Pro (2 licencias flotantes) y BIMcollab Nexus Premium Plan (50 usuarios). Son las que usan los técnicos BIM del AMB para detectar colisiones y gestionar incidencias BCF.
- **Cuánto pagan:**
  - Importe: 32.793,00 € sin IVA, más 6.886,53 € de IVA, total 39.679,53 € (PCAP p.5–6). El valor estimado es de 32.793 €.
  - Anualidades: 13.226,51 € con IVA cada año (PCAP p.6).
  - Duración: 3 años (PCAP p.7).
  - Prórroga: no (PCAP p.7).
  - Pago: una factura por cada una de las 3 anualidades, previa verificación del suministro de las licencias; factura electrónica por e.Fact (PCAP p.17).
- **Baremo** (PCAP p.7–8; procedimiento abierto simplificado abreviado):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Importe total, sin IVA, de las suscripciones | 100 | Criterio de proporcionalidad: la oferta con el importe total mínimo obtiene 100 puntos; la que coincide con el importe de referencia, 0; la que lo excede queda excluida. La fórmula es una imagen en el PDF y no se pudo extraer. |

  - **Baja anormal:** parámetros del art. 85 del RGLCAP, según el art. 149 LCSP (PCAP p.8).
- **Cierre:** 09/12/2026 a las 14:00 (Atom). Presentación electrónica con la herramienta de la Plataforma de Serveis de Contractació Pública, en el perfil del AMB (PCAP p.9).
- **Pliegos:**
  - PCAP: https://contractaciopublica.cat/portal-api/descarrega-document/302832984/EF1E0635F2287EBC3D59A69CD4E58ECD
  - PPT: https://contractaciopublica.cat/portal-api/descarrega-document/302832987/98FF69252160B7565D9957764062280C

### 12. [B] CCMA: renovación de suscripciones Red Hat
- **Expediente:** 2611MS04 · **Órgano:** Corporació Catalana de Mitjans Audiovisuals, SA · **Fuente:** 1044
- **Enlace:** https://contractaciopublica.cat/ca/detall-publicacio/4f2c6e23-791f-4bcb-abf9-fda32fbc0089/300947898
- **Qué piden** (PPT p.1): renovar 1 año las suscripciones de 17 Red Hat Enterprise Linux Server Standard y de 1 Red Hat JBoss EAP 16-Core Standard. El mantenimiento actual vence el 14/01/2027.
- **Cuánto pagan:**
  - Importe: 22.000,00 € sin IVA, total 26.620,00 € con el 21 % de IVA (Quadre B2, PCAP p.18).
  - Duración: 1 año (Quadre C, PCAP p.19).
  - Prórroga: no (Quadre C, PCAP p.19).
  - Pago: transferencia el día 30 del mes siguiente a la factura; factura electrónica con firma avanzada y número de pedido (PCAP p.8). No hay condiciones especiales de pago (Quadre K, p.22).
- **Baremo** (Quadre H, PCAP p.20–21; procedimiento abierto «més simplificat»):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Proposición económica | 100 | Fórmula literal: «P = N·(Om/Ov)». N = puntuación máxima, Om = oferta más económica, Ov = oferta que se puntúa. Una oferta en blanco cuenta como el importe máximo; una a 0 €, como 1 €. |

  - **Baja anormal:** oferta un 20 % inferior a la media de las ofertas presentadas, con 5 días hábiles para justificarla (PCAP p.21).
- **Cierre:** 09/12/2026 a las 13:00 (Atom). Presentación telemática exclusiva en la Plataforma de Contractació Pública de la Generalitat, perfil de la CCMA, con Sobre Digital (PCAP p.4). Las consultas se admiten hasta el 04/12/2026 (PCAP p.5).
- **Pliegos:**
  - PCAP: https://contractaciopublica.cat/portal-api/descarrega-document/302829724/7FAD866EDDC8DBBACBE3752C26E01977
  - PPT: https://contractaciopublica.cat/portal-api/descarrega-document/302829725/925E93E27BC2C1A81C6AF6B604672CAA

### 13. [B] AMTEGA: suscripciones del software de dictado Invox
- **Expediente:** PcPG/2026/829652 (AMT-2027-0009) · **Órgano:** Axencia para a Modernización Tecnolóxica de Galicia · **Fuente:** 1044
- **Enlace:** https://www.contratosdegalicia.gal/licitacion?N=829652
- **Qué piden** (PPT p.3–5):
  - Renovar las suscripciones anuales de «Invox Medical» (Invox Genesis, Dictation y Aura) para el IMELGA durante 2027, 2028 y 2029.
  - Cubre dictado por voz, transcripción de audio a texto e informes estructurados generados con IA, para hasta 10 usuarios concurrentes o 3.000 informes al mes.
  - La solución ya está implantada desde 2025 por contrato menor.
  - Se exige una propuesta técnica no valorable, que solo sirve para comprobar el cumplimiento del PPT.
- **Cuánto pagan** (Hoja de especificaciones del PCAP p.1–4, 7, 9):
  - Importe: **24.000,00 € sin IVA**, más 5.040,00 € de IVA, total 29.040,00 €.
  - El Atom (1044) da 29.040 € como `TaxExclusiveAmount`, pero en realidad es el importe con IVA.
  - Desglose: 1 licencia Invox Medical a 8.000 €/año sin IVA, durante 3 anualidades (9.680 € con IVA en 2027). Valor estimado de 24.000 €.
  - Duración: 3 años.
  - Prórroga: no.
  - Pago: 3 facturas, una por anualidad, tras confirmar la activación anual del software (PCAP p.9).
- **Baremo** (PCAP p.6; criterio único, el precio):

| Criterio | Puntos | Cómo se calcula |
|---|---|---|
| Precio | 100 | Con una sola oferta, 100 puntos. Con 2 a 5 ofertas admitidas: «Vi=100×(Bi/Be)^(1/(8−n))». Con más de 5: «Vi=100×(Bi/Be)^(1/2)». Bi = baja de la oferta, Be = baja de la más económica, n = número de ofertas admitidas. Exponentes reconstruidos del maquetado de `pdftotext -raw`. |

  - **Baja anormal** (PCAP p.8): se presume temeraria la oferta cuya baja Bi supere en 10 o más puntos porcentuales la baja de referencia Br.
    - Con 5 ofertas o menos, Br es la baja media Bm.
    - Con más de 5, Br es la media de las bajas comprendidas en Bm ± σ (desviación típica).
- **Cierre:** 11/12/2026 a las 14:00 (Atom). El PCAP p.7 fija las 14:00 del día indicado en el anuncio. Presentación electrónica en el Sistema de Licitación Electrónica de la Xunta (SILEX), directamente en el portal (PCAP p.7).
- **Cómo se obtuvieron los pliegos:** contratosdegalicia.gal prohíbe las visitas automáticas en su robots.txt y protege cada descarga con reCAPTCHA. El PCAP, el PPT y los anexos del PCAP (en castellano) los descargó a mano el usuario desde el navegador el 03/12/2026.

---

## Descartadas en la revisión manual (motivo)

- **Departament de la Presidència PR-2027-50** (14.235,80 €): anonimización manual de documentos para el Portal de la Transparència. Es un servicio documental, no de software.
- **Consorci Informàtic de Menorca LIC_000014/2026** (15.185,56 €): mayoritariamente hardware. Incluye un lote 4 de licencia AutoCAD LT de solo 1.500 €; si el evaluador quiere el lote suelto, es la única pieza TIC.
- **Parlamento Vasco 962/2026** (45.700 €): mantenimiento de hardware y comunicaciones (Huawei, Mitel, HPE SimpliVity, librerías de cintas).
- **Fundación Mobility Lab Vitoria 2026-02** (42.000 €): servicio de comunicación y difusión (CPV 79340000), no de software.
- Otras exclusiones: fibra y firewall de Londres (telecomunicaciones), megafonía (hardware), y todas las de más de 70.000 € sin IVA.

## Limitaciones

1. **contractaciopublica.cat:** su robots.txt indica `Visit-time: 18:00-07:00` y `Crawl-delay: 1`. Los pliegos de las fichas 1, 2, 3, 11 y 12 se descargaron en una segunda pasada el 03/12/2026 a las 00:40, con una petición por fichero y 1,5 s de pausa.
2. **Importe con IVA en 1044:** no viene en el Atom y se tomó del pliego en todas las fichas. En AMTEGA, además, el `TaxExclusiveAmount` del Atom (29.040 €) es en realidad el importe con IVA; el pliego da 24.000 € sin IVA. Conviene contrastar siempre el importe del Atom 1044 con el pliego.
3. **AMTEGA / contratosdegalicia.gal:** el Atom no enlaza pliegos, el robots.txt prohíbe las visitas automáticas a las fichas y cada descarga pasa por reCAPTCHA. El RSS de datos abiertos de la Xunta no incluye documentos. Los PDF los descargó el usuario a mano y luego se procesaron. En un sistema diario, Galicia necesitaría una descarga manual o un acuerdo de reutilización con la Xunta.
4. **Fórmulas en imagen o mal maquetadas:**
   - Madrid (ficha 5), ICUB (ficha 2) y AMB (ficha 11) tienen la fórmula del precio como imagen; `pdftotext` no la extrae y se transcribe lo literal que la rodea.
   - En GLPI (ficha 3), la fórmula sale desordenada; se cita tal cual con una lectura propuesta.
   - Burgos (ficha 6) tiene una fórmula y un importe con erratas aparentes, transcritos tal cual.
5. **GLPI (ficha 3):** su plazo venció el 02/12/2026 a las 14:00, antes de poder leer el pliego. Se mantiene porque cumple el criterio de publicación del 24/11.
6. **Clasificación A/B:** es manual y se basa en el título y el objeto. La preselección por CPV 72/48 y palabras clave puede dejar fuera licitaciones con CPV atípico (por ejemplo, Madrid usa 30211300).
7. **Alcance del 24/11:** solo cuenta el primer `DOC_CN` en «Perfil del contratante». No se incluyen los anuncios previos, las rectificaciones ni los contratos menores (el feed 1044 es «SinMenores»).

## Cómo lo dejaría funcionando cada día y cómo lo convertiría en SaaS

1. **Cada día:** un cron diario descargaría el Atom incremental de PLACSP (643 y 1044) siguiendo los `rel="next"` desde el último `<updated>`, en vez del ZIP mensual. Lo complementaría con la API de búsqueda de TED (filtrada por país ES y CPV 72/48) y deduplicaría por expediente, NIF del órgano y número de anuncio TED.
2. **Pliegos:** una cola respetaría el robots.txt y las franjas horarias de cada portal (Cataluña de 18:00 a 07:00, Euskadi, Galicia…). Guardaría los PDF con hash y lanzaría `pdftotext`, y OCR cuando el texto venga vacío o como imagen.
3. **Extracción:** un LLM rellenaría los 4 bloques con salida JSON validada y cita de página, y un revisor humano solo vería los casos con 0 €, lotes o campos sin cita.
4. **Producto SaaS:** sería multi-tenant, con perfiles de interés por cliente (CPV, palabras clave, rango de importe, región, nivel A/B), alertas por email o Slack y ficha web por licitación con enlace al pliego. Se cobraría una suscripción por usuarios y por volumen de alertas.
5. **Valor añadido:** un histórico de adjudicaciones (CAN/RES) para estimar bajas medias por órgano y competidores, exportación a CRM y un asistente que precalcule la puntuación con la fórmula literal del pliego.
