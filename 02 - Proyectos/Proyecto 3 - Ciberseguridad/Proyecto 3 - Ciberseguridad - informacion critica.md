# Proyecto 3: ciberseguridad y cumplimiento para prestadores de salud

Información crítica para desarrollarlo. Actualizado el 21 de diciembre de 2026, con las correcciones de la [revisión crítica](<../../03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>). Complementa el [informe](<../../01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>), donde este proyecto queda quinto y condicionado. Las cifras que se repiten en varios archivos están en la [hoja de datos](<../../00 - Hoja de datos.md>).

**Cómo leer este archivo.** Cada dato lleva su fuente. "Inferencia" marca una conclusión propia a partir de la evidencia. "Solo búsqueda" marca un dato visto en resultados de búsqueda sin abrir la página. Las copias de texto de las fuentes primarias están en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/README.md>).

## 1. En cinco líneas

- **Qué es.** Preparar a hospitales y clínicas para cumplir la Ley 21.663 y acompañarlos cuando ocurre un incidente: diagnóstico, sistema de gestión, planes de continuidad, capacitación y reporte al CSIRT Nacional.
- **Por qué ahora.** Los deberes de los operadores de importancia vital (OIV), el reporte de incidentes y las sanciones rigen desde el 1-mar-2025 ([Carey](https://www.carey.cl/carey3/en/entry-into-force-of-the-cybersecurity-law)). La ANCI ya calificó a prestadores de salud como OIV en dos etapas ([Diario Oficial, 24-jul-2026](https://www.diariooficial.interior.gob.cl/publicaciones/2026/07/24/44507/01/2842835.pdf)).
- **Quién paga.** Prestadores de salud OIV, que tienen más deberes y multas mayores, y el resto de los hospitales y clínicas, con deberes básicos.
- **Riesgo principal.** El espacio ya lo ocupan empresas de seguridad y estudios de abogados, y el servicio exige credenciales y respuesta a toda hora. Además, no encontré ningún contrato de ciberseguridad de una clínica o un hospital chileno. Por eso el informe lo deja cuarto y condicionado: solo es viable con un socio que aporte esas dos cosas.
- **Lo que falta saber.** Cuántos prestadores OIV aún no tienen proveedor, cuánto pagan, y cuándo habrá certificadores autorizados por la ANCI.

## 2. La ley: Ley 21.663, Ley Marco de Ciberseguridad

Fuente de esta sección, salvo que se indique otra: [Diario Oficial, 8-abr-2024](https://www.diariooficial.interior.gob.cl/publicaciones/2024/04/08/43820/01/2475674.pdf). Copia local en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/Ley 21663 Marco de Ciberseguridad - DO 2024-04-08.txt>).

| Tema | Qué dice |
| --- | --- |
| Vigencia | La ley y la ANCI rigen desde el 1-ene-2025. Los artículos 5 (calificación de OIV), 8 (deberes de los OIV), 9 (reporte de incidentes) y el Título VII (infracciones y sanciones) rigen desde el 1-mar-2025. Lo fijó el DFL N°1-21.663, publicado el 24-dic-2024 ([Carey](https://www.carey.cl/carey3/en/entry-into-force-of-the-cybersecurity-law); [Cuatrecasas](https://www.cuatrecasas.com/es/latam/tecnologia-medios-digitales/art/ley-marco-ciberseguridad-entrada-vigencia-articulos-diferidos)) |
| Alcance en salud (art. 4) | Entre los servicios esenciales está la "prestación institucional de salud por entidades tales como hospitales, clínicas, consultorios y centros médicos" |
| Deberes de todos (art. 7) | Aplicar medidas permanentes de seguridad y reportar incidentes |
| Deberes de los OIV (art. 8) | a) sistema de gestión de seguridad de la información continuo; b) registro de sus acciones; c) planes de continuidad operacional y de ciberseguridad, certificados según el art. 28 y revisados al menos cada dos años; d) revisiones, ejercicios y simulacros continuos; e) medidas para reducir el impacto de un incidente; f) certificaciones del art. 28; g) informar a los potenciales afectados cuando la Agencia lo requiera; h) capacitación continua; i) delegado de ciberseguridad |
| Reporte (art. 9) | Alerta temprana en 3 horas; actualización en 72 horas, o en 24 horas si es un OIV con su servicio esencial afectado; plan de acción del OIV en 7 días corridos como máximo; informe final en 15 días corridos |
| Certificación (art. 28) | "sólo los organismos que sean parte del registro de entidades certificadoras autorizadas a cargo de la Agencia estarán habilitadas para emitir certificaciones válidas que esta ley exija". La ANCI "podrá homologar certificaciones técnicas internacionales" |
| Multas (art. 40) | Leves: hasta 5.000 UTM, o 10.000 si es un OIV. Graves: hasta 10.000 UTM, o 20.000. Gravísimas: hasta 20.000 UTM, o 40.000 |

**En pesos.** Con la UTM de diciembre de 2026 ($ 72.802), 40.000 UTM son unos $ 2.900 millones ([SII](https://www.sii.cl/valores_y_fechas/utm/utm2026.htm); solo búsqueda).

**Reglamentos.**

- Calificación de OIV: DS 285 de 2024.
- Reporte de incidentes: DS 295 de 2024.
- Según una instrucción general de la ANCI, las instituciones deben inscribirse en la plataforma de la Agencia para reportar ([BCN, Instrucción General N°1](https://www.bcn.cl/leychile/navegar?i=1213936); solo búsqueda).

## 3. Quiénes son los OIV de salud

| Etapa | Qué se calificó | Fuente |
| --- | --- | --- |
| Primera etapa | Resolución exenta 87 de 16-dic-2025: 915 OIV, entre ellos 114 instituciones prestadoras de salud públicas y privadas. La cifra de 114 es de ECIJA; no la conté en la resolución | [ECIJA](https://www.ecija.com/actualidad-insights/anci-publica-nomina-final-de-operadores-de-importancia-vital-bajo-la-ley-de-ciberseguridad/); [BCN](https://www.bcn.cl/leychile/navegar?idNorma=1219600) |
| Segunda etapa | Resolución exenta 187 de 21-jul-2026. Suma 8 instituciones de salud privadas: Clínica Alemana de Santiago, Clínica Magallanes, Clínica Redsalud Providencia, Instituto de Diagnóstico, Medical Policenter, Red Interclínica, Servisalud y UC Christus Servicios Clínicos. Suma también sociedades concesionarias de hospitales, entre ellas Consorcio de Salud Santiago Oriente, Sociedad Concesionaria Metropolitana de Salud, Salud Siglo XXI y San José | [Diario Oficial, 24-jul-2026](https://www.diariooficial.interior.gob.cl/publicaciones/2026/07/24/44507/01/2842835.pdf) |
| Criterio para privados | Prestadores privados acreditados de alta complejidad, según un listado que envió la Superintendencia de Salud. La resolución dice que "60 de los 124 prestadores institucionales de alta complejidad corresponden a prestadores privados" | Ídem |

Al 30-sep-2026 había 124 prestadores de atención cerrada de alta complejidad acreditados (60 privados y 64 públicos) y 39 de atención abierta de alta complejidad (36 privados) ([Boletín N°3-2026](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)).

## 4. Incidentes y presión externa

- La ANCI recibió 566 reportes de incidentes significativos entre enero y el 15-oct-2026, frente a 213 en 2025. En salud pasaron de unos 20 a casi 50 ([BioBio](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/de-pasillo/2026/11/07/ciberataques-a-servicios-esenciales-organismos-han-reportado-566-incidentes-significativos-en-2026.shtml)). El reporte es obligatorio desde el 1-mar-2025, así que los 213 cubren diez meses y no el año. En promedio mensual, pasó de unos 21 a unos 60 [Inferencia].
- En diciembre de 2025 se filtraron unos 250 GB de Clínica Dávila tras una intrusión externa, y el Sernac ofició a la clínica ([CNN Chile](https://www.cnnchile.com/pais/sernac-oficia-a-clinica-davila-y-a-servicios-medicos-por-filtracion-de-datos-sensibles-tras-hackeo_20251224/), [Meganoticias](https://www.meganoticias.cl/nacional/510235-sernac-oficia-clinica-davila-filtracion-de-datos-hackeo-24-12-2025.html)).
- La ley de datos personales (Ley 21.719) suma un segundo regulador desde el 15-oct-2027. La Ley 21.855, publicada el 23-nov-2026, movió a esa fecha la entrada en vigencia ([Garrigues](https://www.garrigues.com/es_ES/noticia/chile-aplaza-octubre-2027-entrada-vigencia-nueva-ley-proteccion-datos-personales-modifica), [Diario Constitucional](https://www.diarioconstitucional.cl/legislativo/publican-ley-que-posterga-la-entrada-en-vigor-de-la-normativa-sobre-proteccion-de-datos-personales)).

### Ley 21.719: deberes, sanciones y amonestación

Fuente, salvo que se indique otra: [Diario Oficial, 13-dic-2024](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf). Copia local en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/Ley 21719 Proteccion de Datos - DO 2024-12-13.txt>). Los artículos citados son los que la Ley 21.719 introduce en la Ley 19.628 (su artículo primero).

| Tema | Qué dice |
| --- | --- |
| Medidas de seguridad (art. 14 quinquies) | Medidas técnicas y organizativas "para garantizar un nivel de seguridad adecuado al riesgo", que incluyan, "entre otros", la seudonimización y el cifrado, la capacidad de restaurar los datos tras un incidente y la verificación regular de las medidas. Ante un incidente, el responsable debe acreditar que esas medidas existían y funcionaban |
| Reporte de vulneraciones (art. 14 sexies) | Reportar a la Agencia "por los medios más expeditos posibles y sin dilaciones indebidas" cuando exista "un riesgo razonable para los derechos y libertades de los titulares", y registrar cada caso. Si son datos sensibles, como los de salud, también hay que avisar a cada titular afectado, o publicar un aviso en un medio nacional si eso no es posible. A diferencia de la Ley 21.663, no fija un plazo en horas |
| Exigencia según tamaño (art. 14 septies) | Los estándares mínimos de seguridad se fijan según el tipo de dato, el tamaño de la empresa (Ley 20.416), la actividad y el volumen de datos |
| Evaluación de impacto (art. 15 ter) | Se hace antes de iniciar el tratamiento y se exige "siempre" en cuatro casos, entre ellos "b) Tratamiento masivo de datos o a gran escala" y "d) Tratamiento de datos sensibles y especialmente protegidos, en las hipótesis de excepción del consentimiento". La Agencia publicará una "lista orientativa" de los tratamientos que la requieren o no. No la encontré publicada (búsqueda del 21-dic-2026) |
| Datos de salud sin consentimiento (art. 16 bis) | Se permiten, entre otros casos, "e) Cuando el tratamiento sea necesario para fines de medicina preventiva o laboral, evaluación de la capacidad laboral del trabajador, diagnóstico médico, prestación de asistencia o tratamiento de tipo sanitario o social, o gestión de sistemas y servicios de asistencia sanitaria y social" |
| Infracciones gravísimas (art. 34 quáter) | Entre otras: "f) Omitir en forma deliberada la comunicación de las vulneraciones a las medidas de seguridad…" y "k) Incumplir la obligación establecida en el artículo 15 ter, en los casos que corresponda". Infringir las medidas de seguridad o no comunicar ni registrar una vulneración son infracciones graves (art. 34 ter, letras j y k) |
| Multas (art. 35) | Leves: amonestación escrita o hasta 5.000 UTM. Graves: hasta 10.000 UTM. Gravísimas: hasta 20.000 UTM. Con reincidencia, hasta tres veces el monto |
| Empresas grandes que reinciden (art. 35) | Si no es empresa de menor tamaño y reincide en una infracción grave o gravísima, la multa puede llegar al 2 % o al 4 % de sus ingresos anuales del giro |
| Primer año (artículo sexto transitorio) | "Durante los primeros doce meses luego de la entrada en vigencia de esta ley", a las empresas de menor tamaño de la Ley 20.416 la Agencia "podrá aplicar como sanción una amonestación por escrito". El texto no dice si eso excluye la multa: es una pregunta para un abogado |
| Quiénes son de menor tamaño | Micro, pequeñas y medianas empresas según el artículo 2 de la Ley 20.416. La mediana llega a 100.000 UF de ventas al año (solo búsqueda: el texto en BCN no se pudo leer) |
| Ley 21.855 | No cambió eso. La Cámara rechazó extender la amonestación a todas las empresas, y quedó limitada a las pequeñas y medianas ([El Mostrador, 19-nov-2026](https://www.elmostrador.cl/noticias/pais/2026/11/19/camara-aprueba-postergar-ley-de-proteccion-de-datos-personales-hasta-octubre-de-2027/); [Garrigues](https://www.garrigues.com/es_ES/noticia/chile-aplaza-octubre-2027-entrada-vigencia-nueva-ley-proteccion-datos-personales-modifica)). La votación fue de 48 a favor, 60 en contra y 33 abstenciones (solo búsqueda: el sitio de la Cámara rechazó la lectura automática) |
| Delegado de protección de datos (art. 49) | Forma parte de un modelo de prevención de infracciones que los responsables "podrán voluntariamente adoptar" |

**Corrección a la revisión externa.** Gemini dijo que la Cámara rechazó extender la amonestación a "medianas y grandes". Las medianas ya están cubiertas por el artículo sexto, porque son empresas de menor tamaño. Lo rechazado fue extenderla a todas, es decir, a las grandes.

**Inferencia.** La mayoría de las clínicas con hospitalización superaría las 100.000 UF de ventas: enfrentarían multas desde el 15-oct-2027, sin el año de amonestación.

**Inferencia sobre la evaluación de impacto.** Un prestador que trata datos de salud sin pedir consentimiento, amparado en la letra e) del art. 16 bis, estaría en la letra d) del art. 15 ter. Uno grande estaría además en la letra b). Si es así, casi todo prestador de salud tendría que hacer una evaluación de impacto, y no hacerla sería una infracción gravísima. Hay tres dudas para un abogado:

- si un prestador que pide consentimiento expreso queda fuera de la letra d);
- cómo se aplica a los tratamientos que ya existen el 15-oct-2027, porque la ley pide la evaluación "previo al inicio de las operaciones del tratamiento";
- qué dirá la lista orientativa de la Agencia.

**Ley 21.855.** No encontré que haya cambiado estos deberes. Una carta en Diario Constitucional dice que "No modifica ninguna obligación de quienes tratan datos personales" ([25-nov-2026](https://www.diarioconstitucional.cl/cartas-al-director/ley-21855-cambio-la-fecha-no-las-obligaciones)), y otra nota del mismo medio dice que amplía de tres a cinco los integrantes del consejo directivo de la Agencia ([28-nov-2026](https://www.diarioconstitucional.cl/estudios-juridicos/se-publica-ley-que-posterga-la-entrada-en-vigencia-de-la-ley-de-proteccion-de-datos-personales-al-15)). Ambas son extractos y no leí el texto de la ley: el Diario Oficial rechazó la descarga (error 403) y la página de BCN no se puede leer.

## 5. Competencia y sustitutos

| Actor | Rol | Fuente |
| --- | --- | --- |
| Empresas de tecnología y seguridad | Ya explican y ofrecen el cumplimiento de la ley | [NetProvider](https://www.netprovider.com/post/ley-marco-de-ciberseguridad-en-chile) |
| Estudios de abogados | Parte legal: Carey y ECIJA publican alertas sobre las nóminas de OIV, y Cuatrecasas sobre la vigencia de la ley | [Carey](https://www.carey.cl/en/anci-publishes-final-list-of-operators-of-vital-importance-oiv), [ECIJA](https://www.ecija.com/actualidad-insights/anci-publica-nomina-final-de-operadores-de-importancia-vital-bajo-la-ley-de-ciberseguridad/), [Cuatrecasas](https://www.cuatrecasas.com/es/latam/tecnologia-medios-digitales/art/ley-marco-ciberseguridad-entrada-vigencia-articulos-diferidos) |
| Proveedores de ficha clínica | Incluyen seguridad en su producto: Rayen declara ISO 27001 | [TXS+](https://txsplus.com/2026/09/capacidades-tecnologicas-transacciones/) |
| Compras públicas de centros de operaciones de seguridad | Hay licitaciones públicas de SOC 24×7, aunque la encontrada no es de un hospital | [ChileCompra, agosto de 2025](https://www.chilecompra.cl/2025/08/participa-en-la-licitacion-para-la-contratacion-del-servicio-de-centro-de-operaciones-de-seguridad/) (solo búsqueda) |
| Certificadores autorizados por la ANCI | No encontré evidencia de que el registro del artículo 28 ya tenga entidades inscritas | — |

### Variante evaluada: cumplimiento de las leyes 21.663 y 21.719 para centros que no son OIV

Una revisión externa propuso reformular el proyecto así, con un delegado de protección de datos externo. No la recomiendo por ahora:

- el delegado es parte de un modelo de prevención voluntario (Ley 21.719, art. 49);
- el primer año, la Agencia puede sancionar con una amonestación escrita a las empresas de menor tamaño, aunque la ley no asegura que no haya multa; casi todos los centros médicos pequeños serían de menor tamaño (inferencia);
- ya hay estudios de abogados que publican guías para armar el modelo de prevención ([Cuatrecasas](https://www.cuatrecasas.com/es/latam/mercantil/art/modelos-prevencion-infracciones-datos-personales); solo búsqueda);
- no encontré evidencia de que esos centros paguen por cumplimiento.

El mejor argumento a favor es la evaluación de impacto: alcanzaría a casi todo prestador, y no hacerla es una infracción gravísima (arts. 15 ter, 16 bis y 34 quáter; inferencia, ver la sección 4). Una obligación no prueba que alguien pague por cumplirla, así que no cambia la recomendación.

Se reabre si las entrevistas del proyecto 1 muestran clínicas sin proveedor para la Ley 21.719 antes del 15-oct-2027, o si la lista orientativa de la Agencia confirma que casi todo prestador debe hacer la evaluación de impacto.

## 6. Precio y tamaño

- Supuesto del informe: si las 114 instituciones de salud OIV pagaran entre US$ 40 mil y 120 mil al año, el mercado sería de US$ 4,6 a 13,7 millones al año, sin contar a quienes no son OIV. Es el techo: con un 10 % de ellas serían US$ 0,46 a 1,37 millones. No está validado, y buena parte ya la atenderían proveedores establecidos [Inferencia].
- Prueba de pago en salud: ninguna. Busqué dos veces contratos o licitaciones de ciberseguridad de clínicas u hospitales chilenos y no aparecieron. Las fichas de Mercado Público no se dejan leer bien de forma automática: hay que buscarlas a mano.

## 7. Equipo mínimo

Esta sección es inferencia.

- Un socio con experiencia y credenciales en seguridad. El comprador difícilmente confía en un proveedor nuevo sin ellas.
- Capacidad de respuesta a toda hora para la alerta de 3 horas, propia o con un centro de operaciones asociado.
- Apoyo legal para la parte normativa y, desde 2027, para la ley de datos personales: notificación de vulneraciones y evaluación de impacto.

## 8. Preguntas abiertas y cómo cerrarlas

| Pregunta | Por qué importa | Cómo cerrarla |
| --- | --- | --- |
| ¿Cuántos prestadores de salud OIV hay exactamente? | La cifra de 114 viene de un estudio de abogados | Contarlos en la Resolución exenta 87 en [BCN](https://www.bcn.cl/leychile/navegar?idNorma=1219600) |
| ¿Cuántos ya tienen proveedor de seguridad y cuánto pagan? | Define si hay espacio para uno nuevo | Entrevistar a 5 prestadores OIV |
| ¿Cuándo habrá certificadores autorizados (art. 28)? | Los planes de continuidad de un OIV deben certificarse | Seguir las resoluciones de la ANCI |
| ¿Qué plazo tienen los OIV para cumplir el artículo 8 tras ser calificados? | Fija la urgencia de la compra | Leer los DS 285 y 295 y las instrucciones generales de la ANCI |
| ¿Cómo encaja salud en el resto del mercado de seguridad? | Los controles son casi iguales en todos los sectores | Comparar ofertas de 3 proveedores de seguridad |
| ¿Las clínicas grandes ya tienen proveedor para la Ley 21.719? | Ellas no tienen el año de amonestación | Preguntarlo en las entrevistas del proyecto 1 |
| ¿La evaluación de impacto del art. 15 ter alcanza a todo prestador de salud? | Si es así, casi todos la necesitan antes del 15-oct-2027, y omitirla es gravísima | Preguntarlo a un abogado y seguir la lista orientativa de la Agencia |
| ¿La amonestación del primer año excluye la multa? | La ley dice que la Agencia "podrá" amonestar a las empresas de menor tamaño. De eso depende cuánto arriesga un centro pequeño entre octubre de 2027 y octubre de 2028 | Preguntarlo a un abogado |

**La prueba.** Este proyecto no entra en la secuencia de seis semanas del informe. Solo se prueba si aparece un socio con credenciales en seguridad.

## 9. Fuentes

**Primarias**

- [Ley 21.663, Ley Marco de Ciberseguridad (Diario Oficial, 8-abr-2024)](https://www.diariooficial.interior.gob.cl/publicaciones/2024/04/08/43820/01/2475674.pdf)
- [ANCI, Resolución exenta 187: nómina de OIV, segunda etapa (Diario Oficial, 24-jul-2026)](https://www.diariooficial.interior.gob.cl/publicaciones/2026/07/24/44507/01/2842835.pdf)
- [BCN: Resolución exenta 87 de 2025, nómina de OIV, primera etapa](https://www.bcn.cl/leychile/navegar?idNorma=1219600)
- [Superintendencia de Salud: Boletín N°3-2026 de acreditación](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)
- [Ley 21.719, de protección de datos personales (Diario Oficial, 13-dic-2024)](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf)

**Secundarias**

- [El Mostrador, 19-nov-2026: la Cámara aprueba la postergación de la ley de datos](https://www.elmostrador.cl/noticias/pais/2026/11/19/camara-aprueba-postergar-ley-de-proteccion-de-datos-personales-hasta-octubre-de-2027/)
- [Garrigues: Ley 21.855](https://www.garrigues.com/es_ES/noticia/chile-aplaza-octubre-2027-entrada-vigencia-nueva-ley-proteccion-datos-personales-modifica)
- [Diario Constitucional: publicación de la Ley 21.855](https://www.diarioconstitucional.cl/legislativo/publican-ley-que-posterga-la-entrada-en-vigor-de-la-normativa-sobre-proteccion-de-datos-personales)
- [Diario Constitucional, 28-nov-2026: la Ley 21.855 amplía el consejo de la Agencia](https://www.diarioconstitucional.cl/estudios-juridicos/se-publica-ley-que-posterga-la-entrada-en-vigencia-de-la-ley-de-proteccion-de-datos-personales-al-15) (extracto)
- [Diario Constitucional, 25-nov-2026: carta "Ley 21.855: cambió la fecha, no las obligaciones"](https://www.diarioconstitucional.cl/cartas-al-director/ley-21855-cambio-la-fecha-no-las-obligaciones) (extracto)
- [Carey: entrada en vigencia de la ley](https://www.carey.cl/carey3/en/entry-into-force-of-the-cybersecurity-law)
- [Cuatrecasas: entrada en vigencia de los artículos diferidos](https://www.cuatrecasas.com/es/latam/tecnologia-medios-digitales/art/ley-marco-ciberseguridad-entrada-vigencia-articulos-diferidos)
- [ECIJA: nómina final de OIV](https://www.ecija.com/actualidad-insights/anci-publica-nomina-final-de-operadores-de-importancia-vital-bajo-la-ley-de-ciberseguridad/)
- [Carey: nómina final de OIV](https://www.carey.cl/en/anci-publishes-final-list-of-operators-of-vital-importance-oiv)
- [BioBio: 566 incidentes significativos en 2026](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/de-pasillo/2026/11/07/ciberataques-a-servicios-esenciales-organismos-han-reportado-566-incidentes-significativos-en-2026.shtml)
- [CNN Chile](https://www.cnnchile.com/pais/sernac-oficia-a-clinica-davila-y-a-servicios-medicos-por-filtracion-de-datos-sensibles-tras-hackeo_20251224/) y [Meganoticias](https://www.meganoticias.cl/nacional/510235-sernac-oficia-clinica-davila-filtracion-de-datos-hackeo-24-12-2025.html): filtración de Clínica Dávila
- [Digital Policy Alert: Ley 21.855](https://digitalpolicyalert.org/event/46538-law-no-21855-postponed-entry-into-force-of-law-no-21719-regulating-protection-and-processing-of-personal-data-to-15-october-2027)
- [NetProvider: guía de la Ley 21.663](https://www.netprovider.com/post/ley-marco-de-ciberseguridad-en-chile)
- [TXS+: capacidades tecnológicas de Rayen](https://txsplus.com/2026/09/capacidades-tecnologicas-transacciones/)

**Solo búsqueda**

- [BCN: Instrucción General N°1 de la ANCI](https://www.bcn.cl/leychile/navegar?i=1213936)
- [ChileCompra: licitación de SOC 24×7, agosto de 2025](https://www.chilecompra.cl/2025/08/participa-en-la-licitacion-para-la-contratacion-del-servicio-de-centro-de-operaciones-de-seguridad/)
- [SII: valores de la UTM 2026](https://www.sii.cl/valores_y_fechas/utm/utm2026.htm)
- [Cuatrecasas: modelos de prevención de infracciones de datos personales](https://www.cuatrecasas.com/es/latam/mercantil/art/modelos-prevencion-infracciones-datos-personales)
