# Proyecto 4: control de licencias médicas para isapres

Información crítica para desarrollarlo. Escrito el 21 de diciembre de 2026. Complementa el [informe](<../../01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>), donde este proyecto empata arriba con la alternativa 1, la auditoría de cuentas. Sigue a la [investigación](<../../03 - Verificaciones e investigaciones/Investigacion - pagadores vecinos y licencias medicas - 2026-12-21.md>) que lo encontró y a la [revisión crítica](<../../03 - Verificaciones e investigaciones/Revision critica del proyecto - 2026-12-21.md>) que lo subió al ranking. Las cifras que se repiten en varios archivos están en la [hoja de datos](<../../00 - Hoja de datos.md>).

**Cómo leer este archivo.** Cada dato lleva su fuente. [Inferencia] marca una conclusión propia a partir de la evidencia. [Supuesto] marca un número propio sin validar. [Solo búsqueda] marca un dato visto en resultados de búsqueda sin abrir la página. Las copias de texto de las fuentes primarias están en [04 - Fuentes primarias/](<../../04 - Fuentes primarias/README.md>).

**Palabras que se usan mucho aquí:**

- **Subsidio (SIL).** Lo que recibe el trabajador con licencia en vez del sueldo. Si está en una isapre y la causa es una enfermedad común, lo paga la isapre.
- **Contraloría médica.** El equipo de la isapre que decide si autoriza, reduce o rechaza cada licencia. Firma un médico, el contralor.
- **Peritaje.** Una segunda opinión: otro médico evalúa al paciente y dice si el reposo se justifica.
- **Compin.** La comisión médica del Ministerio de Salud que revisa los rechazos de las isapres.
- **Suseso.** La Superintendencia de Seguridad Social. Dicta las reglas y es la última instancia.

## 1. En cinco líneas

- **Qué es.** Ayudar a la isapre a decidir qué licencias autorizar de inmediato, cuáles mandar a peritaje y cuáles rechazar con un expediente que resista a la Compin. No es un servicio para rechazar más.
- **Por qué ahora.** La Circular 3895 de la Suseso obliga a isapres y Compin a usar herramientas de análisis de datos, con los controles funcionando al 31-dic-2026 y un informe anual cada marzo ([Suseso](https://www.suseso.gob.cl/622/w3-propertyvalue-833378.html)).
- **Quién paga.** Diez isapres. Siete de ellas tienen o tuvieron proveedores externos para esto, según la prensa y una tesis (sección 4). Lo que compran son peritajes, abogados e investigadores; de software hay una sola mención.
- **Riesgo principal.** El problema se achica y el terreno está ocupado. El gasto cayó 16,2 % en 2025 y 22 % en el primer semestre de 2026.
- **Lo que falta saber.** Cuánto gasta cada isapre en peritajes, cuántos pide y si pagaría por elegirlos mejor.

## 2. Cómo se tramita una licencia

1. **Emisión.** El médico genera la licencia, casi siempre electrónica.
2. **Empleador.** La completa en el sistema y sigue a la isapre. Cerca del 4 % se detiene aquí, sobre todo porque el empleador no está en el sistema electrónico ([Suseso, proyección 2026](https://www.suseso.cl/607/articles-775444_archivo_01.pdf)).
3. **Revisión de la isapre.** Tiene 3 días hábiles para pronunciarse; la Compin tiene 7 para las licencias de Fonasa (misma fuente).
4. **Peritaje, si lo pide.** Lo hace un médico externo o propio.
5. **Decisión.** Autoriza, reduce o rechaza.
6. **Compin.** Revisa por dos caminos. Uno es obligatorio: la isapre debe mandarle los antecedentes de **cada** licencia que rechaza o reduce, para que la Compin "pueda ratificar o denegar" (Ley 20.585, art. 3, inciso tercero). El otro es el reclamo del trabajador ([Suseso, proyecto de circular](https://www.suseso.gob.cl/612/articles-786077_archivo_01.pdf)).
7. **Suseso.** De lo que resuelve la Compin se puede apelar a la Suseso ([Compendio, Libro II, Título IV](https://www.suseso.cl/622/alt-propertyvalue-774963.pdf)).
8. **Pago.** La isapre paga el subsidio. Si el trabajador es funcionario público, el empleador sigue pagando el sueldo y la isapre le reembolsa a él (sección 9).

### Cuánto se rechaza y cuánto se da vuelta

Licencias electrónicas de origen común resueltas por las isapres ([Suseso, datos al 14-nov-2026](https://www.suseso.gob.cl/607/articles-796254_archivo_01.pdf)):

| Dato | 2025 | Enero a octubre de 2026 |
| --- | --- | --- |
| Licencias resueltas | 1.107.062 | 823.088 (12,1 % menos que en igual período de 2025) |
| Rechazo en primera instancia | 21,6 % | 18,8 % |
| Rechazo en última instancia | 8,4 % | 8,6 % (quedan casos abiertos) |
| Salud mental, primera instancia | 52,6 % | 47,6 % |
| Salud mental, última instancia | 21,1 % | 23,4 % |
| Fonasa, primera y última instancia, para comparar | 5,8 % y 5,6 % | 5,6 % y 6,6 % |

- **Seis de cada diez rechazos no se sostienen** [Inferencia]. El 21,6 % de 1.107.062 son unas 239 mil licencias rechazadas al principio. Al final quedaron 93.334. Unas 146 mil, el 61 %, dejaron de estar rechazadas.
- **Cuidado con 2025.** La Suseso avisa que ese año incluye una regularización de casos que ella misma ordenó a las isapres.
- **Nueva Masvida da una cifra peor.** En tres años, la Compin objetó el 73,7 % de sus rechazos, "lo que significa que finalmente deben ser pagadas" ([Emol, 4-jun-2025](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html)).
- **Cada isapre es distinta.** En 2024, las isapres abiertas rechazaron o redujeron en promedio el 47,7 % de los días pedidos: Cruz Blanca el 58,2 %, Nueva Masvida el 52,8 % y Esencial el 4,5 % ([Superintendencia, licencias tramitadas en 2024](https://www.superdesalud.gob.cl/app/uploads/2026/03/i-informe-de-lm-tramitadas-sistema-isapre.pdf)). Esencial no tiene el problema; otras tienen mucho.

## 3. La plata

### Cuánto gastan las isapres

| Dato | Valor | Fuente |
| --- | --- | --- |
| Gasto en licencias, serie comparable | $ 850.099 millones en 2024 y $ 712.135 millones en 2025, en pesos de diciembre de 2025: 16,2 % menos | [ICSA 2025, tabla 1A](https://www.superdesalud.gob.cl/app/uploads/2026/03/1-resultados_icsa_2025.pdf) |
| Primer semestre de 2026, isapres abiertas | $ 297.205 millones, 22 % menos que los $ 381.918 millones de un año antes. Pasó de 18,6 % a 13,7 % de los ingresos por cotizaciones | [El Dínamo, 26-nov-2026](https://www.eldinamo.cl/economia/2026/11/26/isapres-anotan-ganancias-por-28-735-millones-este-es-el-factor-que-explica-el-repunte-de-la-industria/) |
| Pagado por reclamos en 2024 | $ 474.378 millones, el 51,8 % de $ 915.044 millones | [Superintendencia, septiembre de 2025](https://www.superdesalud.gob.cl/app/uploads/2026/03/ii-informe-del-gasto-sil-sistema-isapre.pdf) |
| Subsidio diario promedio en isapres, 2025 | $ 72.946, con 9,1 días autorizados por licencia (sin Cruz Blanca) | [Suseso, proyección 2026](https://www.suseso.cl/607/articles-775444_archivo_01.pdf) |

- **Matiz del 51,8 %.** No todo es un fallo de la Compin: ella acogió el 70,4 % de ese monto, las propias isapres el 16,8 % y el 12,8 % restante son recálculos del subsidio (misma fuente de la Superintendencia).
- **No mezclar las dos series.** Los $ 915.044 millones vienen de otro estudio, en pesos de diciembre de 2024.
- **Una licencia promedio** vale cerca de $ 664 mil para la isapre: $ 72.946 por 9,1 días. Es un techo: en el sector privado, una licencia de 10 días o menos no paga los tres primeros [Inferencia].

### Qué ahorra de verdad una isapre

Este es el punto que más cambia la idea. Todo es [Inferencia].

- **Un rechazo que se da vuelta no cuesta subsidio extra.** La isapre paga lo mismo que habría pagado si autorizaba. Lo que pierde es el peritaje, las horas de trámite y, si el empleador es público, reajustes e intereses por el atraso. Por eso el 51,8 % **no** es plata que se pueda ahorrar.
- **Lo que ahorra es el rechazo que se sostiene.** Un peritaje de $ 74.000 se paga solo si sube en unos 11 puntos la probabilidad de que un rechazo resista (74 dividido por 664).
- **El peritaje parece servir.** En Nueva Masvida, la Compin ratificó el 45 % de los rechazos con peritaje, contra un 26,3 % del total de sus rechazos en tres años ([Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html)). Es lo que declara la isapre, y puede que mande a peritaje los casos más claros.
- **Dónde estaría el valor de una herramienta que elige:**
  - autorizar de inmediato lo que la Compin igual va a autorizar, y ahorrarse el peritaje y el trámite;
  - mandar a peritaje lo que tiene opciones reales de sostenerse;
  - armar el expediente que la Compin pide, y con los mismos datos el informe anual a la Suseso.

## 4. Quién compra y qué compra hoy

**Son diez isapres, siete abiertas y tres cerradas** ([Superintendencia, 26-nov-2026](https://www.superdesalud.gob.cl/noticias/2026/11/superintendencia-de-salud-informa-que-el-sistema-isapre-registro-un-resultado-de-32-794-millones-entre-enero-y-junio-de-2026/)). Colmena, Banmédica, Consalud y Cruz Blanca tienen el 78,2 % de los beneficiarios ([Superintendencia, 27-ene-2026](https://www.superdesalud.gob.cl/noticias/2026/01/sistema-isapre-registra-25-millones-de-beneficiarios-a-septiembre-de-2025/)). Banmédica y Vida Tres comparten su plan contra el fraude, así que podrían decidir juntas [Inferencia].

| Isapre | Qué dice que hace | Fuente |
| --- | --- | --- |
| Nueva Masvida | El 30 % de las licencias que rechaza o reduce pasa antes por "un médico especialista externo e imparcial". Su gasto en peritajes subió casi 300 % desde 2021 | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html); [DF](https://www.df.cl/empresas/salud/los-ajustes-de-las-isapres-para-contener-costos-mas-fiscalizacion-de) |
| Consalud | Peritajes de psiquiatría "a partir de diferentes proveedores habilitados" y más de 440 querellas entre 2021 y 2025 | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html) |
| Esencial | "Contamos con un prestador externo especializado en fraude médico", que investiga en terreno y revisa fichas | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html) |
| Cruz Blanca | Gastó 386 % más en peritajes entre el segundo semestre de 2022 y el primero de 2023. Sus licencias tramitadas bajaron de 457.328 en 2022 a 146.455 en 2024 | [DF](https://www.df.cl/empresas/salud/los-ajustes-de-las-isapres-para-contener-costos-mas-fiscalizacion-de) |
| Colmena | Peritajes, revisión de fichas y un sistema propio, "FADE", centrado en licencias psiquiátricas | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html); [DF](https://www.df.cl/empresas/salud/los-ajustes-de-las-isapres-para-contener-costos-mas-fiscalizacion-de) |
| Banmédica y Vida Tres | Comité contra el fraude desde 2020. Las licencias de médicos denunciados bajaron 67 % entre 2020 y 2024 | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html) |

- **Contratos con nombre.** Una tesis de la Universidad de Chile sobre TrustDoc dice que la empresa "tiene contrato de prestación de servicios" con Banmédica, Consalud, Colmena, Isalud y Cruz Blanca, para peritajes de segunda opinión ([resumen](https://repositorio.uchile.cl/handle/2250/198095)). Es de la época de la pandemia: no sé si siguen vigentes.
- **Software.** "las isapres han comprado licencias de sistemas que procesan información de manera automatizada", muchos de Estados Unidos. Es la única mención que encontré, sin nombres ni montos ([DF, 19-jun-2025](https://www.df.cl/df-mas/coffee-break/ia-redes-sociales-y-peritos-externos-como-las-isapres-persiguen-las)).
- **Conclusión** [Inferencia]. La prueba de que pagan a terceros es más fuerte de lo que decía el informe. Pero compran trabajo de médicos, abogados e investigadores. Que comprarían una herramienta para elegir está por probar.

### El Estado también compra peritajes

Las Compin licitan peritajes, sobre todo psiquiátricos. La versión anterior del informe solo decía que no había encontrado licitaciones de detección de licencias; las de peritajes sí existen.

| Compin | Qué compró | Fuente |
| --- | --- | --- |
| Biobío, adjudicada el 9-jul-2026 | 570 peritajes psiquiátricos por $ 42.180.000: **$ 74.000 cada uno**. Cinco oferentes; ganó Cetep | [Licitación 2078-25-LE26](https://www.ganalicitaciones.cl/resultados/b2801498-9662708) |
| Magallanes, 2023 | Peritajes psiquiátricos a $ 86.000 | [Licitación 2099-9-LE23](https://www.todolicitaciones.cl/licitacion/2099-9-LE23/serv-peritajes-psiquiatricos-compin-xii-region) [Solo búsqueda] |
| Los Ríos, Maule y O'Higgins, 2026 | Peritajes; no abrí las fichas | [Solo búsqueda] |

## 5. Qué exige la regla

### Circular 3895 de la Suseso

Es de noviembre de 2025. La versión vigente es del 5-nov-2026 ([Suseso](https://www.suseso.gob.cl/622/w3-propertyvalue-833378.html); [copia local](<../../04 - Fuentes primarias/Suseso - Compendio licencias medicas Libro VI Titulo V gestion de riesgo - Circular 3895 - version 2026-11-05.txt>)). Rige para isapres y Compin.

| Qué | Qué dice | ¿Obliga? |
| --- | --- | --- |
| Análisis de datos | "deben emplear herramientas tecnológicas para el monitoreo continuo de sus operaciones, utilizando análisis de datos" (4.1) | Sí |
| Software especializado, modelos predictivos y cruces de bases de datos | "Estas actividades **pueden** incluir" (4.1) | No: es una opción |
| Revisión por un tercero | "podrán considerar la realización de revisiones internas y/o externas" (4.2) | No, pero lo permite |
| Investigar una alerta | 10 días hábiles, ampliables por otros 10 (4.4) | Sí |
| Avisar a la Suseso | 3 días hábiles desde que termina la investigación, más un consolidado mensual (5.4) | Sí |
| Informe anual de resultados | A más tardar el 31 de marzo del año siguiente (5.5) | Sí |
| Fases | Políticas y herramientas aprobadas al 30-jun-2026, gestión del riesgo al 30-sep, y controles funcionando al 31-dic, con cruces de datos e indicadores (7) | Sí |

**Dos lecturas** [Inferencia]. A favor: el informe anual y el monitoreo se repiten todos los años. También a favor: al 31-dic-2026 solo exige "Iniciar la integración" de las herramientas. En contra: el plazo para aprobarlas venció el 30-jun-2026, así que es probable que las isapres ya hayan elegido. No encontré noticias de cómo cumplió cada una.

### Otras reglas que pesan

- **El peritaje tiene peso ante la Compin.** Si la isapre rechaza con un peritaje, la Compin debe pedir otro o "argumentar las razones para arribar a una conclusión distinta" ([Compendio, Libro II, Título IV, n.° 3](https://www.suseso.cl/622/alt-propertyvalue-774963.pdf)). Eso explica por qué lo compran [Inferencia].
- **Rechazar sin justificación se sanciona.** Si un afiliado denuncia, la Suseso investiga al contralor médico. La multa la paga él, y la isapre "es responsable solidariamente" ([Compendio, Libro VI, Título II, n.° 3](https://www.suseso.cl/622/alt-propertyvalue-781729.pdf)).
- **Pagar tarde a un empleador público cuesta reajustes e intereses** ([Circular 3919, 5-ago-2026](https://www.suseso.gob.cl/612/articles-787061_archivo_01.pdf)). El 45,8 % de las licencias que resolvieron las isapres en 2025 era de trabajadores del sector público ([Suseso](https://www.suseso.gob.cl/607/articles-796254_archivo_01.pdf)).

### Reglas que pueden cambiar

- **Un solo procedimiento en la Compin.** Un proyecto de circular de la Suseso une la revisión obligatoria y el reclamo del trabajador en un solo expediente, desde el 4-ene-2027. Sigue en trámite: no está aprobado ([Suseso](https://www.suseso.gob.cl/612/articles-786077_archivo_01.pdf)).
- **Reforma de los subsidios.** Un proyecto de ley fija dos días sin pago para todos los trabajadores, públicos y privados. El 16-dic-2026 seguía en audiencias en la Comisión de Salud del Senado ([Soy de Osorno](https://soydeosorno.cl/2026/12/16/comision-de-salud-aprueba-proyecto-que-aumenta-a-185-mil-millones-el-fondo-de-la-ley-ricarte-soto/)). Si baja la cantidad de licencias, baja el mercado [Inferencia].

## 6. Límites legales, de datos y de reputación

- **Una máquina no puede decidir sola.** Desde el 15-oct-2027, el titular tiene derecho "a no ser objeto de decisiones basadas en el tratamiento automatizado de sus datos personales, incluida la elaboración de perfiles", si le afectan de forma significativa. Hay excepciones, y aun en ellas la empresa debe proteger sus derechos ([Ley 21.719, art. 8 bis](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf)). Diseño: la herramienta sugiere y explica; decide y firma el contralor [Inferencia].
- **Son datos sensibles.** Una licencia trae diagnóstico, médico y empleador. Hacen falta un contrato de encargo de datos (art. 15 bis) y, desde octubre de 2027, probablemente una evaluación de impacto previa (art. 15 ter) (misma ley) [Inferencia]. El detalle de esos artículos está en el archivo del [Proyecto 1](<../Proyecto 1 - Auditoria de cuentas/Proyecto 1 - Auditoria de cuentas - informacion critica.md>).
- **Que otros lo hagan no prueba que se pueda.** Las isapres ya entregan casos a peritos externos. Analizar en bloque todas sus licencias es otra cosa, y lo tiene que ver un abogado.
- **Conflicto de interés** [Inferencia]. La Compin revisa los rechazos de las isapres. Venderles a las dos a la vez es delicado.
- **Reputación.** ALTO Inmune muestra el riesgo: en 2016, su contrato con el Consejo de Defensa del Estado, por $ 18 millones, terminó en conflicto con los funcionarios por sus datos personales ([CIPER](https://www.ciperchile.cl/2016/04/15/el-contrato-que-enfrenta-a-los-funcionarios-del-cde-con-su-presidente)).
- **A quién le puede hacer daño.** Un modelo que rechaza de más deja sin ingresos a una persona enferma, y cerca de la mitad de las licencias de salud mental de las isapres parte rechazada. Propuesta: medir el servicio por los rechazos que la Compin ratifica y por las licencias autorizadas sin demora, nunca por la cantidad de rechazos, y escribirlo en el contrato.

## 7. Competencia y sustitutos

| Actor | Qué hace | Fuente |
| --- | --- | --- |
| ALTO Inmune | "una de las más grandes entidades que persigue estas ilegalidades y que varias isapres tienen contratada". Su sitio, en cambio, les habla a empleadores: bajar el ausentismo | [DF, 19-jun-2025](https://www.df.cl/df-mas/coffee-break/ia-redes-sociales-y-peritos-externos-como-las-isapres-persiguen-las); [ALTO Inmune](https://altoinmune.cl/) |
| TrustDoc | Audita licencias caso a caso o "lote masivo", hace peritajes y detecta "patrones anómalos en historiales". Cotiza por proyecto. Es el competidor más parecido a esta idea | [TrustDoc](https://www.trustdoc.cl/) |
| Cetep y otros centros de peritaje | Venden la evaluación médica. Cetep ganó la licitación del Biobío entre cinco oferentes | [Licitación 2078-25-LE26](https://www.ganalicitaciones.cl/resultados/b2801498-9662708) |
| Software extranjero | Lo han comprado "las isapres", sin nombres | [DF, 19-jun-2025](https://www.df.cl/df-mas/coffee-break/ia-redes-sociales-y-peritos-externos-como-las-isapres-persiguen-las) |
| Apiux | Publica un caso de IA generativa para licencias en una isapre "líder" | [Apiux](https://api-ux.com/caso-de-exito/caso-exito-salud-automatizacion-licencias-ia/) [Solo búsqueda] |
| Equipos propios | Banmédica y Vida Tres tienen un comité desde 2020; Colmena, su sistema "FADE" | [Emol](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html); [DF](https://www.df.cl/empresas/salud/los-ajustes-de-las-isapres-para-contener-costos-mas-fiscalizacion-de) |
| VigIA, de la Suseso | IA hecha con la Universidad de Chile en 19 meses y pagada por Hacienda. Busca redes de médicos, empleadores y trabajadores. En 2026 permitió iniciar más de 200 investigaciones | [Radio Universidad de Chile, 28-sep-2026](https://radio.uchile.cl/2026/09/28/suseso-lanza-vigia-plataforma-desarrollada-con-la-u-de-chile-para-fiscalizar-licencias-medicas/); [Suseso, 21-ago-2026](https://www.suseso.gob.cl/605/w3-article-788234.html) |

**Qué significa VigIA** [Inferencia]. El Estado ya persigue gratis a los grandes emisores fraudulentos. Una herramienta nueva que detecte lo mismo llega tarde. Lo que VigIA no hace es ayudar a una isapre a decidir una licencia concreta en tres días.

**Dónde podría haber espacio** [Inferencia]. En la elección: qué autorizar, qué peritar y con qué expediente. TrustDoc es quien está más cerca, y no sé si ya lo ofrece: es la primera pregunta para las isapres.

## 8. Precio y tamaño

**Hay un precio de referencia por primera vez:** $ 74.000 por peritaje psiquiátrico, lo que pagó la Compin del Biobío en 2026. No sé cuánto paga una isapre. ALTO Inmune y TrustDoc no publican tarifas.

**Techo de los peritajes** [Supuesto]. Unas 239 mil licencias rechazadas al año, por el 30 % que pasa por peritaje en Nueva Masvida, por $ 74.000, dan unos $ 5.300 millones al año: **US$ 5,6 millones** a $ 950 por dólar. Con un 10 %, US$ 0,56 millones. Tres cuidados:

- es una sola isapre proyectada a todas;
- casi todo ese monto es trabajo de médicos, no software: una herramienta para elegir se quedaría con una parte;
- con menos licencias cada año, el techo baja.

**Modelos de cobro a probar (hipótesis):**

| Modelo | A favor | En contra |
| --- | --- | --- |
| Diagnóstico pagado de licencias ya resueltas | Precio cerrado y poco riesgo para la isapre. Muestra cuántos rechazos no se sostuvieron y qué señal lo anticipaba | Se vende una vez |
| Mensualidad por licencias analizadas | Ingreso predecible | Baja si bajan las licencias |
| Por peritaje bien elegido | Se mide contra una línea base | Exige acordar cómo se mide |
| Por rechazo o por ahorro en subsidios | Fácil de explicar | **Descartado:** premia rechazar, y es el peor titular posible |

**Capital de trabajo.** Medio: pocas ventas, grandes y lentas [Inferencia]. Con diez compradores, el negocio depende de ganar dos o tres contratos.

## 9. Alternativa vecina: recuperar subsidios para empleadores públicos

Apareció al investigar este proyecto. Ya se midió con las mismas seis preguntas y **entró al ranking como alternativa 5, en tercer lugar**. El detalle está en su [investigación](<../../03 - Verificaciones e investigaciones/Investigacion - recuperacion de subsidios para empleadores publicos - 2026-12-21.md>).

**El problema.** Cuando un funcionario público toma licencia, su empleador le sigue pagando el sueldo. Después debe cobrarle el subsidio a la isapre, a la Compin o a la caja de compensación. Muchos no lo reciben completo.

- **A favor.** Tiene mejor prueba de pago que este proyecto: municipios que licitan el servicio y pagan entre 15 % y 18 % de lo recuperado ([Vallenar](http://transparencia.vallenar.cl/dmdocuments/Auditorias/INFORME%20FINAL%20347-19%20MUNICIPALIDAD%20DE%20VALLENAR%20AUDITOR%C3%8DA%20AL%20PROCESO%20DE%20RECUPERACI%C3%93N%20DE%20REEMBOLSOS%20DE%20LICENCIAS%20M%C3%89DICAS%20-%20JULIO%202019.pdf); [Castro](https://www.biobiochile.cl/noticias/nacional/region-de-los-lagos/2026/06/25/contraloria-detecta-irregularidades-en-1-800-millones-en-licencias-medicas-en-corporacion-de-castro.shtml)). Los compradores posibles son 398.
- **En contra.** Gana quien cobra menos. Lo antiguo casi no se recupera: en dos corporaciones se resolvió el 9,98 % y el 5,61 % de lo pendiente en cinco años, según el propio prestador ([Suseso](https://www.suseso.cl/612/w3-article-762361.html)). Y un proyecto de ley haría que las isapres pongan la plata a disposición sin que nadie la pida ([boletín 17.678-11](https://www.doe.cl/alerta/10072025/202507103001)).
- **Tamaño** [Supuesto]. Entre US$ 0,6 y 5 millones al año. La deuda es real: la Subsecretaría de Salud Pública debía $ 29.930 millones a municipalidades al cierre de 2025 ([The Latinos Times](https://thetimeslatino.com/noticias/condena-medicos-fraude-licencias-fonasa/)). Pero buena parte está trabada en la Compin, y eso no lo resuelve un servicio de datos ([revisión de auditorías](<../../03 - Verificaciones e investigaciones/Investigacion - auditorias municipales de licencias medicas - 2026-12-21.md>)).
- **Conflicto con este proyecto.** Ahí la isapre es quien debe. No se pueden hacer los dos con los mismos clientes.

## 10. Equipo mínimo

Esta sección es inferencia.

- Un médico con experiencia en contraloría de licencias, idealmente ex contralor de una isapre o ex Compin. Sin esa persona no hay proyecto.
- Una persona de datos, para el modelo que elige y para el informe anual.
- Un abogado en datos personales y seguridad social, antes del primer archivo.

## 11. Preguntas abiertas y cómo cerrarlas

| Pregunta | Por qué importa | Cómo cerrarla |
| --- | --- | --- |
| ¿Cuántos peritajes pide cada isapre al año, a quién y a qué precio? | Define el tamaño. Hoy sale de una sola isapre y de un precio del Estado | Entrevistas con contraloría médica |
| ¿Cómo eligen hoy qué va a peritaje? | Si ya lo hace un software o un equipo propio, no hay espacio | Entrevistas |
| ¿Cuánto les cuesta un rechazo que se da vuelta, sin contar el subsidio? | Es el ahorro real de elegir mejor | Entrevistas; pedir horas y costo del trámite |
| ¿Qué hicieron para cumplir la Circular 3895 y qué les falta? | Los plazos vencen el 31-dic-2026 | Entrevistas; informe anual de marzo de 2027, si es público |
| ¿TrustDoc o ALTO Inmune ya ofrecen elegir qué peritar? | Separa un espacio libre de uno ocupado | Preguntar a las isapres que los contratan |
| ¿Puede un tercero analizar en bloque las licencias de una isapre? | Define si el servicio es posible | Informe de un abogado |
| ¿Seguirá bajando el gasto? | Si baja otro 20 %, nadie tendrá apuro | Estadísticas mensuales de la Suseso; avance de la reforma |

## 12. La prueba

El orden y los umbrales están en el informe, en "Cómo probarlas en seis semanas". Las semanas 1 y 2 son las de este proyecto: conversar con 4 o 5 isapres, en contraloría médica, y seguir solo si al menos 2 dicen que lo que tienen no les basta.

**Señales para abandonarlo** [Supuesto]:

- las isapres dicen que el problema ya bajó lo suficiente;
- nadie da un monto para el costo de un rechazo que se da vuelta;
- piden rechazar más, no elegir mejor.

**Si pasa,** la propuesta escrita es un diagnóstico pagado de licencias ya resueltas: cuáles se rechazaron y no se sostuvieron, y qué señal lo anticipaba. Antes del primer archivo, contrato de encargo de datos.

## 13. Fuentes

**Primarias**

- [Suseso: Compendio, Libro VI, Título V (Circular 3895)](https://www.suseso.gob.cl/622/w3-propertyvalue-833378.html)
- [Suseso: estadísticas de licencias médicas electrónicas, 2025 y enero a octubre de 2026](https://www.suseso.gob.cl/607/articles-796254_archivo_01.pdf)
- [Suseso: proyección de licencias y gasto en subsidios para 2026](https://www.suseso.cl/607/articles-775444_archivo_01.pdf)
- [Suseso: Compendio, Libro II, Título IV, n.° 3, resoluciones de la Compin](https://www.suseso.cl/622/alt-propertyvalue-774963.pdf)
- [Suseso: Compendio, Libro VI, Título II, n.° 3, contralor médico](https://www.suseso.cl/622/alt-propertyvalue-781729.pdf)
- [Suseso: Circular 3919, reembolso a empleadores públicos](https://www.suseso.gob.cl/612/articles-787061_archivo_01.pdf)
- [Suseso: proyecto de circular sobre revisión de la Compin y reclamos, en trámite](https://www.suseso.gob.cl/612/articles-786077_archivo_01.pdf)
- [Suseso, 21-ago-2026: VigIA](https://www.suseso.gob.cl/605/w3-article-788234.html)
- [Superintendencia de Salud: licencias tramitadas por las isapres en 2024](https://www.superdesalud.gob.cl/app/uploads/2026/03/i-informe-de-lm-tramitadas-sistema-isapre.pdf)
- [Superintendencia de Salud: gasto en subsidios de las isapres en 2024](https://www.superdesalud.gob.cl/app/uploads/2026/03/ii-informe-del-gasto-sil-sistema-isapre.pdf)
- [Superintendencia de Salud: ICSA 2025, costos de las isapres](https://www.superdesalud.gob.cl/app/uploads/2026/03/1-resultados_icsa_2025.pdf)
- Superintendencia de Salud: [cartera de isapres, 27-ene-2026](https://www.superdesalud.gob.cl/noticias/2026/01/sistema-isapre-registra-25-millones-de-beneficiarios-a-septiembre-de-2025/) y [resultados del primer semestre, 26-nov-2026](https://www.superdesalud.gob.cl/noticias/2026/11/superintendencia-de-salud-informa-que-el-sistema-isapre-registro-un-resultado-de-32-794-millones-entre-enero-y-junio-de-2026/)
- [Ley 21.719, de protección de datos personales (Diario Oficial, 13-dic-2024)](https://www.diariooficial.interior.gob.cl/publicaciones/2024/12/13/44023/01/2583630.pdf)

**Secundarias**

- [Emol, 4-jun-2025: qué hace cada isapre con las licencias](https://www.emol.com/noticias/Economia/2025/06/04/1168298/licencias-medicas-isapres.html)
- DF: [peritos externos y software, 19-jun-2025](https://www.df.cl/df-mas/coffee-break/ia-redes-sociales-y-peritos-externos-como-las-isapres-persiguen-las) y [planes de costos de las isapres](https://www.df.cl/empresas/salud/los-ajustes-de-las-isapres-para-contener-costos-mas-fiscalizacion-de)
- [El Dínamo, 26-nov-2026: gasto en licencias del primer semestre](https://www.eldinamo.cl/economia/2026/11/26/isapres-anotan-ganancias-por-28-735-millones-este-es-el-factor-que-explica-el-repunte-de-la-industria/)
- [Universidad de Chile: tesis sobre TrustDoc](https://repositorio.uchile.cl/handle/2250/198095) (solo el resumen)
- [Licitación 2078-25-LE26: peritajes para la Compin del Biobío](https://www.ganalicitaciones.cl/resultados/b2801498-9662708)
- [TrustDoc](https://www.trustdoc.cl/) y [ALTO Inmune](https://altoinmune.cl/)
- [CIPER, 15-abr-2016: el contrato de Inmune con el CDE](https://www.ciperchile.cl/2016/04/15/el-contrato-que-enfrenta-a-los-funcionarios-del-cde-con-su-presidente)
- [Radio Universidad de Chile, 28-sep-2026: VigIA](https://radio.uchile.cl/2026/09/28/suseso-lanza-vigia-plataforma-desarrollada-con-la-u-de-chile-para-fiscalizar-licencias-medicas/)
- [Soy de Osorno, 16-dic-2026: reforma de los subsidios](https://soydeosorno.cl/2026/12/16/comision-de-salud-aprueba-proyecto-que-aumenta-a-185-mil-millones-el-fondo-de-la-ley-ricarte-soto/)
- Empleadores públicos: [Contraloría, Vallenar](http://transparencia.vallenar.cl/dmdocuments/Auditorias/INFORME%20FINAL%20347-19%20MUNICIPALIDAD%20DE%20VALLENAR%20AUDITOR%C3%8DA%20AL%20PROCESO%20DE%20RECUPERACI%C3%93N%20DE%20REEMBOLSOS%20DE%20LICENCIAS%20M%C3%89DICAS%20-%20JULIO%202019.pdf), [BioBio, Castro](https://www.biobiochile.cl/noticias/nacional/region-de-los-lagos/2026/06/25/contraloria-detecta-irregularidades-en-1-800-millones-en-licencias-medicas-en-corporacion-de-castro.shtml), [dictamen de la Suseso](https://www.suseso.cl/612/w3-article-762361.html) y [boletín 17.678-11](https://www.doe.cl/alerta/10072025/202507103001). El resto está en la investigación de la alternativa 5

**Solo búsqueda**

- [Licitación 2099-9-LE23: peritajes para la Compin de Magallanes](https://www.todolicitaciones.cl/licitacion/2099-9-LE23/serv-peritajes-psiquiatricos-compin-xii-region)
- [Apiux: IA para licencias en una isapre](https://api-ux.com/caso-de-exito/caso-exito-salud-automatizacion-licencias-ia/); el sitio rechazó la lectura (error 403)
