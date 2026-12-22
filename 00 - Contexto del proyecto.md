# Contexto del proyecto: emprender en salud en Chile

Índice para retomar el trabajo en sesiones futuras. Actualizado el 21 de diciembre de 2026. Empieza por aquí y abre los demás archivos solo cuando los necesites.

## 1. Estado

- **Objetivo desde el 21-dic-2026, en palabras del usuario:** "verificar si la alternativa 1 es realmente viable como para comenzar un nuevo producto". La alternativa 1 es la auditoría de cuentas hospitalarias antes del envío.
- El [veredicto](<05 - Veredicto.md>) explica por qué se eligió, qué hay que comprobar y cuándo abandonarla. **Hoy no hay un producto que valga la pena construir, y nada está validado con compradores.**
- Se evaluaron cinco alternativas. Por evidencia, la auditoría de cuentas (1) y el control de licencias médicas (4) empatan arriba; el foco en la 1 es una apuesta, no un dato nuevo. Siguen la recuperación de subsidios para empleadores públicos (5), la acreditación (2) y la ciberseguridad (3). Los números son nombres, no puestos.
- El orden cambió el 21-dic-2026 con la [revisión crítica](<03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>), que encontró errores en los apoyos del orden anterior. El usuario aprobó sus correcciones y están aplicadas en el informe, los archivos de proyecto, las presentaciones, las figuras y este índice.
- Las alternativas 1 a 4 tienen carpeta propia, con archivo de información crítica y presentación en HTML y PDF. La 5 solo tiene su investigación, en la carpeta 03 (ítem 17).
- **La alternativa 5 entró el 21-dic-2026 y sigue tercera después de revisar las [auditorías municipales](<03 - Verificaciones e investigaciones/Investigacion - auditorias municipales de licencias medicas - 2026-12-21.md>).** Tiene la mejor prueba de pago y la deuda es real, pero compite por precio y buena parte está trabada en la Compin. El veredicto la descarta, y el pedido de transparencia que faltaba ya no se hace.
- **Primera pregunta respondida:** quedan 17 compradores posibles, con 29 clínicas, y Finapsys ya muestra como clientes a 7 ([conteo de clínicas](<03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)). Pasa el umbral, pero la alternativa 1 queda más débil: el empate con la 4 se apoyaba en tener muchos más clientes.
- **Lo que decide está afuera:** conversar con isapres y clínicas, tarea del usuario. Desde el escritorio queda preparar esas entrevistas (sección 7).
- La historia de los cambios está al final del informe, en "Cambios".

## 2. Cómo trabajar en este proyecto

Pedidos del usuario, textuales:

- "no des nada por sentado, ve a buscar y comprobar todo"
- "prefiero que rechaces mis ideas antes de decirme que si a cualquier cosa"
- "más que basarte en mi experiencia, prefiero basarme en la mas viable"
- "TODO debe tener un estudio previo y ser respaldado con fuentes"
- "recuerda que nunca debes dar nada por sentado e investigar todo"
- "Trabajemos SOLO en local, deja de hacer artifacts"
- "Recueda investigar de todo y trabajar en local"

Perfil: 5 años en datos, como ingeniero, analista y algo de ciencia de datos. No mencionó experiencia en salud, finanzas ni seguridad.

El usuario contrasta el trabajo con otras IA, como Gemini. Sus afirmaciones se verifican una por una antes de usarlas. En la revisión del 21-dic-2026 hubo dos errores:

- una cifra sin fuente: los egresos de Fonasa en clínicas privadas;
- una mala lectura de la Ley 21.719 sobre las medianas empresas.

El segundo documento externo, del mismo día, tenía cuatro errores:

- una cifra de la UNAB (40 %) que no aparece en ninguna fuente;
- un gasto en medicamentos atribuido al Servicio Metropolitano Oriente, cuando es de Magallanes;
- 31.000 cirugías suspendidas en 2024, sin fuente;
- una "guía NID" que no aparece.

Además traía datos desactualizados y exageraba la Ley 21.719. El detalle está en su verificación.

Reglas que se siguieron en todos los archivos:

- Cada dato lleva su fuente.
- [Inferencia] marca una conclusión propia.
- [Supuesto] marca un número propio sin validar.
- [Solo búsqueda] marca un dato visto en resultados de búsqueda sin abrir la página.
- Una cifra que se repite en varios archivos se cambia primero en la [hoja de datos](<00 - Hoja de datos.md>) y después en los archivos que ahí se indican.

Reglas que dejó la revisión crítica:

- "No lo encontré" no es un dato. Antes de ordenar por una ausencia, buscarla de varias formas. De seis que se volvieron a buscar, tres eran falsas.
- Una regla "nueva" se compara con la que reemplaza.
- Las alternativas se miden todas con las mismas preguntas.
- Si una alternativa pierde un apoyo, se vuelve a puntuar. No basta con cambiar la justificación.

Sitios que bloquearon la lectura automática (403):

- noticias de minsal.cl;
- colegiomedico.cl y vidatres.cl;
- camara.cl y theclinic.cl;
- la base LEAP de la ONU;
- oecd.org, incluida la nota de Chile de Panorama de la Salud 2025;
- senado.cl;
- el PDF de la Ley 21.855 en el Diario Oficial, aunque otros PDF de ese sitio sí se descargaron;
- minsegpres.gob.cl, con una presentación de la Asociación de Aseguradores;
- la descarga directa de fichas de Mercado Público, aunque la herramienta de lectura web sí las lee, con la dirección `DetailsAcquisition.aspx?idlicitacion=<ID>`;
- api-ux.com, con un caso de IA para licencias en una isapre;
- transparencia.melipilla.cl y el repositorio de la Universidad de Valparaíso.

Además, la lectura automática no acepta PDF de más de 10 MB, como el estudio de gasto en medicamentos de la CIF.

Los textos legales de BCN (leychile) cargan con JavaScript y no se pueden leer así. Hay que buscar esos datos en otras fuentes. Lo mismo pasa con la Revista Chilena de Salud Pública, de la Universidad de Chile, que muestra una verificación antirrobots.

## 3. Ranking por viabilidad

Orden por evidencia. El trabajo actual es solo la alternativa 1 (sección 1).

| Lugar | Alternativa | Prueba de que alguien paga | A favor | En contra |
| --- | --- | --- | --- | --- |
| 1, empate | 1. Auditoría de cuentas hospitalarias antes del envío | Codificación GRD: fuerte (licitación de Carabineros de 2024, Mutual). Revisión clínica previa: débil | Paquetes PAD desde el 1-dic-2026 y más compras públicas a privados en 2027 | Acceso a la ficha (art. 13 de la Ley 20.584). Quedan 17 compradores, con 29 clínicas, fuera de los grupos grandes. Finapsys, con más de 40 instituciones, ya muestra a 7 de ellos y podría sumar la revisión clínica. No se sabe cuánto les objetan a las clínicas privadas |
| 1, empate | 4. Control de licencias médicas para isapres | Fuerte para peritajes: siete isapres usan o usaron proveedores externos, y la Compin del Biobío pagó $ 74.000 por peritaje. De software, una sola mención | $ 712.135 millones de gasto en 2025. La Circular 3895 exige análisis de datos y controles al 31-dic-2026 | Diez compradores, cuatro con el 78,2 %. Ya hay proveedores y el Estado tiene su propia IA (VigIA). El gasto cayó 16,2 % en 2025 y 22 % en el primer semestre de 2026 |
| 3 | 5. Recuperación de subsidios de licencias para empleadores públicos | Fuerte: Vallenar pagó 15 % y Castro 15 % a 18 %. Seis compradores más licitaron entre 2024 y 2026 | 398 municipios y corporaciones. Contraloría aceptó la externalización y audita el tema desde septiembre de 2025 | Gana la comisión más baja. Lo antiguo casi no se recupera. Las reglas van hacia el pago automático. Parte de la deuda está trabada en la Compin, que no paga a tiempo |
| 4 | 2. Preparación para la acreditación obligatoria de 2028 | Débil: tres consultoras dicen venderla | Fecha firme: 1-jul-2028 (DS 29 de 2025, art. 15). Casi nadie acreditado en los segmentos nuevos | Montos chicos y apoyo gratis del Estado. Entre los privados, 2028 solo suma odontología y anatomía patológica |
| 5, condicional | 3. Ciberseguridad y cumplimiento para prestadores de salud | Ninguna en salud | La obligación más dura: alerta en 3 horas y multas de hasta 40.000 UTM para un OIV (Ley 21.663) | El terreno tiene dueños. Solo es viable con un socio con credenciales de seguridad y operación las 24 horas |

La Norma 267 de Fonasa ya no cuenta como detonante de la 1: reestructura una regla de 2011 que exigía lo mismo.

**Descartadas antes.** Las razones están en el informe y en los archivos de verificación:

- las tres apuestas originales, tal como estaban planteadas: software de cobranza, seguridad de la ficha para acreditación y conciliación de bonos;
- un SaaS de ficha y agenda para consultas;
- un escriba con IA;
- fichas para hospitales o atención primaria;
- listas de espera, como producto para el Estado;
- un producto para la ley de datos personales. Ya no se descarta por la postergación, sino porque el delegado es voluntario, el primer año la Agencia puede sancionar con amonestación a las empresas de menor tamaño y ya hay oferta. A favor de reabrirlo: la evaluación de impacto alcanzaría a casi todo prestador, y omitirla es gravísima [Inferencia];
- interoperabilidad de fichas;
- competir con I-MED;
- detección de cobros atípicos para Fonasa: su licitación de 2021 quedó desierta;
- revisión de cuentas para aseguradoras complementarias, por ahora;
- ayudar a trabajadores a reclamar licencias rechazadas, porque el reclamo es gratuito, y tramitar reembolsos de seguros complementarios, que ya tiene dueños.

**Primera pasada, sin ganadora.** Áreas operativas: pabellones, inasistencias, hospitalización domiciliaria y listas de espera. Son problemas medidos, pero de comprador público o de negocio clínico.

**Cinco espacios de un documento externo, sin ganador:**

- un intermediario de cumplimiento e interoperabilidad;
- coordinar la capacidad: inasistencias, sobrecupos y pabellones;
- documentación clínica con IA;
- hospitalización domiciliaria y monitoreo remoto;
- más resolución en la atención primaria.

Cada uno falla por al menos una de estas razones: nadie paga todavía, ya hay competidores con capital, lo compra el Estado o es un negocio clínico.

**Fuera del ranking.** Un software para un nicho que se pueda exportar, como hizo HealthAtom, que opera en 25 países. No encontré el nicho, y nunca se buscó fuera de salud.

**Si ninguna alternativa pasa sus umbrales.** Conviene trabajar un tiempo dentro del rubro y buscar el problema desde adentro.

## 4. Hallazgos del 21-dic-2026

Están en el informe y en los archivos de cada proyecto. Los ítems 1 a 14 se escribieron antes de la revisión crítica: donde dicen que el orden no cambió, describen lo que se creía entonces. **El ítem 15 los corrige.**

1. **DS 29, corrección propia.** La atención abierta privada que da GES, de cualquier complejidad, ya debe estar acreditada (art. 15, inciso 2). El 1-jul-2028 se suman los prestadores de odontología y los laboratorios de anatomía patológica, sin tope, y el 80 % de la atención primaria pública. Al 30-sep-2026 había 1 prestador odontológico y 2 laboratorios de anatomía patológica acreditados. Falta saber cuántos dan GES.
2. **Deuda con las clínicas.** Llegó a $ 476 mil millones en enero de 2026. En julio de 2025, el 65 % era Ley de Urgencia y rebases. "Exigible" incluye cuentas que Fonasa aún revisa (La Tercera, 5-sep-2025). La Dipres dice que los rebases ya se pagaron.
3. **Canales de pago.**
   - La MCC de Fonasa quedó desierta dos veces, en junio de 2025 y en mayo de 2026.
   - El proyecto de presupuesto 2027 sube el Sistema de Acceso Priorizado 11,4 % y la provisión de prestaciones 40 %, con compras por GRD a privados.
   - 80 hospitales públicos funcionaban con GRD a julio de 2026, y el proyecto de presupuesto 2027 no suma hospitales nuevos (LyD).
4. **Acceso a datos.** El art. 13 de la Ley 20.584 cierra la ficha a terceros no vinculados a la atención. El diseño propuesto es trabajar como encargado del tratamiento. El contrato que exige el art. 15 bis de la Ley 21.719 rige desde el 15-oct-2027. Hay que validarlo con un abogado.
5. **Per cápita 2027.** El proyecto de presupuesto lo sube 4,99 %, de $ 12.610 a $ 13.240. El alza incorpora cuatro programas que ya existían (Dipres). Falta confirmar la ley aprobada.
6. **Ley 21.719.** Multas de hasta 20.000 UTM. Si una empresa que no es de menor tamaño reincide en una falta grave o gravísima, la multa puede llegar al 2 % o al 4 % de sus ingresos anuales del giro. El primer año, la Agencia "podrá" sancionar con amonestación escrita a las empresas de menor tamaño (micro, pequeñas y medianas); la ley no dice si eso excluye la multa. La Ley 21.855 mantuvo ese trato solo para ellas.
7. **OIV.** Los deberes de los OIV, el reporte de incidentes y las sanciones rigen desde el 1-mar-2025. La segunda nómina (Res. Ex. 187, Diario Oficial del 24-jul-2026) sumó 8 instituciones de salud privadas y sociedades concesionarias de hospitales.
8. **Segundo documento externo.** Lo nuevo que dejó su verificación:
   - Al 30-sep-2026, la mediana de espera quirúrgica subió a 301 días (37 más que un año antes) y la lista llegó a 485.564 registros (Minsal, Glosa 06).
   - Hasta esa fecha se suspendió el 6,40 % de las cirugías programadas. Las causas principales fueron el equipo quirúrgico, el paciente y las administrativas.
   - En el Sistema de Acceso Priorizado, Fonasa contacta a los pacientes y los deriva a privados en convenio.
   - En inasistencias ya hay competidores con clientes: Cero y EMILIA, de Rayen.
   - La Norma Técnica 231 v4.0 (Diario Oficial del 9-dic-2026) usa HL7 FHIR, pero no es el reglamento de la Ley 21.668.
   - Fonasa tiene más pacientes: 892.414 personas pasaron desde isapres entre 2022 y 2025.
9. **Evaluación de impacto de la Ley 21.719.**
   - El art. 15 ter la exige "siempre" a quien trata datos sensibles "en las hipótesis de excepción del consentimiento" o a gran escala.
   - El art. 16 bis, letra e), permite tratar datos de salud sin consentimiento para el diagnóstico y la atención. Por eso la evaluación alcanzaría a casi todo prestador [Inferencia].
   - No hacerla es infracción gravísima (art. 34 quáter, letra k). No encontré publicada la lista orientativa de la Agencia, que dirá qué tratamientos la requieren (búsqueda del 21-dic-2026).
   - En la alternativa 1, desde el 15-oct-2027 la clínica tendría que hacerla antes de contratar la auditoría, y eso alarga la venta [Inferencia].
   - Según la prensa, la Ley 21.855 no cambió estos deberes. Su texto no se pudo leer.
10. **Quién paga por cada problema del segundo documento** ([verificación, sección 5](<03 - Verificaciones e investigaciones/Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md>)).
   - El Estado paga atención: compra cirugías a privados y resuelve en su red. Hospital Digital tendrá $ 10.910 millones en 2027. La tecnología la financia como programa propio o se la compra a grandes proveedores de ficha: la receta electrónica es gratis para las farmacias y la interoperabilidad tiene $ 4.889 millones en 2027.
   - Pagos a terceros con evidencia: clínicas, por cobros e inasistencias; hospitales, por codificación GRD (la Mutual de Seguridad la externaliza desde 2015); personas y empleadores, por seguros complementarios (MMUS$ 643 en el primer semestre de 2025); prestadores, por reemplazos de personal.
   - Fonasa licitó en 2021 un modelo de ciencia de datos para detectar cobros atípicos en Libre Elección. Después se verificó que quedó desierta (ítem 11).
   - Conclusión: refuerza la alternativa 1, que suma un comprador vecino posible y más débil: la codificación GRD. No aparece un lugar mejor.
11. **Pagadores vecinos y oportunidades nuevas** ([investigación](<03 - Verificaciones e investigaciones/Investigacion - pagadores vecinos y licencias medicas - 2026-12-21.md>)).
   - La licitación 591-41-LE21 de Fonasa quedó desierta. Tenía $ 30 millones para 6 meses (Mercado Público). En 2026, Fonasa detectó con sus propios datos un fraude de cerca de $ 8 mil millones en bonos de laboratorios (T13). Fonasa no es comprador.
   - Con seguro complementario, la clínica envía la cuenta a la aseguradora después de la isapre, y el trámite toma entre 45 días y 6 meses (EuroAmerica). No encontré aseguradoras que paguen a terceros por revisarla.
   - Pista nueva: la Circular 3895 de la Suseso obliga a isapres y Compin a gestionar el riesgo de licencias improcedentes, y pide considerar "software especializado, basado en ciencia de datos". Los controles deben funcionar al 31-dic-2026, y hay un informe anual cada 31 de marzo.
   - Las isapres pagaron $ 915.044 millones en subsidios de su cargo en 2024. El 51,8 % fue por licencias reclamadas y falladas a favor del afiliado (Superintendencia de Salud).
   - Son diez isapres, y cuatro tienen el 78,2 % de los beneficiarios. Empresas Banmédica estima pérdidas de más de $ 52 mil millones entre 2021 y marzo de 2025, y tiene su propio plan desde 2020.
   - Conclusión de entonces: pista abierta, fuera del ranking. La corrige el ítem 15.
12. **Competencia con Finapsys** ([investigación](<03 - Verificaciones e investigaciones/Investigacion - competencia con Finapsys - 2026-12-21.md>)).
   - Finapsys vende el ciclo de cobro: en noviembre de 2025 tenía más de 20 clientes, y en mayo de 2026, más de 40 instituciones (ítem 15). Su sitio no menciona revisión clínica, codificación, GRD ni la Norma 267.
   - No hay datos para decir que concentra gran parte del mercado, ni para descartarlo.
   - Copiar a Finapsys no es viable. La alternativa 1 solo tiene espacio como revisión clínica: respaldo y codificación contra la ficha, antes del envío [Inferencia].
   - Antecedente fuera de Chile: Waystar, software de pagos de salud, compró en 2025 a Iodine, que hace revisión clínica previa al cobro, por un valor empresa de US$ 1.250 millones. Dijo que la compra amplía su mercado en más de 15 %.
   - Corrige el "comprador ya paga" del informe. El orden no cambió, pero con menos margen.
   - Aprobado por el usuario y aplicado el 21-dic-2026: la promesa del servicio pasa a ser menos objeciones, rebajas y sanciones, con respaldo completo y códigos correctos, en vez de menos días de cobro. La prueba que se aprobó entonces ya fue reemplazada (sección 7). El cobro por éxito se limita a objeciones evitadas, porque cobrar un código de mayor valor que lo realizado es infracción (Norma 267, b.2).
13. **Recorridos** (lámina "flujo" de las cuatro presentaciones y dos figuras del informe, a pedido del usuario).
   - Ocho pasos: admisión, atención y ficha, cargos a la cuenta, alta y codificación, cierre y prefactura, revisión del pagador, pago y copago, y archivo y fiscalización. Salen de la Norma 267 de Fonasa y de la ventanilla única de EuroAmerica, que describe el recorrido de una cuenta con isapre y seguro complementario.
   - Dónde entra cada alternativa [Inferencia]: la auditoría en los pasos 3 a 5, antes del envío; la acreditación en la admisión y la atención, como condición para dar GES; la ciberseguridad en todos los pasos, con la alerta de 3 horas que la Ley 21.663 (art. 9) exige a todo prestador institucional, no solo a los OIV. En la presentación 1, Finapsys va de la prefactura al pago.
   - Las alternativas 4 y 5 salen de ese recorrido en el paso 2, porque trabajan con la licencia médica y no con la cuenta. Tienen el suyo, también de ocho pasos: emisión, empleador, revisión, peritaje, decisión, Compin, Suseso, y pago o reembolso. La 4 trabaja en los pasos 3 a 5, y la 5, en el 2 y el 8 [Inferencia].
14. **Contexto del sector en el informe** (a pedido del usuario, que no conoce la industria).
   - Fonasa se financia sobre todo con aporte fiscal: en 2023 fue el 78 % de sus ingresos, contra 20 % de cotizaciones y 2 % de otras fuentes (balance 2023 de Fonasa, Dipres, p. 29).
   - Todos los tramos de Fonasa tienen copago cero en la red pública, y solo B, C y D compran bonos de Libre Elección (Superintendencia, julio de 2025). La página "¿FONASA o Isapre?" de la misma Superintendencia aún muestra copagos antiguos.
   - Líneas principales del proyecto de presupuesto 2027: hospitales por GRD $ 7.241 mil millones, atención primaria $ 3.960 mil millones, resto de la red pública $ 2.692 mil millones, compras a privados $ 1.104 mil millones y Libre Elección $ 934 mil millones (Dipres).
   - Codificar mal cuesta en ambos sentidos: cobrar de más es infracción (Norma 267, b.2), y sin auditorías de la codificación un hospital puede recibir menos de lo que le corresponde (tesis de la Universidad de Chile, 2023). Sirve para la alternativa 1 y para la revisión de la codificación GRD, que ya tiene especialistas.
   - Las figuras están en `01 - Informe - figuras/` y se rehacen con `python herramientas/armar_figuras.py`.
   - Rechazaron la lectura automática: fonasa.gob.cl, adjuntos.fonasa.gob.cl, gob.cl, ChileAtiende, SciELO y diarioconstitucional.cl. La Superintendencia, la Dipres y la CMF sí se leyeron.
   - En Chile no encontré un término estándar para un cobro rechazado: el informe dice "objeción". "Glosa" es el término de Brasil y Colombia; en las fuentes chilenas es otra cosa (la Glosa 06 de la ley de presupuestos, la glosa de una prestación en el arancel).
   - En Libre Elección, el bono es "el único medio de pago", y el programa de atención se emite para días cama, pabellón y anestesia general o regional. La clínica cobra con ambos (Norma 267, definiciones 23 y 24 y títulos IV y VII).

15. **Revisión crítica de todo el proyecto** ([archivo](<03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>)). Corrige lo anterior:
   - **Norma 267.** Reestructura la Resolución 277 de 2011, que ya exigía respaldo, los plazos de 5 y 210 días y las mismas infracciones. No es un detonante.
   - **Licencias.** Varias isapres contratan a ALTO Inmune y han comprado software (DF, 19-jun-2025). TrustDoc muestra los logos de ocho isapres. El gasto cayó de $ 850.099 a $ 712.135 millones entre 2024 y 2025.
   - **Acreditación.** Hay consultoras: Acreditasur, Acredita Chile y Más Calidad en Salud. Una acreditadora puede asesorar, salvo a quien vaya a evaluar en los doce meses siguientes (DS 15 de 2007, art. 24 b).
   - **Cuentas y GRD.** Med-iQ, Metamodelo y Sigesa compiten en codificación GRD, y Medilex ofrece auditar cuentas. En Brasil, Rivio y Revena hacen casi lo mismo que la alternativa 1.
   - **Finapsys.** En mayo de 2026 tenía más de 40 instituciones y levantó US$ 1 millón para cubrir las cuentas "de punta a punta".
   - **Isapres.** Bonificaron $ 2.106 mil millones en prestaciones en 2025, más del doble que la Libre Elección de Fonasa. Cerca de la mitad sería hospitalaria [Inferencia]. Tienen 60 días corridos para dar la cobertura (Circular IF 429).
   - **Incentivo.** En la auditoría GRD del Hospital El Carmen, el 88,4 % de los cambios bajó el valor. A quien paga la cuenta le puede interesar más la revisión que a quien la cobra [Inferencia].
   - **Incidentes de ciberseguridad.** Los 213 de 2025 cubren diez meses, no el año.
   - **Tamaños.** La alternativa 1 se calcula con 71 clínicas, no con "50 a 80", y todas muestran también un 10 % de los compradores.

16. **Investigación propia de la alternativa 4** ([archivo](<02 - Proyectos/Proyecto 4 - Licencias medicas/Proyecto 4 - Licencias medicas - informacion critica.md>)). El orden no cambia.
   - **Rechazos.** En 2025 las isapres rechazaron al principio el 21,6 % de 1.107.062 licencias y al final quedó el 8,4 % (Suseso). Unos seis de cada diez se dieron vuelta [Inferencia].
   - **Qué ahorra una isapre** [Inferencia]. Un rechazo que se da vuelta no cuesta subsidio extra, solo el peritaje y el trámite. El 51,8 % del gasto de 2024 no es plata recuperable; además, incluye 16,8 % acogido por las propias isapres y 12,8 % de recálculos.
   - **Quién paga.** Nueva Masvida, Consalud y Esencial dicen que usan externos (Emol, 4-jun-2025). Una tesis nombra contratos de TrustDoc con cinco isapres. Compran peritajes, abogados e investigadores, no software.
   - **Precio.** $ 74.000 por peritaje psiquiátrico (Compin del Biobío, julio de 2026). Techo de los peritajes: US$ 5,6 millones al año [Supuesto].
   - **En contra.** El gasto bajó 22 % en el primer semestre de 2026. La Suseso tiene VigIA. Las herramientas de la Circular 3895 debían estar aprobadas al 30-jun-2026.
   - **Límite legal.** Desde el 15-oct-2027, el art. 8 bis de la Ley 21.719 permite negarse a decisiones automatizadas, con excepciones: decide el contralor médico, no el software.
   - **Pista de entonces:** los empleadores públicos no recuperan todos los subsidios de licencias. La evalúa el ítem 17.

17. **Alternativa 5: recuperación de subsidios para empleadores públicos** ([investigación](<03 - Verificaciones e investigaciones/Investigacion - recuperacion de subsidios para empleadores publicos - 2026-12-21.md>)). Entra tercera; el empate de arriba sigue.
   - **Cómo funciona.** El empleador público sigue pagando el sueldo y después pide el reembolso. Plazo: seis meses contra la Compin, cinco años contra isapres y cajas de compensación. Pero hoy tramitar la licencia ya cuenta como cobrar (Suseso, Circular 3919).
   - **Quién paga.** Municipios y sus corporaciones, por licitación y a comisión. Los servicios públicos centrales deben ingresar lo recuperado a rentas generales (Ley 21.796, art. 30), así que tienen menos razones para pagar [Inferencia].
   - **Cuánto se recupera.** Vallenar recuperó $ 479 millones. En cambio, en dos corporaciones se resolvió el 9,98 % y el 5,61 % de lo pendiente en cinco años, según el propio prestador.
   - **Cuánto falta por cobrar.** La Subsecretaría de Salud Pública debía $ 29.930 millones a municipalidades al cierre de 2025, según prensa. Con las isapres serían $ 40 a 50 mil millones [Inferencia]. **No usar** los $ 387.981 millones de Contraloría como gasto ni como pérdida: son reembolsos anotados por cobrar.
   - **Auditorías municipales** ([revisión](<03 - Verificaciones e investigaciones/Investigacion - auditorias municipales de licencias medicas - 2026-12-21.md>)). Ocho municipios muestran más de $ 100 millones pendientes, sin separar bien lo rechazado. Santiago demanda al Fisco por $ 4.687 millones. Fonasa explica cerca de dos tercios donde hay desglose.
   - **Tamaño** [Supuesto]. US$ 0,6 a 5 millones al año.
   - **En contra.** Compite por precio, el software cuesta unos US$ 3 mil al año, hay un proyecto de ley de pago automático (boletín 17.678-11) y el caso de Castro está en Fiscalía. Choca con la alternativa 4.
   - **Corrección.** El archivo del proyecto 4 decía que no había licitaciones con comisión: sí las hay.

18. **Clínicas independientes** ([conteo de clínicas](<03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>)). Responde la pregunta 1 del veredicto.
   - **Cuántas.** De las 71 acreditadas, 34 son de los seis grupos grandes, 16 de cinco grupos medianos, 13 de doce dueños sueltos y 8 no parecen clientes. Quedan 17 compradores posibles.
   - **Finapsys** muestra en su sitio 22 logos de clientes, entre ellos 7 de los 17. Corrige el ítem 12, que decía que no había datos sobre su peso: el usuario lo había advertido.
   - **Tamaño** [Supuesto]. US$ 0,9 a 2,9 millones al año, en vez de US$ 2,1 a 7,1 millones. Corrige el ítem 15.
   - **Se están juntando.** Desde 2024, al menos cinco clínicas pasaron a un grupo.
   - **A quién entrevistar primero:** Andes Salud, Interclínica, Clínicas del Cobre (Fusat), Isamédica y Clínica Alemana de Osorno.

## 5. Mapa de archivos

```
ideas-medicas-test/
├── 00 - Contexto del proyecto.md        este índice
├── 00 - Hoja de datos.md               cifras que se repiten, con su fuente y su cuidado
├── 01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md
├── 01 - Informe - figuras/              figuras del informe: fuente HTML y PNG
├── 02 - Proyectos/
│   ├── Proyecto 1 - Auditoria de cuentas/
│   ├── Proyecto 2 - Acreditacion 2028/
│   ├── Proyecto 3 - Ciberseguridad/
│   └── Proyecto 4 - Licencias medicas/  las cuatro carpetas tienen lo mismo:
│       ├── … - informacion critica.md
│       ├── … - presentacion.html        se abre con doble clic
│       ├── … - presentacion.pdf
│       └── laminas/                     fuente editable de la presentación
├── 03 - Verificaciones e investigaciones/
├── 04 - Fuentes primarias/              copias de texto de leyes, normas e informes
├── 05 - Veredicto.md                    opinión final, objetivo actual y resultados de la prueba
└── herramientas/                        scripts que arman las presentaciones y las figuras
```

| Archivo | Qué contiene |
| --- | --- |
| [00 - Hoja de datos.md](<00 - Hoja de datos.md>) | Cada cifra que se repite en varios archivos, con fecha, fuente, el matiz que no se puede perder y dónde aparece |
| [01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md](<01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>) | Informe, versión 3.4: contexto del sector, las cinco alternativas con actores y FODA, áreas operativas, requisitos de entrada, comparación con una sola vara, prueba de seis semanas y lista de cambios. Es la versión de referencia. El nombre conserva "Tres alternativas" para no romper enlaces |
| [Figura del recorrido de una prestación](<01 - Informe - figuras/recorrido-de-una-prestacion.png>) | Imagen que usa el informe: los ocho pasos de una prestación y dónde entra cada alternativa. Su fuente es el .html de la misma carpeta |
| [Figura del recorrido de una licencia médica](<01 - Informe - figuras/recorrido-de-una-licencia.png>) | Los ocho pasos de una licencia, dónde entran las alternativas 4 y 5 y quién ya vende algo parecido. Su fuente es el .html de la misma carpeta |
| Proyecto 1: [información crítica](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - presentacion.pdf>) | Canales de pago, reglas de cobro de Fonasa e isapres, acceso a datos, deuda, compradores, competencia, precio, capital de trabajo, equipo y preguntas abiertas. Presentación de 16 láminas, con el recorrido de una prestación |
| Proyecto 2: [información crítica](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - presentacion.pdf>) | DS 29, mercado, proceso y aranceles, dónde fallan los centros, compradores, per cápita, competencia y preguntas abiertas. Presentación de 16 láminas, con el recorrido de una prestación |
| Proyecto 3: [información crítica](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - presentacion.pdf>) | Ley 21.663, OIV de salud, deberes y sanciones de la Ley 21.719, incidentes, competencia, variante evaluada, precio y preguntas abiertas. Presentación de 15 láminas, con el recorrido de una prestación |
| Proyecto 4: [información crítica](<02 - Proyectos/Proyecto 4 - Licencias medicas/Proyecto 4 - Licencias medicas - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 4 - Licencias medicas/Proyecto 4 - Licencias medicas - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 4 - Licencias medicas/Proyecto 4 - Licencias medicas - presentacion.pdf>) | Cómo se tramita una licencia, cuántos rechazos se dan vuelta, qué ahorra una isapre, quién compra y qué, Circular 3895, límites legales y éticos, competencia, precio y su choque con la alternativa 5. Presentación de 16 láminas, con el recorrido de una licencia |
| [Problemas del sistema de salud chileno y oportunidades para un producto nuevo.md](<03 - Verificaciones e investigaciones/Problemas del sistema de salud chileno y oportunidades para un producto nuevo.md>) | Documento original del usuario. No modificar |
| [Verificacion del documento - 2026-12-20.md](<03 - Verificaciones e investigaciones/Verificacion del documento - 2026-12-20.md>) | Verificación, afirmación por afirmación, del documento original |
| [Investigacion SaaS fichas clinicas - 2026-12-20.md](<03 - Verificaciones e investigaciones/Investigacion SaaS fichas clinicas - 2026-12-20.md>) | Investigación sobre un SaaS de fichas clínicas y por qué se descartó |
| [Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md](<03 - Verificaciones e investigaciones/Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md>) | Verificación del segundo documento externo: comparación con la OCDE, problemas del sistema, deudas tecnológicas, quién pagaría por arreglar cada problema y cinco espacios para emprender, evaluados con el criterio del informe |
| [Investigacion - pagadores vecinos y licencias medicas - 2026-12-21.md](<03 - Verificaciones e investigaciones/Investigacion - pagadores vecinos y licencias medicas - 2026-12-21.md>) | Seguimiento de los pagadores vecinos (licitación de Fonasa de 2021 y aseguradoras complementarias) y base de la alternativa 4: control de licencias médicas para isapres, con la Circular 3895 de la Suseso |
| [Investigacion - competencia con Finapsys - 2026-12-21.md](<03 - Verificaciones e investigaciones/Investigacion - competencia con Finapsys - 2026-12-21.md>) | Qué vende Finapsys, si concentra el mercado, la revisión clínica como espacio propio de la alternativa 1 y los cambios a su prueba. Sus cifras son de 2025: las de mayo de 2026 están en la revisión crítica |
| [Investigacion - recuperacion de subsidios para empleadores publicos - 2026-12-21.md](<03 - Verificaciones e investigaciones/Investigacion - recuperacion de subsidios para empleadores publicos - 2026-12-21.md>) | Base de la alternativa 5: cómo se mueve la plata, las seis preguntas, licitaciones, cuánto falta por cobrar, tamaño y cómo probarla con datos públicos |
| [Investigacion - auditorias municipales de licencias medicas - 2026-12-21.md](<03 - Verificaciones e investigaciones/Investigacion - auditorias municipales de licencias medicas - 2026-12-21.md>) | Cuánto tienen pendiente diez municipios, quién lo debe, la cifra nacional, dos correcciones y qué pedir por transparencia |
| [Investigacion - clinicas independientes - 2026-12-21.md](<03 - Verificaciones e investigaciones/Investigacion - clinicas independientes - 2026-12-21.md>) | Las 71 clínicas acreditadas por dueño, los 17 compradores posibles de la alternativa 1, cuáles muestra Finapsys como clientes y a quién entrevistar primero |
| [Revision critica del proyecto - 2026-12-21.md](<03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>) | Sesgos, errores, puntos ciegos, las cuatro opciones comparadas con la misma vara, una prueba corregida y la lista de correcciones, ya aplicadas |
| [04 - Fuentes primarias/README.md](<04 - Fuentes primarias/README.md>) | Índice de las copias de fuentes primarias (50 textos y 1 imagen) y de las que no se pudieron guardar |
| [05 - Veredicto.md](<05 - Veredicto.md>) | Opinión sobre cada alternativa, por qué el foco es la 1, qué hay que comprobar, cuándo abandonarla y una tabla para anotar resultados |
| [herramientas/README.md](herramientas/README.md) | Cómo rehacer las presentaciones y las figuras del informe, y licencia de las tipografías |

**Cómo cambiar una presentación.** Editar las láminas en la carpeta `laminas/slides/` del proyecto y correr `python herramientas/armar_presentaciones.py` desde esta carpeta. El script rehace en segundos el HTML y el PDF de los cuatro proyectos. Los archivos "presentacion" no se editan a mano, porque se sobrescriben. El detalle está en [herramientas/README.md](herramientas/README.md).

**Cómo cambiar las figuras del informe.** Editar el `.html` en `01 - Informe - figuras/` y correr `python herramientas/armar_figuras.py` desde esta carpeta. El script rehace los dos PNG.

## 6. Versiones en línea, eliminadas

El 21-dic-2026 el usuario pidió trabajar solo en local, y ese mismo día eliminó todas las versiones en claude.ai: el informe, la evaluación consolidada anterior y las tres presentaciones. Las únicas versiones son las locales (sección 5). El documento original del usuario todavía enlaza a la evaluación consolidada: ese enlace ya no abre, y el archivo no se modifica.

## 7. Próximos pasos

Desde el 21-dic-2026 solo se prueba la alternativa 1. Las siete preguntas, con sus umbrales y cuándo abandonar, están en el [veredicto](<05 - Veredicto.md>), y ahí mismo se anotan los resultados. **Manda sobre "Cómo probarlas en seis semanas" del informe**, que se escribió para probar cinco alternativas. De esa sección siguen sirviendo las preguntas para isapres y clínicas sobre cuentas.

| Paso | De quién es | Estado |
| --- | --- | --- |
| Escribir media página con la plata, los meses y el tamaño mínimo de negocio | Usuario | Pendiente |
| Contar cuántas de las 71 clínicas acreditadas no son de los grandes grupos (pregunta 1) | Escritorio | **Hecho:** 29 clínicas, 17 compradores |
| Preparar la guía de entrevistas y el mensaje para pedir reuniones | Se puede hacer desde el escritorio | Pendiente |
| Conversar con 4 o 5 isapres y después con 5 clínicas medianas (preguntas 2 y 3) | Usuario | Pendiente |
| Propuesta escrita con precio y, en paralelo, la consulta al abogado (preguntas 4 y 5) | Usuario, con borradores preparados aquí | Pendiente |
| Encontrar un socio con experiencia en auditoría de cuentas médicas | Usuario | Pendiente |

**Lo que ya no se hace:** las solicitudes de transparencia de la alternativa 5 y la prueba con prestadores dentales de la alternativa 2.

La consulta al abogado cubre cuatro puntos:

- el art. 13 de la Ley 20.584, incluido si basta con que la ficha la abra personal autorizado de la clínica;
- el mandato del art. 8 de la Ley 19.628;
- el encargo del art. 15 bis de la Ley 21.719;
- la evaluación de impacto de la Ley 21.719 (arts. 15 ter y 16 bis): si la clínica la necesita antes de contratar la auditoría, y si pedir consentimiento la evita.

## 8. Fechas que hay que volver a comprobar antes de usarlas

| Fecha | Qué pasa | Fuente |
| --- | --- | --- |
| 1-dic-2026 | Las isapres deben cubrir el pago asociado a diagnóstico (PAD) | Circular IF 518 |
| 21-dic-2026 | Rige la Norma Técnica 267 de Fonasa para la Modalidad Libre Elección. Reemplaza a la Resolución 277 de 2011 con casi las mismas exigencias | Decreto 75 exento, Diario Oficial del 18-dic-2026 |
| 31-dic-2026 | Plazo de la meta COMGES para que la atención primaria pública presente sus solicitudes de acreditación | Orientaciones Técnicas COMGES 2026 |
| 31-dic-2026 | Isapres y Compin deben tener funcionando sus controles de licencias médicas e iniciar la integración de herramientas tecnológicas | Suseso, Circular 3895 (Compendio de licencias médicas, Libro VI, Título V) |
| 4-ene-2027 | Un solo procedimiento en la Compin para la revisión obligatoria y el reclamo. **Es un proyecto de circular, sin aprobar** | Suseso, proyecto de circular en trámite |
| 31-mar-2027 | Primer informe anual de isapres y Compin a la Suseso sobre esos controles [Inferencia sobre el primer año] | Ídem |
| 30-jun-2027 | Termina el convenio de Fonasa de cirugías no GES pagadas por GRD | Res. Ex. 1G 8 |
| 15-oct-2027 | Rige la ley de datos personales (Ley 21.719) | Ley 21.855 |
| 1-jul-2028 | Acreditación obligatoria para dar GES en odontología, anatomía patológica y el 80 % de la atención primaria | DS 29 de 2025, art. 15 |
| 15-oct-2028 | Terminan los doce meses en que la Agencia puede sancionar con amonestación escrita a las empresas de menor tamaño | Ley 21.719, artículo sexto transitorio |
| 30-nov-2028 | Termina el convenio de Fonasa de camas críticas pagadas por GRD | Res. Ex. 1G 8 |
| Sin fecha | El reglamento de la Ley 21.668 sobre interoperabilidad de fichas sigue pendiente | EstadoDiario, citado en el informe |
| Sin fecha | Reforma de los subsidios por licencia (boletín 17.678-11): dos días sin pago para todos y reembolso a organismos públicos en 30 días, aunque no lo pidan. En la Comisión de Salud del Senado al 16-dic-2026 | Soy de Osorno, citado en el proyecto 4; texto en la carpeta 04 |
| Sin fecha | La Agencia de Protección de Datos Personales publica la lista orientativa de tratamientos que requieren evaluación de impacto. No la encontré el 21-dic-2026 | Ley 21.719, art. 15 ter |
