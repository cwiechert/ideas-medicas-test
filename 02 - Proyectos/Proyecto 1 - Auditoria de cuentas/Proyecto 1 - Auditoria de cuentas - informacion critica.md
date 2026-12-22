# Proyecto 1: auditoría de cuentas hospitalarias antes del envío

Información crítica para desarrollarlo. Actualizado el 21 de diciembre de 2026, con las correcciones de la [revisión crítica](<../../03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>). Complementa el [informe](<../../01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>), donde este proyecto empata arriba con la alternativa 4, el control de licencias médicas. **Desde el 21-dic-2026 es el foco del trabajo:** el [veredicto](<../../05 - Veredicto.md>) dice por qué y qué hay que comprobar. Las cifras que se repiten en varios archivos están en la [hoja de datos](<../../00 - Hoja de datos.md>).

**Cómo leer este archivo.** Cada dato lleva su fuente. "Inferencia" marca una conclusión propia a partir de la evidencia. "Solo búsqueda" marca un dato visto en resultados de búsqueda sin abrir la página. Las copias de texto de las fuentes primarias están en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/README.md>).

## 1. En cinco líneas

- **Qué es.** Revisar cada cuenta antes de enviarla a Fonasa o a la isapre: que cada cargo tenga respaldo en la ficha, que el código no sea de mayor valor que lo realizado y que calce con el arancel o con el paquete. Promete menos objeciones, rebajas y sanciones, no cobrar antes: los días de cobro son el terreno de Finapsys (sección 5). Dos líneas por probar: la codificación GRD, donde ya hay especialistas, y las prestaciones hechas y no cobradas.
- **Por qué ahora.** Las isapres deben cubrir los paquetes PAD desde el 1-dic-2026 ([Circular IF 518](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)), y el presupuesto 2027 aumenta las compras públicas a privados ([LyD](https://lyd.org/wp-content/uploads/2026/10/Minuta-Presupuesto-Ministerio-de-Salud-2027.pdf)). La Norma 267 de Fonasa **no** es un detonante: reestructura una regla de 2011 que ya exigía lo mismo (sección 2).
- **Quién paga.** Clínicas privadas con hospitalización, medianas o regionales. Quedan 17 compradores posibles, con 29 clínicas, fuera de los seis grupos grandes ([conteo de clínicas](<../../03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)). En total, 71 estaban acreditadas para atención cerrada al 30-sep-2026 ([Boletín N°3-2026](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)).
- **Riesgo principal.** La ley restringe el acceso a la ficha clínica, incluso para el personal administrativo de la propia clínica ([Suseso, Ley 20.584 art. 13](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)). La base legal debe quedar resuelta antes del primer piloto. El segundo riesgo es comercial: por la revisión clínica previa no encontré ninguna venta probada.
- **Lo que falta saber.** Cuánto les objetan o rebajan a las clínicas por respaldo, códigos o codificación GRD, quién lo revisa hoy y cuánto pagarían por evitarlo. No hay cifras públicas en Chile (sección 8).

## 2. Reglas de cobro que hay que dominar

### Mapa de canales de pago

Una clínica privada cobra por al menos siete canales. La última columna es inferencia.

| Canal | Quién paga y cómo | Regla clave | Qué revisaría el servicio |
| --- | --- | --- | --- |
| Fonasa, Libre Elección (bonos y programas de atención) | Fonasa, por prestación | Respaldo obligatorio, revisión de oficio y programa de atención hasta 210 días después del egreso ([Norma 267](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/18/44627/01/2914300.pdf); detalle abajo) | Respaldo en la ficha, códigos y recargos |
| Ley de Urgencia (Ley 19.650) | Fonasa, por la atención de urgencia en un recinto privado | Permite "atender y estabilizar a los pacientes en recintos privados, sin importar si son beneficiarios de Fonasa" ([LyD, octubre de 2026](https://lyd.org/wp-content/uploads/2026/10/Minuta-Presupuesto-Ministerio-de-Salud-2027.pdf)). La cuenta se prefactura y Fonasa la valida antes de pagar ([La Tercera, 5-sep-2025](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/)) | Que la cuenta llegue completa a la prefactura |
| Rebases | Fonasa y Servicios de Salud | Atenciones posteriores a la estabilización (solo búsqueda, [Meganoticias](https://www.meganoticias.cl/nacional/424001-red-clinicas-davila-demanda-a-fonsa-servicios-de-salud-millonarios-deudas-30-08-2023.html)). La Dipres dijo que los presupuestos 2024 y 2025 pagaron $ 118 mil millones por rebases y que "no quedan pagos pendientes por este motivo" ([La Tercera, 8-sep-2025](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/)) | Igual que en la Ley de Urgencia |
| Compras de Fonasa pagadas por GRD | Fonasa, por grupo de diagnóstico | Convenios de la Res. Ex. 1G 8 (detalle abajo) | La codificación clínica |
| Sistema de Acceso Priorizado | Fonasa | Derivación a privados para endoprótesis de rodilla y de cadera, o atención por Libre Elección. Sube 11,4 % en el proyecto de presupuesto 2027 ([LyD](https://lyd.org/wp-content/uploads/2026/10/Minuta-Presupuesto-Ministerio-de-Salud-2027.pdf)) | Las reglas del canal por el que entre el paciente |
| Isapres: paquetes PAD y cuentas | Isapres. Es el canal más grande: bonificaron $ 2.106 mil millones en 2025, sin GES ([ICSA 2025](https://www.superdesalud.gob.cl/app/uploads/2026/03/1-resultados_icsa_2025.pdf)) | PAD con valor único desde el 1-dic-2026 ([Circular IF 518](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)). La isapre tiene 60 días corridos para dar la cobertura ([Circular IF 429](https://www.superdesalud.gob.cl/app/uploads/2023/05/articles-22820_recurso_2.pdf)) | Que la cuenta calce con el paquete y no vuelva por errores |
| Seguros complementarios por ventanilla única | Aseguradoras de vida, después de la isapre | La clínica envía la cuenta a la aseguradora cuando la isapre ya emitió los bonos. El trámite toma "entre 45 días a 6 meses aproximadamente" ([EuroAmerica](https://www.euroamerica.cl/PDF/ficha-ventanilla-unica-ea.pdf)) | Que la cuenta pase las dos revisiones |

- **MCC.** La Modalidad de Cobertura Complementaria de Fonasa no es un canal. Su licitación quedó desierta en junio de 2025, sin ofertas ([BioBio](https://www.biobiochile.cl/noticias/nacional/chile/2025/06/23/reves-para-fonasa-declaran-desierta-la-licitacion-para-crear-la-modalidad-de-cobertura-complementaria.shtml)). Volvió a quedar desierta en mayo de 2026: solo Zurich ofertó, por 1 de 7 tramos, y el Minsal ordenó una revisión integral ([Pauta](https://www.pauta.cl/actualidad/2026/05/12/fonasa-declara-desierta-segunda-licitacion-de-la-mcc-tras-falta-de-interes-de-las-aseguradoras.html)).
- **Tendencia.** El proyecto de presupuesto 2027 refuerza las compras a privados ([LyD](https://lyd.org/wp-content/uploads/2026/10/Minuta-Presupuesto-Ministerio-de-Salud-2027.pdf)):
  - la mayor alza regulariza los recursos de la Ley de Urgencia;
  - el Sistema de Acceso Priorizado sube 11,4 %;
  - la provisión de prestaciones médicas sube 40 %, lo que permite comprar por GRD la atención de pacientes críticos en privados;
  - el Bono AUGE mantiene sus recursos reales.
- **Red pública.** A julio de 2026, 80 hospitales funcionaban con GRD. El proyecto de presupuesto 2027 no suma hospitales nuevos; antes entraban unos cuatro por año (misma fuente). Revisar su codificación sería un mercado con comprador público (inferencia).
- **Más demanda por los canales de Fonasa:**
  - En 2026 el Sistema de Acceso Priorizado tiene $ 35 mil millones. En la Modalidad de Atención Institucional, "Fonasa contactará directamente" a los pacientes para derivarlos a prestadores privados en convenio ([CNN Chile, 23-ene-2026](https://www.cnnchile.com/pais/fonasa-activa-sap-2026-cirugias-priorizadas-35-mil-millones_20260123/)).
  - Entre enero de 2022 y junio de 2025, 892.414 personas pasaron de isapres a Fonasa ([La Tercera](https://www.latercera.com/pulso/noticia/fonasa-supera-por-primera-vez-los-17-millones-de-afiliados-tras-sumar-275-mil-personas-en-el-primer-semestre/)). Más pacientes de Fonasa en las clínicas significa más cuentas por sus canales (inferencia).
  - Al 30-sep-2026, la lista de espera quirúrgica no GES tenía 485.564 registros y una mediana de 301 días, 37 más que un año antes ([Minsal, Glosa 06](https://www.minsal.cl/wp-content/uploads/2026/12/Glosa-06-LE-III-trimestre-2026-oficio-e-informe.pdf)). Eso presiona para seguir comprando cirugías a privados (inferencia).

### Fonasa, Modalidad Libre Elección: Norma Técnica General N°267

Fuente de toda la tabla: [Diario Oficial, 18-dic-2026](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/18/44627/01/2914300.pdf). Copia local en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/Fonasa - Norma Tecnica General 267 MLE - DO 2026-12-18.txt>).

**No es una regla nueva.** El decreto dice que es "una reestructuración" de la Resolución 277 de 2011 (considerando 5). Comparada con el [texto de la 277 vigente en agosto de 2015](https://www.superdesalud.gob.cl/app/uploads/2011/06/articles-12715_recurso_1.pdf):

- **Ya estaba:** pagar solo "por prestaciones efectivamente realizadas" (6.2 j), los cinco días hábiles para enviar la ficha (4 e), los 210 días para el programa de atención (3.3 b) y las mismas infracciones, con las mismas letras (30.1).
- **Es nuevo:** los respaldos de exámenes y procedimientos se guardan 5 años y no 2; la ficha, 15 y no 5; y aparece definida la "Revisión de Cuentas del Fonasa", de oficio.
- **Qué significa** [Inferencia]: las clínicas conviven con esta regla desde hace años, así que ya tienen alguna forma de cumplirla. No leí los cambios a la 277 posteriores a 2015.

| Regla | Texto o dato |
| --- | --- |
| Vigencia | Decreto 75 exento de 24-nov-2026. Rige desde el primer día hábil posterior a su publicación (21-dic-2026) y deroga la Resolución exenta 277 de 2011 |
| Principio de cobro | "El cobro al Fondo por prestaciones de salud procede únicamente cuando exista respaldo de su realización." |
| Qué es el respaldo | "Registros de Respaldo. Se entenderán, como tal, los datos específicos que respaldan la ejecución y otorgamiento de una prestación de salud, los que serán extraídos desde la Ficha Clínica de cada beneficiario/a." |
| Revisión de cuentas | Fonasa revisa "el total o parte de la cuenta hospitalaria de una beneficiaria/o, a solicitud propia o de oficio", para "verificar la correcta entrega y cobro de prestaciones" (definición 34) |
| Plazo para el Programa de Atención de Salud (PAS) | Se puede presentar "hasta 210 días después de la fecha de término de un tratamiento o de la fecha de egreso del paciente hospitalizado". Fuera de plazo hay que fundamentar el retraso, y Fonasa puede pedir "en forma reservada" los antecedentes clínicos de respaldo |
| Bonos | Vigencia administrativa de 30 días desde su emisión |
| Conservación | Medios de respaldo: al menos 5 años desde la ejecución. Prescripciones: no menos de 5 años. Fichas clínicas: al menos 15 años |

### Infracciones que una revisión previa puede prevenir

El Título XXIV de la misma norma enumera, entre otras, estas infracciones ([Diario Oficial](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/18/44627/01/2914300.pdf)):

- Cobro indebido de bonos y programas por:
  - b.1: homologar códigos de prestaciones que no existen en el arancel.
  - b.2: homologar códigos de mayor valor que lo efectivamente realizado.
  - b.3: cobrar prestaciones no autorizadas al prestador.
  - b.4: cobrar prestaciones no realizadas.
  - b.5: cobrar prestaciones efectuadas por otro prestador.
  - b.8: cobrar honorarios adicionales sobre el valor del grupo.
  - b.9: recargos improcedentes, como el doble bono por una atención.
- f: no contar con fichas clínicas ni con informes de exámenes.
- g: "No contar con los registros de respaldo por las prestaciones realizadas".

**Inferencia.** Las infracciones b.1, b.2, b.4, b.8, b.9, f y g se pueden revisar contra la ficha antes del envío. Son el núcleo del producto.

### Isapres: Pago Asociado a un Diagnóstico (PAD)

- **El plazo de la isapre.** Tiene 60 días corridos, desde que recibe el programa médico, para dar la cobertura. El plazo se suspende mientras la clínica corrige errores o entrega antecedentes ([Circular IF 429](https://www.superdesalud.gob.cl/app/uploads/2023/05/articles-22820_recurso_2.pdf)). Una cuenta que no vuelve no detiene el reloj: es un argumento de venta que se puede medir [Inferencia].
- **Los PAD tienen dos caras.** Obligan a que la cuenta calce con el paquete, pero con precio único hay menos ítems que auditar [Inferencia].
- Las isapres deben cubrir los paquetes PAD a más tardar el 1-dic-2026, con un valor único que no admite cobro de diferencias ([Circular IF 518](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)).

### Fonasa: compras pagadas por GRD

La Resolución exenta 1G 8 de Fonasa lista los convenios de compra centralizada con "PAGO POR GRD" ([Diario Oficial, 11-feb-2026](https://www.diariooficial.interior.gob.cl/publicaciones/2026/02/11/44373/01/2766636.pdf)):

- Camas críticas, ID 591-26-LR25: alcance nacional, del 1-dic-2025 al 30-nov-2028. Cubre la resolución integral de patologías agudas de pacientes neonatos, pediátricos y adultos.
- Prestaciones quirúrgicas no GES, ID 591-3-LR24: por región, del 1-jul-2024 al 30-jun-2027.
- Cardiopatías congénitas operables en menores de 15 años (GES).
- Trasplante de progenitores hematopoyéticos.

**Inferencia.** En estas compras, el monto depende del grupo GRD asignado, así que la calidad de la codificación clínica cambia lo que se cobra. Es un mercado que ya existe y tiene especialistas (sección 5). Se entraría compitiendo.

## 3. Acceso a los datos: el riesgo legal principal

- **La ley.** El artículo 13 de la Ley 20.584 dice: "Los terceros que no estén directamente relacionados con la atención de salud de la persona no tendrán acceso a la información contenida en la respectiva ficha clínica. Ello incluye al personal de salud y administrativo del mismo prestador, no vinculado a la atención de la persona." ([Suseso](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)).
- **Quiénes pueden pedirla.** Las excepciones son, a solicitud expresa ([Suseso](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)):
  - el titular o sus herederos;
  - un tercero con poder simple ante notario;
  - los tribunales;
  - fiscales y abogados con autorización del juez;
  - el Instituto de Salud Pública.

  Ni las aseguradoras ni los auditores aparecen en esa lista. Esa es mi lectura de la lista, no una frase de la ley.
- **Obligación de quien accede.** Debe resguardar la identidad y los datos sensibles, y usar la información "exclusivamente para los fines para los cuales fue requerida" ([Suseso](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)).
- **El criterio de la Superintendencia.** Cada persona accede solo a la parte de la ficha que sus funciones requieren. Por ejemplo, el personal del SOME "podrá acceder solo al acápite de citación sin poder acceder a la atención clínica del paciente". La misma monografía reconoce que la ficha es "antecedente fundamental para los procesos de certificación, acreditación y auditorías" ([Monografía de ficha clínica, 2025](https://www.superdesalud.gob.cl/app/uploads/2025/12/monografia-ficha-clinica-2025-3.pdf)).
- **Tratamiento por encargo, hoy.** La Ley 19.628 (artículo 8) dice que, si el tratamiento de datos se hace por mandato, "El mandato deberá ser otorgado por escrito, dejando especial constancia de las condiciones de la utilización de los datos" ([copia en Dipres](https://www.dipres.gob.cl/598/articles-51683_Otrasleyes_ley19628.pdf); solo búsqueda).
- **Tratamiento por encargo, desde el 15-oct-2027.** La Ley 21.719 agrega a la Ley 19.628 el artículo 15 bis ([Diario Oficial, 13-dic-2024](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf); copia local en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/Ley 21719 Proteccion de Datos - DO 2024-12-13.txt>)):
  - el encargado trata los datos "conforme al encargo y a las instrucciones que le imparta el responsable", y no puede usarlos para otro objeto ni cederlos sin autorización expresa;
  - el contrato debe fijar "el objeto del encargo, la duración del mismo, la finalidad del tratamiento, el tipo de datos personales tratados, las categorías de titulares" y los derechos y obligaciones de las partes;
  - no puede subcontratar sin autorización escrita;
  - si usa los datos para otro fin, la ley lo trata como responsable y responde solidariamente por los daños.
- **Vigencia.** La Ley 21.855 movió la entrada en vigencia de la Ley 21.719 al 15-oct-2027 ([Garrigues](https://www.garrigues.com/es_ES/noticia/chile-aplaza-octubre-2027-entrada-vigencia-nueva-ley-proteccion-datos-personales-modifica)).
- **Evaluación de impacto, desde el 15-oct-2027.** El responsable debe hacerla antes de iniciar un tratamiento, y "siempre" si trata datos sensibles "en las hipótesis de excepción del consentimiento" o a gran escala (art. 15 ter). Una de esas excepciones permite tratar datos de salud para la "gestión de sistemas y servicios de asistencia sanitaria y social" (art. 16 bis, letra e). No hacerla es infracción gravísima (art. 34 quáter, letra k). Misma fuente y copia local que el punto anterior.

**Inferencia, a validar con un abogado.** Ninguna fuente revisada autoriza expresamente a un auditor externo de facturación a leer la ficha completa. El diseño más defendible tiene cinco partes:

- trabajar sobre los "registros de respaldo" que la norma de Fonasa ya define, no sobre la ficha entera;
- firmar con cada clínica un contrato de encargo con el contenido del artículo 15 bis, aunque rija recién en 2027;
- usar profesionales de salud obligados a reserva;
- dejar los datos dentro de los sistemas de la clínica;
- entregar a la clínica lo que necesita para su evaluación de impacto: qué datos se usan, para qué y con qué medidas de seguridad. Si revisar cuentas cabe en la letra e) del art. 16 bis, desde octubre de 2027 la clínica tendría que hacer esa evaluación antes de empezar, y eso alarga la venta.

**Otra salida, que venía en el documento original.** Que la ficha la consulte personal autorizado de la clínica y el proveedor reciba solo el resultado. Evitaría que un tercero abra la ficha, pero la clínica pone las horas. También tiene que confirmarlo un abogado [Inferencia].

Una revisión externa sugirió lo mismo: auditar bajo mandato o dentro de la clínica. Sigue sin resolver si el artículo 13 de la Ley 20.584 permite ese acceso a un tercero que no atiende al paciente.

## 4. Compradores

| Dato | Valor | Fuente |
| --- | --- | --- |
| Compradores posibles, fuera de los seis grupos grandes | 17 dueños, con 29 clínicas: 5 grupos medianos con 16 y 12 dueños sueltos con 13 | [conteo de clínicas](<../../03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>) |
| Clínicas privadas con hospitalización acreditadas | 71 al 30-sep-2026: 60 de alta, 7 de mediana y 4 de baja complejidad | [Boletín N°3-2026](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf) |
| Camas privadas | Cerca de 11.700. Banmédica 11,6 %, RedSalud 7,2 %, ACHS 5,8 %, Alemana 5,5 %, Indisa 5,2 %, Bupa 5 %. Esos seis grupos suman el 40,3 % (suma propia) | [La Tercera](https://www.latercera.com/pulso/noticia/empresas-banmedica-redsalud-y-la-achs-las-clinicas-que-lideran-en-participacion-de-mercado-a-nivel-nacional/) |
| Otros prestadores privados acreditados que cobran a Fonasa e isapres | 206 centros de diálisis, 178 de atención abierta, 58 laboratorios y 43 de imagenología al 30-sep-2026. Compradores posibles, sin validar; sus cuentas parecen más simples que una hospitalización (inferencia) | [Boletín N°3-2026](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf) |
| Gasto de las isapres en prestaciones | $ 2.106.072 millones en 2025, en pesos de diciembre de 2025. Solo prestaciones del plan con código del arancel de Fonasa, sin GES. Cerca de la mitad sería hospitalaria [Inferencia]. La Libre Elección de Fonasa son $ 934 mil millones en el proyecto de presupuesto 2027 | [ICSA 2025, tabla 1A](https://www.superdesalud.gob.cl/app/uploads/2026/03/1-resultados_icsa_2025.pdf); [Dipres](https://www.dipres.gob.cl/597/articles-431281_doc_pdf.pdf) |
| Deuda del Estado con las clínicas | $ 476 mil millones a enero de 2026, 27 % más que un año antes. De ella, $ 390 mil millones (82 %) era deuda exigible de Fonasa y de los Servicios de Salud | [Puranoticia](https://puranoticia.pnt.cl/nacional/deuda-del-estado-con-clinicas-privadas-llega-a-476-mil-millones-al-cierre) |
| Qué significa "exigible" | Deuda exigible: prestaciones ya prefacturadas a Fonasa. Una parte está en revisión, mientras Fonasa la valida, y otra ya está validada. No exigible: aún no prefacturada. Por eso "exigible" no significa revisada | [La Tercera, 5-sep-2025](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/) |
| Composición de la deuda | En julio de 2025, $ 236.728 millones de un total de $ 364.370 millones (65 %) eran cuentas de Ley de Urgencia y rebases. En mayo de 2025 el total era $ 288.634 millones. No encontré el desglose de enero de 2026 | Ídem |
| Respuesta del Estado | La Dipres dijo que hay recursos para la Ley de Urgencia y que los rebases ya se pagaron | [La Tercera, 8-sep-2025](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/) |
| Deuda de Fonasa con Red Dávila | $ 73 mil millones en noviembre de 2026 | [Nuevo Poder](https://www.nuevopoder.cl/fonasa-acumula-deuda-de-73-mil-mills-con-red-davila-advierten-impacto-en-sus-finanzas/) |
| Efecto en las clínicas | La demora de Fonasa en revisar cuentas les impide hacer factoring, según el gremio | [Hora12, 30-sep-2025](https://hora12.cl/2025/09/30/crisis-de-liquidez-clinicas-privadas-elevan-el-tono-por-deuda-estatal-record-de-424-mil-millones/) |

**Qué significa para el servicio (inferencia).** La mayor parte de la deuda está en canales donde el atraso es la revisión y el pago del Estado. Por eso el servicio no promete acortar el plazo de cobro, sino cuentas que no se objeten ni se rebajen. Los $ 476 mil millones no son el tamaño del mercado. Ofrecer factoring sobre cuentas auditadas es una hipótesis débil, porque lo que frena el factoring es la revisión de Fonasa; queda solo como pregunta de entrevista.

**Concentración (inferencia).** Seis grupos tienen el 40,3 % de las camas privadas, y los grandes tienden a construir la auditoría en casa, como RedSalud. El comprador realista es la clínica mediana o regional.

**Quién decide la compra.** Es una hipótesis a validar en entrevistas: la gerencia de finanzas, la jefatura de facturación o de cuentas médicas, y la contraloría médica. El cargo existe: un aviso de "auditor/a médico de autorizaciones" pide título de médico y posgrado en auditoría médica ([Medicus en Techstars Jobs](https://jobs.techstars.com/companies/medicus/jobs/68533120-auditor-a-medico-de-autorizaciones); solo búsqueda).

**Fonasa revisa con sus propios datos, y no le compró a un tercero.** En 2021 licitó un modelo de ciencia de datos "para detectar comportamientos atípicos en los prestadores en convenio" de Libre Elección y priorizar sus fiscalizaciones ([ChileCompra, 26-oct-2021](https://www.chilecompra.gob.cl/2021/10/fonasa-licita-desarrollo-tecnologico-para-sistema-de-prevencion-de-fraudes/)). La licitación quedó desierta; tenía $ 30 millones para 6 meses ([Mercado Público, 591-41-LE21](https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=591-41-LE21)). En septiembre de 2026, Fonasa se querelló contra cinco laboratorios por cerca de $ 8 mil millones en bonos. Lo detectó porque los exámenes crecían al doble de velocidad que las consultas ([T13, 9-sep-2026](https://www.t13.cl/noticia/nacional/un-examen-fertilidad-mujer-76-anos-forma-se-descubrio-fraude-fonasa-por-8-mil-m-9-9-2026)). Dos lecturas [Inferencia]: Fonasa no es un comprador para una empresa nueva, y vigila cada vez más los cobros de Libre Elección, lo que hace más valiosa la revisión previa de la clínica. Detalle en la [investigación de pagadores vecinos](<../../03 - Verificaciones e investigaciones/Investigacion - pagadores vecinos y licencias medicas - 2026-12-21.md>).

## 5. Competencia y sustitutos

| Actor | Qué hace | Fuente |
| --- | --- | --- |
| Finapsys | Gestión del ciclo de cobro con IA, para clínicas y aseguradoras. Su [sitio](https://www.finapsys.cl/) muestra como clientes a 7 de los 17 compradores posibles, con 15 de las 29 clínicas ([conteo de clínicas](<../../03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)). En mayo de 2026 trabajaba "con más de 40 instituciones del rubro, incluyendo a las clínicas más grandes de Chile, isapres y seguros complementarios", el doble que en noviembre de 2025. Triplicó sus ingresos recurrentes, procesa más de US$ 90 millones al mes y levantó US$ 1 millón para que las clínicas "gestionen sus cuentas médicas de punta a punta en un solo sistema" | [DF, 15-may-2026](https://www.df.cl/df-mas/coffee-break/olivo-capital-jaime-arrieta-buk-y-alfonso-eyzaguirre-jp-morgan-entran); [DF, 1-nov-2025](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas) |
| Finapsys, oferta | "La solución completa al ciclo de ingresos de cuentas hospitalarias", con suscripción mensual, piloto gratis y "No requiere integración". Un cliente reporta 75 % menos plazo para digitar coberturas y facturar a isapres. El sitio no menciona auditoría, ficha clínica, respaldo, codificación, GRD, objeciones, Libre Elección ni la Norma 267 (leído el 21-dic-2026) | [Finapsys](https://www.finapsys.cl/) |
| Equipos internos | RedSalud construyó una IA de contraloría médica dentro de TrakCare: pasó de 200 fichas en seis semanas a 750 en cinco días, y el cumplimiento de protocolos subió de 71,9 % a 86,9 % | [RedSalud](https://www.redsalud.cl/observatorio/noticias/redsalud-transforma-la-contraloria-medica-con-inteligencia-artificial) |
| Codificación GRD externalizada | El Hospital Clínico Mutual de Seguridad codifica desde 2015 "el 100% de los egresos hospitalarios a través de una empresa de codificación externalizada". La tesis que lo evalúa concluye que internalizar es "la alternativa más rentable". No sé qué empresa es | [Universidad de Chile, 2023](https://repositorio.uchile.cl/handle/2250/196054) |
| Especialistas en codificación GRD | Med-iQ GRD, Metamodelo y Sigesa se presentaron a la licitación de Carabineros para su hospital, adjudicada el 6-nov-2024: licencias y servicio de codificación. Los montos de la página no cuadran entre sí, así que no los uso. Metamodelo representa además el software español AshoIndex desde 2022 (solo búsqueda) | [Ficha 4642-52-LQ24](https://www.ganalicitaciones.cl/resultados/e79f343f-9397529); [Alimarket](https://www.alimarket.es/sanidad/noticia/353420/asho-se-expande-a-chile-gracias-a-un-acuerdo-con-la-compania-local-metamodelo) |
| Medilex | Ofrece "Revisión técnica y administrativa de cuentas médicas" y "Detección de inconsistencias, duplicidades o sobrevaloraciones". No nombra clientes ni dice si revisa antes o después del envío. Una versión anterior de este archivo decía que no había ninguna auditora externa | [Medilex](https://www.medilex.cl/) |
| Rivio y Revena, de Brasil | Hacen casi exactamente este proyecto. Rivio audita la ficha desde la internación y cerró R$ 180 millones en 2026; tenía a Colombia y Argentina como destinos prioritarios, pero decidió enfocarse primero en Brasil (solo búsqueda). Revena cobra solo cuando demuestra la pérdida evitada | [Startups](https://startups.com.br/negocios/rodada-de-investimento/rivio-fecha-serie-a-de-r-180m-e-passa-de-r-1-bi-em-valuation/); [Bloomberg Línea](https://www.bloomberglinea.com.br/startups/rivio-atrai-positive-ventures-para-melhorar-a-gestao-de-hospitais-com-uso-de-ia/); [Baguete](https://baguete.com.br/public/noticias/revena-capta-r-40-mi-com-canary) |
| Antecedente fuera de Chile | Waystar, software de pagos de salud con unos 30.000 clientes, compró Iodine Software, que se define como "AI-powered clinical intelligence": documentación clínica y revisión previa al cobro, en más de 1.000 hospitales. Valor empresa de US$ 1.250 millones; anunciada el 23-jul-2025 y cerrada el 1-oct-2025. Waystar dijo que la compra amplía su mercado en más de 15 % | [Anuncio](https://www.waystar.com/news/waystar-to-acquire-iodine-software-accelerating-the-ai-powered-transformation-of-healthcare-payments/) y [cierre](https://www.waystar.com/news/waystar-closes-acquisition-of-iodine-software-extending-ai-leadership-in-healthcare-software/) |

**Dónde no compite (inferencia).** Finapsys mueve la cuenta por los pagadores; este servicio revisaría lo que la cuenta contiene, contra la ficha. Copiar a Finapsys no es viable, así que el servicio se centra en la revisión clínica; el usuario aprobó el cambio el 21-dic-2026. Finapsys es un complemento: podría ser canal o socio más adelante, pero no conviene acercarse antes de validar el producto. También es la amenaza principal, porque podría sumar la revisión clínica: su ronda de mayo de 2026 es para cubrir las cuentas "de punta a punta". El detalle está en la [investigación sobre Finapsys](<../../03 - Verificaciones e investigaciones/Investigacion - competencia con Finapsys - 2026-12-21.md>), escrita antes de encontrar la nota de mayo.

**El incentivo puede ir al revés** [Inferencia]. En la auditoría GRD del Hospital El Carmen cambiaron 43 de 294 casos, y el 88,4 % de los cambios bajó el valor: el hospital había cobrado de más ([Metamodelo](https://www.metamodelo.cl/2026/10/26/resultados-de-auditoria-grd-hospital-el-carmen-2024/), que vende servicios GRD). Quien cobra de más no tiene apuro en pagar para descubrirlo. A quien paga la cuenta, la isapre, le interesa más. Por eso la prueba parte por las isapres.

## 6. Precio y tamaño

No hay precios públicos de servicios comparables. Finapsys no publica tarifas en su sitio ([Finapsys](https://www.finapsys.cl/)).

**Modelos de cobro a probar (hipótesis).**

| Modelo | Cómo cobra | A favor | En contra |
| --- | --- | --- | --- |
| Por cuenta revisada | Tarifa fija por cuenta | El ingreso no depende de cuándo paga Fonasa | La clínica paga aunque no haya hallazgos |
| Mensualidad por volumen | Cuota según las cuentas del mes | Ingreso predecible; base para un software más adelante | Exige un volumen estable |
| Por éxito | Parte de las objeciones y rebajas evitadas, nunca de lo que se factura de más: cobrar un código de mayor valor que lo realizado es infracción (Norma 267, b.2) | Fácil de vender: se paga si funciona | El ingreso llega cuando paga el pagador, con su atraso, y exige medir una línea base |
| Mixto | Base fija más una parte variable | Reparte el riesgo | Más difícil de negociar |

**Tamaño (supuesto).** Si las 29 clínicas que quedan fuera de los grupos grandes pagaran entre US$ 30 mil y 100 mil al año, serían US$ 0,9 a 2,9 millones. Es el techo: con un 10 %, unas tres clínicas, serían US$ 0,09 a 0,29 millones. La versión anterior calculaba US$ 2,1 a 7,1 millones porque incluía a los grandes grupos, que tienden a hacerlo en casa.

**La economía de cada cuenta.** No hay ninguna estimación de cuánto cuesta revisar una cuenta y cuánto se podría cobrar. Sin eso no se sabe si es negocio. El piloto tiene que medir cuatro datos: clínicas alcanzables, cuentas por mes, minutos de una auditora por cuenta y precio.

**Capital de trabajo (inferencia).** El mínimo es el costo mensual del equipo por los meses hasta el primer piloto pagado, más los meses de desfase del cobro. Con un cobro por éxito, el desfase hereda la demora de Fonasa; por eso conviene partir con tarifa por cuenta o con una base fija. No validé sueldos ni plazos de pago.

**Referencia de otro país.** En los hospitales de la asociación brasileña Anahp, la glosa inicial fue 15,93 % y la final 1,72 %, con 77 días para cobrar ([Anahp](https://www.anahp.com.br/wp-content/uploads/2026/04/Balanco-Observatorio-9.pdf)). El sistema es distinto: sirve de contexto, no de prueba del mercado chileno.

## 7. Equipo mínimo

Esta sección es inferencia.

- Una auditora o un auditor de cuentas médicas con experiencia en el arancel de Libre Elección, en paquetes PAD y en codificación GRD. El aviso de Medicus sugiere que el perfil senior es un médico con posgrado en auditoría médica.
- Una persona de datos que automatice las revisiones repetibles.
- Asesoría legal en datos de salud antes del primer piloto.

## 8. Preguntas abiertas y cómo cerrarlas

| Pregunta | Por qué importa | Cómo cerrarla |
| --- | --- | --- |
| ¿Cuánto les objetan o rebajan al mes, en pesos, por respaldo, códigos, recargos o codificación GRD? | Es lo que el servicio promete evitar: si es poco, no hay negocio. En la red pública, Fonasa encuentra una discrepancia promedio de 17,9 % en la codificación GRD ([Metamodelo](https://www.metamodelo.cl/2026/10/26/resultados-de-auditoria-grd-hospital-el-carmen-2024/)); de las clínicas privadas no hay cifra | Primero 4 o 5 isapres, que son quienes objetan; después 5 clínicas medianas |
| ¿Cuánto dejan de cobrar por prestaciones hechas y no cargadas? | Es plata que entra, más fácil de vender que una objeción evitada [Inferencia] | Entrevistas y diagnóstico pagado |
| ¿Cuánto cuesta revisar una cuenta? | Define si el servicio gana plata | Medir minutos por cuenta en el diagnóstico |
| ¿Quién revisa hoy el respaldo clínico antes de enviar la cuenta? | Si ya lo hace un equipo propio o un tercero, no hay espacio | Entrevistas |
| ¿Usan Finapsys u otro software de cobro, y qué no les resuelve? | Separa al complemento del sustituto | Entrevistas |
| ¿Puede un auditor externo revisar fichas o registros de respaldo? | Define cómo se diseña el servicio | Informe de un abogado de salud antes del piloto |
| ¿Cuánto pagarían y con qué modelo? | Todo el tamaño de mercado es un supuesto | Propuesta escrita con precio a las clínicas que mostraron una pérdida |
| ¿Quién codifica sus egresos GRD, y está conforme? | El mercado existe y tiene especialistas: falta saber si queda espacio | Preguntar a clínicas con convenios GRD de Fonasa |
| ¿Qué parte de lo que cobra cada clínica va por Libre Elección, Ley de Urgencia, GRD, isapres y seguros complementarios? | Define qué reglas revisar y cuánto depende del Estado. Con seguro complementario, la cuenta pasa por dos revisores | Entrevistas; pedir el desglose de cuentas por pagador en el diagnóstico pagado |
| ¿Cuál es el desglose de la deuda a enero de 2026? | El de julio de 2025 (65 % Ley de Urgencia y rebases) puede haber cambiado | Pedirlo a Clínicas de Chile A.G. |
| ¿Cuántas clínicas con hospitalización hay en total, acreditadas o no? | Las 71 acreditadas pueden subestimar el mercado | **Respondida a medias:** la base del Minsal suma cuatro clínicas con urgencia, sin acreditar y fuera de los grupos. Falta saber si siguen operando ([conteo de clínicas](<../../03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)) |
| ¿Cuántas de las 71 son independientes de los grandes grupos? | Son las compradoras realistas | **Respondida:** 29 clínicas de 17 dueños, y Finapsys ya muestra a 7 ([conteo de clínicas](<../../03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)) |
| ¿Hay un error propio medido? Un resultado de búsqueda dice que en 2020 cerca del 80 % de las cuentas de pacientes derivados tenía errores administrativos | Sería la única cifra sobre error propio, pero no se abrió la página y no se usa como evidencia | Solo búsqueda ([DF](https://www.df.cl/df-mas/coffee-break/fonasa-se-pone-al-dia-con-las-clinicas-les-pago-135-mil-millones)); confirmar con Fonasa o en entrevistas |
| ¿Factoring sobre cuentas auditadas? | Lo sugirió una revisión externa; el gremio dice que la revisión de Fonasa frena el factoring | Una pregunta en las entrevistas |
| ¿Cuántos socios y pacientes tiene Clínicas de Chile A.G.? | Da el tamaño del gremio | Pedirlo al gremio; la fuente encontrada rechazó el acceso automático |

**La prueba.** El orden, los umbrales y cuándo abandonar están en el [veredicto](<../../05 - Veredicto.md>). Las preguntas para isapres y clínicas están en el informe, en "Cómo probarlas en seis semanas". Parte por contar las clínicas independientes, sigue con las isapres y 5 clínicas medianas, y termina con una propuesta escrita con precio.

## 9. Fuentes

**Primarias**

- [Norma Técnica General N°267, decreto 75 exento (Diario Oficial, 18-dic-2026)](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/18/44627/01/2914300.pdf)
- [Resolución exenta 277 de 2011, Minsal: la norma que la 267 reemplazó (texto de agosto de 2015)](https://www.superdesalud.gob.cl/app/uploads/2011/06/articles-12715_recurso_1.pdf)
- [Superintendencia de Salud: Circular IF 429, tramitación y pago de cuentas médicas](https://www.superdesalud.gob.cl/app/uploads/2023/05/articles-22820_recurso_2.pdf)
- [Superintendencia de Salud: ICSA 2025, costos de las isapres](https://www.superdesalud.gob.cl/app/uploads/2026/03/1-resultados_icsa_2025.pdf)
- [Fonasa, Resolución exenta 1G 8: convenios con pago por GRD (Diario Oficial, 11-feb-2026)](https://www.diariooficial.interior.gob.cl/publicaciones/2026/02/11/44373/01/2766636.pdf)
- [Superintendencia de Salud: Circular IF 518, texto refundido](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)
- [Suseso: Ley 20.584, artículo 13](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)
- [Superintendencia de Salud: Monografía de ficha clínica, 2025](https://www.superdesalud.gob.cl/app/uploads/2025/12/monografia-ficha-clinica-2025-3.pdf)
- [Superintendencia de Salud: Boletín N°3-2026 de acreditación](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)
- [Ley 21.719, de protección de datos personales (Diario Oficial, 13-dic-2024)](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf)

**Secundarias**

- [LyD: minuta del presupuesto de salud 2027](https://lyd.org/wp-content/uploads/2026/10/Minuta-Presupuesto-Ministerio-de-Salud-2027.pdf)
- [La Tercera, 5-sep-2025: composición de la deuda con las clínicas](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/)
- [La Tercera, 8-sep-2025: respuesta de la Dipres](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/)
- [BioBio: primera licitación de la MCC desierta](https://www.biobiochile.cl/noticias/nacional/chile/2025/06/23/reves-para-fonasa-declaran-desierta-la-licitacion-para-crear-la-modalidad-de-cobertura-complementaria.shtml)
- [Pauta: segunda licitación de la MCC desierta](https://www.pauta.cl/actualidad/2026/05/12/fonasa-declara-desierta-segunda-licitacion-de-la-mcc-tras-falta-de-interes-de-las-aseguradoras.html)
- [Garrigues: Ley 21.855](https://www.garrigues.com/es_ES/noticia/chile-aplaza-octubre-2027-entrada-vigencia-nueva-ley-proteccion-datos-personales-modifica)
- [ConsultorSalud: nuevas reglas de Fonasa](https://consultorsalud.com/nuevas-reglas-fonasa-chile/)
- [Digital Policy Alert: Ley 21.855](https://digitalpolicyalert.org/event/46538-law-no-21855-postponed-entry-into-force-of-law-no-21719-regulating-protection-and-processing-of-personal-data-to-15-october-2027)
- [La Tercera: participación de mercado de clínicas](https://www.latercera.com/pulso/noticia/empresas-banmedica-redsalud-y-la-achs-las-clinicas-que-lideran-en-participacion-de-mercado-a-nivel-nacional/)
- [Puranoticia: deuda del Estado con clínicas](https://puranoticia.pnt.cl/nacional/deuda-del-estado-con-clinicas-privadas-llega-a-476-mil-millones-al-cierre)
- [Nuevo Poder: deuda de Fonasa con Red Dávila](https://www.nuevopoder.cl/fonasa-acumula-deuda-de-73-mil-mills-con-red-davila-advierten-impacto-en-sus-finanzas/)
- [Hora12: clínicas y factoring](https://hora12.cl/2025/09/30/crisis-de-liquidez-clinicas-privadas-elevan-el-tono-por-deuda-estatal-record-de-424-mil-millones/)
- [DF, 1-nov-2025: Finapsys](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas) y [sitio de Finapsys](https://www.finapsys.cl/)
- [DF, 15-may-2026: ronda de Finapsys](https://www.df.cl/df-mas/coffee-break/olivo-capital-jaime-arrieta-buk-y-alfonso-eyzaguirre-jp-morgan-entran)
- [Licitación 4642-52-LQ24 de Carabineros, codificación GRD](https://www.ganalicitaciones.cl/resultados/e79f343f-9397529), [Metamodelo: auditoría del Hospital El Carmen](https://www.metamodelo.cl/2026/10/26/resultados-de-auditoria-grd-hospital-el-carmen-2024/) y [Medilex](https://www.medilex.cl/)
- Rivio: [Startups](https://startups.com.br/negocios/rodada-de-investimento/rivio-fecha-serie-a-de-r-180m-e-passa-de-r-1-bi-em-valuation/) y [Bloomberg Línea](https://www.bloomberglinea.com.br/startups/rivio-atrai-positive-ventures-para-melhorar-a-gestao-de-hospitais-com-uso-de-ia/) (solo búsqueda). Revena: [Baguete](https://baguete.com.br/public/noticias/revena-capta-r-40-mi-com-canary)
- [Waystar, 23-jul-2025: anuncio de la compra de Iodine Software](https://www.waystar.com/news/waystar-to-acquire-iodine-software-accelerating-the-ai-powered-transformation-of-healthcare-payments/) y [cierre, 1-oct-2025](https://www.waystar.com/news/waystar-closes-acquisition-of-iodine-software-extending-ai-leadership-in-healthcare-software/)
- [Alimarket: acuerdo de Asho con MetaModelo](https://www.alimarket.es/sanidad/noticia/353420/asho-se-expande-a-chile-gracias-a-un-acuerdo-con-la-compania-local-metamodelo) (solo búsqueda)
- [RedSalud: contraloría médica con IA](https://www.redsalud.cl/observatorio/noticias/redsalud-transforma-la-contraloria-medica-con-inteligencia-artificial)
- [Anahp: observatorio de hospitales en Brasil](https://www.anahp.com.br/wp-content/uploads/2026/04/Balanco-Observatorio-9.pdf)
- [Universidad de Chile, 2023: tesis sobre la codificación GRD de la Mutual de Seguridad](https://repositorio.uchile.cl/handle/2250/196054)
- [ChileCompra, 26-oct-2021: Fonasa licita un sistema de prevención de fraudes](https://www.chilecompra.gob.cl/2021/10/fonasa-licita-desarrollo-tecnologico-para-sistema-de-prevencion-de-fraudes/) y [Mercado Público: la licitación 591-41-LE21 quedó desierta](https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=591-41-LE21)
- [T13, 9-sep-2026: fraude a Fonasa por $ 8 mil millones](https://www.t13.cl/noticia/nacional/un-examen-fertilidad-mujer-76-anos-forma-se-descubrio-fraude-fonasa-por-8-mil-m-9-9-2026)
- [EuroAmerica: ventanilla única de reembolso hospitalario](https://www.euroamerica.cl/PDF/ficha-ventanilla-unica-ea.pdf)

**Solo búsqueda**

- [Dipres: copia de la Ley 19.628](https://www.dipres.gob.cl/598/articles-51683_Otrasleyes_ley19628.pdf)
- [Medicus: aviso de auditor/a médico](https://jobs.techstars.com/companies/medicus/jobs/68533120-auditor-a-medico-de-autorizaciones)
- [DF: errores en cuentas de pacientes derivados, 2020](https://www.df.cl/df-mas/coffee-break/fonasa-se-pone-al-dia-con-las-clinicas-les-pago-135-mil-millones)
- [Meganoticias: demanda de Red Dávila contra Fonasa, con cuentas de Ley de Urgencia y de rebase](https://www.meganoticias.cl/nacional/424001-red-clinicas-davila-demanda-a-fonsa-servicios-de-salud-millonarios-deudas-30-08-2023.html)
