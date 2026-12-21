# Contexto del proyecto: emprender en salud en Chile

Índice para retomar el trabajo en sesiones futuras. Actualizado el 21 de diciembre de 2026. Empieza por aquí y abre los demás archivos solo cuando los necesites.

## 1. Estado

- El objetivo es decidir qué empresa de salud crear en Chile. Todavía no hay decisión.
- Quedaron tres alternativas, ordenadas por viabilidad. Cada una tiene sección en el informe, un archivo de información crítica y una presentación en HTML y PDF. Todo está en local.
- El informe va en su versión 2. Integra una revisión de Gemini que se verificó punto por punto. El orden no cambió.
- Ese mismo día se verificó un segundo documento externo, con una comparación con la OCDE y cinco espacios para emprender. Ningún espacio supera a la alternativa 1, así que el orden tampoco cambió.
- Después se agregó la evaluación de impacto de la Ley 21.719, que alcanzaría a casi todo prestador [Inferencia]. Refuerza la variante descartada de la alternativa 3, pero el orden no cambió.
- El siguiente paso son las pruebas de seis semanas, sin escribir código (sección 7).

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

Sitios que bloquearon la lectura automática (403):

- noticias de minsal.cl;
- colegiomedico.cl y vidatres.cl;
- camara.cl y theclinic.cl;
- la base LEAP de la ONU;
- oecd.org, incluida la nota de Chile de Panorama de la Salud 2025;
- senado.cl;
- el PDF de la Ley 21.855 en el Diario Oficial, aunque otros PDF de ese sitio sí se descargaron.

Además, la lectura automática no acepta PDF de más de 10 MB, como el estudio de gasto en medicamentos de la CIF.

Los textos legales de BCN (leychile) cargan con JavaScript y no se pueden leer así. Hay que buscar esos datos en otras fuentes.

## 3. Ranking por viabilidad

| Lugar | Alternativa | Por qué ese lugar | Riesgo principal |
| --- | --- | --- | --- |
| 1 | Auditoría de cuentas hospitalarias antes de cobrar | Es la única con compradores que ya pagan: Finapsys tiene más de 20 clientes. La Norma Técnica 267 de Fonasa rige desde el 21-dic-2026 y exige respaldo para cada cobro. El presupuesto 2027 aumenta las compras públicas a privados | El acceso a la ficha clínica (art. 13 de la Ley 20.584). Hay pocos compradores: 71 clínicas con hospitalización acreditadas. Además, el servicio solo acorta el atraso propio de la clínica. En julio de 2025, el 65 % de la deuda era Ley de Urgencia y rebases, y la parte que es error de la clínica no está medida |
| 2 | Preparación para la acreditación obligatoria de 2028 | La fecha es firme: 1-jul-2028 (DS 29 de 2025, art. 15). Los segmentos nuevos casi no tienen centros acreditados | Entre los privados, 2028 solo suma odontología y anatomía patológica: la atención abierta privada ya está obligada. No encontré a nadie que pague a un tercero por prepararse, y el Estado apoya gratis a su red |
| 3 (condicional) | Ciberseguridad y cumplimiento para prestadores de salud | Es la obligación más dura: la Ley 21.663 exige una alerta en 3 horas y fija multas de hasta 40.000 UTM para un OIV | Empresas de seguridad y abogados ya ocupan el terreno. Solo es viable con un socio con credenciales de seguridad y operación las 24 horas |

**Descartadas antes.** Las razones están en el informe y en los archivos de verificación:

- las tres apuestas originales, tal como estaban planteadas: software de cobranza, seguridad de la ficha para acreditación y conciliación de bonos;
- un SaaS de ficha y agenda para consultas;
- un escriba con IA;
- fichas para hospitales o atención primaria;
- listas de espera, como producto para el Estado;
- un producto para la ley de datos personales. Ya no se descarta por la postergación, sino porque el delegado es voluntario, el primer año la Agencia puede sancionar con amonestación a las empresas de menor tamaño y ya hay oferta. A favor de reabrirlo: la evaluación de impacto alcanzaría a casi todo prestador, y omitirla es gravísima [Inferencia];
- interoperabilidad de fichas;
- competir con I-MED.

**Primera pasada, sin ganadora.** Áreas operativas: pabellones, inasistencias, hospitalización domiciliaria y listas de espera. Son problemas medidos, pero de comprador público o de negocio clínico.

**Cinco espacios de un documento externo, sin ganador:**

- un intermediario de cumplimiento e interoperabilidad;
- coordinar la capacidad: inasistencias, sobrecupos y pabellones;
- documentación clínica con IA;
- hospitalización domiciliaria y monitoreo remoto;
- más resolución en la atención primaria.

Cada uno falla por al menos una de estas razones: nadie paga todavía, ya hay competidores con capital, lo compra el Estado o es un negocio clínico.

**Fuera del ranking.** Un software para un nicho que se pueda exportar, como hizo HealthAtom, que opera en 25 países. No se encontró el nicho.

**Si ninguna alternativa pasa sus umbrales.** Conviene trabajar un tiempo dentro del rubro y buscar el problema desde adentro.

## 4. Hallazgos del 21-dic-2026

Todos están integrados en la versión 2 del informe y en los archivos de cada proyecto.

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

## 5. Mapa de archivos

```
ideas-medicas-test/
├── 00 - Contexto del proyecto.md        este índice
├── 01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md
├── 02 - Proyectos/
│   ├── Proyecto 1 - Auditoria de cuentas/
│   ├── Proyecto 2 - Acreditacion 2028/
│   └── Proyecto 3 - Ciberseguridad/     las tres carpetas tienen lo mismo:
│       ├── … - informacion critica.md
│       ├── … - presentacion.html        se abre con doble clic
│       ├── … - presentacion.pdf
│       └── laminas/                     fuente editable de la presentación
├── 03 - Verificaciones e investigaciones/
├── 04 - Fuentes primarias/              copias de texto de leyes, normas e informes
└── herramientas/                        script que arma las presentaciones
```

| Archivo | Qué contiene |
| --- | --- |
| [01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md](<01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>) | Informe, versión 2: canales de pago, actores, FODA, áreas operativas, requisitos de entrada, comparación, pruebas de seis semanas y lista de cambios. Es la versión de referencia |
| Proyecto 1: [información crítica](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - presentacion.pdf>) | Canales de pago, reglas de cobro de Fonasa e isapres, acceso a datos, deuda, compradores, competencia, precio, capital de trabajo, equipo y preguntas abiertas. Presentación de 15 láminas |
| Proyecto 2: [información crítica](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 2 - Acreditacion 2028/Proyecto 2 - Acreditacion 2028 - presentacion.pdf>) | DS 29, mercado, proceso y aranceles, dónde fallan los centros, compradores, per cápita, competencia y preguntas abiertas. Presentación de 15 láminas |
| Proyecto 3: [información crítica](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - informacion critica.md>), [presentación](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - presentacion.html>) y [PDF](<02 - Proyectos/Proyecto 3 - Ciberseguridad/Proyecto 3 - Ciberseguridad - presentacion.pdf>) | Ley 21.663, OIV de salud, deberes y sanciones de la Ley 21.719, incidentes, competencia, variante evaluada, precio y preguntas abiertas. Presentación de 14 láminas |
| [Problemas del sistema de salud chileno y oportunidades para un producto nuevo.md](<03 - Verificaciones e investigaciones/Problemas del sistema de salud chileno y oportunidades para un producto nuevo.md>) | Documento original del usuario. No modificar |
| [Verificacion del documento - 2026-12-20.md](<03 - Verificaciones e investigaciones/Verificacion del documento - 2026-12-20.md>) | Verificación, afirmación por afirmación, del documento original |
| [Investigacion SaaS fichas clinicas - 2026-12-20.md](<03 - Verificaciones e investigaciones/Investigacion SaaS fichas clinicas - 2026-12-20.md>) | Investigación sobre un SaaS de fichas clínicas y por qué se descartó |
| [Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md](<03 - Verificaciones e investigaciones/Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md>) | Verificación del segundo documento externo: comparación con la OCDE, problemas del sistema, deudas tecnológicas y cinco espacios para emprender, evaluados con el criterio del informe |
| [04 - Fuentes primarias/README.md](<04 - Fuentes primarias/README.md>) | Índice de las copias de fuentes primarias (22 textos y 1 imagen) y de las que no se pudieron guardar |
| [herramientas/README.md](herramientas/README.md) | Cómo rehacer las presentaciones y licencia de las tipografías |

**Cómo cambiar una presentación.** Editar las láminas en la carpeta `laminas/slides/` del proyecto y correr `python herramientas/armar_presentaciones.py` desde esta carpeta. El script rehace en segundos el HTML y el PDF de los tres proyectos. Los archivos "presentacion" no se editan a mano, porque se sobrescriben. El detalle está en [herramientas/README.md](herramientas/README.md).

## 6. Enlaces en Claude, ya no mantenidos

El 21-dic-2026 el usuario pidió trabajar solo en local. Estas versiones en línea quedaron desactualizadas: no tienen las correcciones de la versión 2, y el informe en línea no se pudo abrir desde la sesión. Las presentaciones de referencia son ahora las locales, en HTML y PDF (sección 5).

- Informe: https://claude.ai/artifact/7SnKGEXUrzVX6MRSCy3t2o
- Evaluación consolidada anterior: https://claude.ai/artifact/QWggmyExnppxUdAULB6nPS
- Presentación 1: https://claude.ai/artifact/BhaeTGFs2xKHtGoiTyxLzQ
- Presentación 2: https://claude.ai/artifact/YLivCQ5rZuFMowdcbbKmty
- Presentación 3: https://claude.ai/artifact/TvTDeJTaZdMt7H4wHSVYR2

## 7. Próximos pasos

Pruebas de seis semanas. Los umbrales se fijan antes de empezar, y si no se cumplen, la alternativa se descarta. El detalle está en el informe.

| Alternativa | Qué hacer | Seguir si |
| --- | --- | --- |
| 1 | Entrevistar a 10 clínicas medianas o regionales, en finanzas, facturación y contraloría médica. Preguntar por canal (Libre Elección, Ley de Urgencia, GRD, isapres), objeciones por causa y modelo de cobro aceptable. Preguntar también si ya tienen proveedor para la Ley 21.719 y su evaluación de impacto: la respuesta sirve para reabrir o no la variante de la alternativa 3. Firmar un contrato de encargo de datos antes de tocar un archivo | Al menos 5 atribuyen un tercio o más del plazo de cobro a su propio proceso, como máximo 3 usan Finapsys y al menos 2 firman un piloto pagado |
| 2 | Contar los prestadores de odontología y anatomía patológica que dan GES (Intendencia de Prestadores, redes GES de las isapres). Buscar compras de asesoría en Mercado Público. Entrevistar a 5 municipios y 5 prestadores de odontología o anatomía patológica | Al menos 3 tienen presupuesto para apoyo externo y 2 firman un piloto pagado |
| 3 | Solo con un socio de seguridad. Contar los prestadores de salud en la Resolución exenta 87 de la ANCI. Entrevistar a 5 prestadores OIV | Al menos 2 no tienen proveedor y aceptan una propuesta pagada |

Antes de la alternativa 1 conviene pedir la opinión de un abogado sobre cuatro puntos:

- el art. 13 de la Ley 20.584;
- el mandato del art. 8 de la Ley 19.628;
- el encargo del art. 15 bis de la Ley 21.719;
- la evaluación de impacto de la Ley 21.719 (arts. 15 ter y 16 bis): si la clínica la necesita antes de contratar la auditoría, y si pedir consentimiento la evita.

Cualquiera de las tres necesita un socio con experiencia en el tema. La tabla "Requisitos de entrada" del informe dice cuál.

## 8. Fechas que hay que volver a comprobar antes de usarlas

| Fecha | Qué pasa | Fuente |
| --- | --- | --- |
| 1-dic-2026 | Las isapres deben cubrir el pago asociado a diagnóstico (PAD) | Circular IF 518 |
| 21-dic-2026 | Rige la Norma Técnica 267 de Fonasa para la Modalidad Libre Elección | Decreto 75 exento, Diario Oficial del 18-dic-2026 |
| 31-dic-2026 | Plazo de la meta COMGES para que la atención primaria pública presente sus solicitudes de acreditación | Orientaciones Técnicas COMGES 2026 |
| 30-jun-2027 | Termina el convenio de Fonasa de cirugías no GES pagadas por GRD | Res. Ex. 1G 8 |
| 15-oct-2027 | Rige la ley de datos personales (Ley 21.719) | Ley 21.855 |
| 1-jul-2028 | Acreditación obligatoria para dar GES en odontología, anatomía patológica y el 80 % de la atención primaria | DS 29 de 2025, art. 15 |
| 15-oct-2028 | Terminan los doce meses en que la Agencia puede sancionar con amonestación escrita a las empresas de menor tamaño | Ley 21.719, artículo sexto transitorio |
| 30-nov-2028 | Termina el convenio de Fonasa de camas críticas pagadas por GRD | Res. Ex. 1G 8 |
| Sin fecha | El reglamento de la Ley 21.668 sobre interoperabilidad de fichas sigue pendiente | EstadoDiario, citado en el informe |
| Sin fecha | La Agencia de Protección de Datos Personales publica la lista orientativa de tratamientos que requieren evaluación de impacto. No la encontré el 21-dic-2026 | Ley 21.719, art. 15 ter |
