# Investigación: pagadores vecinos y una pista nueva en licencias médicas

> **Nota posterior.** La [revisión crítica](<Revision critica del proyecto - 2026-12-21.md>) corrige dos puntos de este archivo: varias isapres sí le pagan a terceros por controlar licencias, así que la pista es hoy la alternativa 4 del informe, y la Norma 267 no es una exigencia nueva. Lo más reciente sobre licencias está en la [información crítica del proyecto 4](<../02 - Proyectos/Proyecto 4 - Licencias medicas/Proyecto 4 - Licencias medicas - informacion critica.md>). El resto queda como se escribió.

21 de diciembre de 2026. Sigue a la [sección 5 de la verificación del segundo documento externo](<Verificacion - diagnostico OCDE y cinco espacios - 2026-12-21.md>), que dejó dos preguntas abiertas:

- ¿quién ganó la licitación de Fonasa de 2021?
- ¿pagan las aseguradoras de seguros complementarios por revisar las cuentas de las clínicas?

El usuario pidió además buscar oportunidades nuevas. Todo se evalúa con el criterio del [informe](<../01 - Informe - Tres alternativas para emprender en salud - 2026-12-21.md>): un comprador que ya paga, plata medida y una regla que se endurece ahora.

Marcas, iguales a las del informe:

- [Solo búsqueda]: dato visto en resultados de búsqueda, sin abrir la página.
- [Inferencia]: conclusión propia.

## Veredicto corto

- **Fonasa no es comprador.**
  - Su licitación de 2021 para un modelo de ciencia de datos quedó desierta. Tenía $ 30 millones para 6 meses.
  - En 2026 detectó un fraude de cerca de $ 8 mil millones con sus propios datos.
  - Deja de contar como comprador vecino de la alternativa 1.
- **Las aseguradoras complementarias revisan la misma cuenta, pero no encontré que paguen a terceros.**
  - La cuenta de la clínica pasa primero por la isapre y después por la aseguradora.
  - Ese trámite toma entre 45 días y 6 meses.
  - Es un argumento de venta para la alternativa 1, no un comprador nuevo.
- **Pista nueva: control de licencias médicas para isapres.** Es lo más serio que apareció, y queda fuera del ranking hasta validar que alguien pague.
  - A favor: una circular de la Suseso obliga a las isapres y a las Compin a gestionar el riesgo de licencias improcedentes. Entre las actividades que deben considerar está el "software especializado, basado en ciencia de datos". En 2024, las isapres pagaron $ 915.044 millones en subsidios de su cargo.
  - En contra: son 10 isapres, Empresas Banmédica tiene su propio plan desde 2020, el plazo para tener los controles funcionando vence el 31-dic-2026 y no encontré a ninguna isapre pagándole a un tercero.
- **El ranking no cambia.** La alternativa 1 sigue primera. Pierde a Fonasa como comprador vecino posible y conserva uno: la codificación GRD.

## 1. La licitación de Fonasa de 2021

Ficha de Mercado Público ([591-41-LE21](https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=591-41-LE21)), leída el 21-dic-2026 con la herramienta de lectura web. La descarga directa devolvió error 403, así que no hay copia local.

| Campo | Valor |
| --- | --- |
| Nombre | "LP - Modelo Ciencia Datos Prestadores Fonasa MLE" |
| Objetivo | "Detectar comportamiento atípico en los prestadores en convenio Rol MLE", con un sistema automatizado que priorice las fiscalizaciones |
| Estado | "Desierta (o art. 3 ó 9 Ley 19.886)" |
| Monto estimado | 30.000.000. Ese campo no indica la moneda, pero calza con pesos: la licitación es del tipo de 100 a 1.000 UTM [Inferencia] |
| Duración | 6 meses |
| Fechas | Publicada el 21-oct-2021, cierre de ofertas el 8-nov-2021 y fecha de adjudicación registrada el 17-nov-2021 |

La ficha no muestra proveedor ganador ni monto adjudicado.

**El fraude de 2026.** Según T13, Fonasa se querelló por fraude de subvenciones contra cinco laboratorios. La investigación abarca más de 330 mil bonos de Libre Elección, por "casi los $8 mil millones". Lo detectó porque "los exámenes diagnósticos estaban aumentando al doble de velocidad que las consultas médicas" ([T13, 9-sep-2026](https://www.t13.cl/noticia/nacional/un-examen-fertilidad-mujer-76-anos-forma-se-descubrio-fraude-fonasa-por-8-mil-m-9-9-2026)). La nota no dice qué herramienta usó Fonasa ni menciona a terceros.

**Qué significa** [Inferencia]:

- Fonasa no compró el modelo en 2021 y hoy detecta anomalías con sus propios datos. No es un comprador para una empresa nueva.
- Para la alternativa 1 refuerza el "por qué ahora": Fonasa vigila los cobros de Libre Elección, y desde el 21-dic-2026 la Norma 267 exige respaldo para cada cobro.

## 2. Aseguradoras de seguros complementarios

**Cómo llega la cuenta.** La ficha de "Ventanilla Única" de EuroAmerica describe el circuito de una hospitalización ([EuroAmerica](https://www.euroamerica.cl/PDF/ficha-ventanilla-unica-ea.pdf); [copia local](<../04 - Fuentes primarias/EuroAmerica - Ventanilla Unica reembolso hospitalario.txt>)):

1. La clínica "emite la pre-factura y envia a Isapre".
2. Primera capa: la "Isapre revisa la pre- factura y emite los Bonos correspondientes".
3. Segunda capa: la "Clínica envía la cuenta a EuroAmerica para que opere el Seguro Salud Complementario".
4. EuroAmerica emite la liquidación, la clínica le factura y EuroAmerica paga. Al final, el paciente paga el copago.

Según la misma ficha, el "Tiempo del Proceso dependerá de cada Clínica variando entre 45 días a 6 meses aproximadamente". La ficha nombra 17 clínicas en convenio, entre ellas Alemana, Dávila, Indisa, Santa María, UC Christus y RedSalud.

**¿Pagan a terceros por revisar la cuenta?** No lo encontré. Cuatro búsquedas sobre auditoría de cuentas, fraude y reembolsos en seguros complementarios no dieron con proveedores, contratos ni avisos. Lo más cercano:

- La Asociación de Aseguradores dijo en una presentación de 2025 que sin información adecuada disminuye la detección de fraude, y que la falta de una habilitación legal expresa le genera incertidumbre jurídica para prevenirlo ([Minsegpres](https://www.minsegpres.gob.cl/wp-content/uploads/2025/12/PPT-AACH.pdf)) [Solo búsqueda: el PDF rechazó la lectura con error 403].
- Chubb informó que su siniestralidad de 2025 subió 7,04 puntos, sobre todo por los siniestros de salud ([Chubb](https://www.chubb.com/content/dam/chubb-sites/chubb-com/cl-es/pdf-cl/analisisrazonado2025vida.pdf)) [Solo búsqueda].

**Qué significa** [Inferencia]: la cuenta de una clínica pasa por dos revisores, y su cobro completo puede tardar hasta 6 meses. Es un argumento para la alternativa 1, porque una cuenta bien armada sirve en las dos capas, pero no es un comprador nuevo. Se reabre si en las entrevistas una aseguradora dice que paga, o pagaría, por revisar cuentas.

## 3. Pista nueva: control de licencias médicas para isapres

### La regla

- **Ley 21.746, de mayo de 2025.** Modifica la Ley 20.585 ([LexLatin, 30-may-2025](https://lexlatin.com/noticias/ley-otorgamiento-uso-licencias-medicas-chile)):
  - exige que quien emite una licencia esté inscrito en el Registro Nacional de Prestadores Individuales;
  - la licencia pasa a formato electrónico, "con mayores controles";
  - la Compin puede pedir informes complementarios o la ficha;
  - emitir licencias falsas tiene penas de 541 días a 5 años de presidio.
- **Circular de la Suseso de noviembre de 2025.** Isapres y Compin "podrán acreditar el incumplimiento de reposo a través de otras fuentes de información", como el SII o la PDI. También pueden usar publicaciones en redes sociales como antecedente ([BioBio, 6-nov-2025](https://www.biobiochile.cl/noticias/economia/tu-bolsillo/2025/11/06/nueva-norma-podran-pedir-datos-a-sii-pdi-y-fotos-en-redes-sociales-para-corroborar-licencias-medicas.shtml)).
- **Circular 3895 de la Suseso, del 13-nov-2025.** Es lo más importante. Agregó al Compendio de licencias médicas un título sobre "gestión de riesgo de obtención improcedente de beneficios". La modificó la Circular 3935, del 5-nov-2026 ([Suseso, Libro VI, Título V](https://www.suseso.gob.cl/622/w3-propertyvalue-833378.html); [copia local](<../04 - Fuentes primarias/Suseso - Compendio licencias medicas Libro VI Titulo V gestion de riesgo - Circular 3895 - version 2026-11-05.txt>)). La versión vigente dice:
  - Obliga a las Compin, a través de las Seremi de Salud, y a las isapres. No nombra a las cajas de compensación ni a las mutualidades.
  - Deben "emplear herramientas tecnológicas para el monitoreo continuo de sus operaciones, utilizando análisis de datos".
  - Entre las actividades que "al menos, deben ser consideradas" están la "Implementación de software especializado, basado en ciencia de datos", el análisis predictivo y los cruces de bases de datos.
  - Deben hacer "Ajuste y mejora continua de los algoritmos utilizados para la detección".
  - Mientras investigan, "podrán rechazar la licencia médica como medida preventiva" y suspender el pago del subsidio.
  - Plazos, en tres fases:
    - al 30-jun-2026, diagnóstico, políticas y herramientas;
    - al 30-sep-2026, gestión de riesgo integrada al trámite de licencias;
    - al 31-dic-2026, todos los controles funcionando. En esa misma fase recién deben "Iniciar la integración de las herramientas tecnológicas adecuadas".
  - Deben enviar un informe anual a la Suseso "a más tardar el 31 de marzo del año siguiente". El primero vencería el 31-mar-2027 [Inferencia].
- **La Suseso fiscaliza por su cuenta** ([Suseso, 24-feb-2026](https://www.suseso.gob.cl/605/w3-article-774794.html)):
  - en 2025 abrió 2.324 investigaciones y aplicó 557 multas;
  - entre 2025 y enero de 2026 fiscalizó 131.496 licencias;
  - en 2025 se emitieron "más de un millón de licencias médicas menos que en 2024". Entre las causas, la Suseso menciona los "cruces masivos de información" con otras bases de datos.

### La plata

- **Gasto de las isapres.** En 2024 pagaron $ 1.153.431 millones en subsidios por incapacidad laboral. De eso, $ 915.044 millones fueron de su cargo; las licencias maternales y por enfermedad grave del hijo las paga el Fisco ([Superintendencia de Salud, septiembre de 2025](https://www.superdesalud.gob.cl/app/uploads/2026/03/ii-informe-del-gasto-sil-sistema-isapre.pdf); [copia local](<../04 - Fuentes primarias/Superintendencia - Analisis gasto SIL sistema Isapre 2024 - 2025-09.txt>)).
- **Más de la mitad viene de licencias reclamadas.** El 51,8 % del gasto de cargo de las isapres correspondió a licencias "Reclamadas tanto a la COMPIN como a las propias Isapres y que han sido falladas en favor del afiliado". En 2014 era el 32,2 % (misma fuente). Es decir, más de la mitad de lo que pagan viene de licencias que primero rechazaron o redujeron [Inferencia sobre la lectura].
- **Lo que estima Empresas Banmédica.** Calcula un perjuicio "superior a los $52 mil millones" entre 2021 y marzo de 2025 por licencias presuntamente fraudulentas, y denunció a más de 700 médicos. Aplica un plan desde 2020, con un "Comité de Contención del Fraude en Licencias Médicas" ([Pauta, 2-jun-2025](https://www.pauta.cl/actualidad/2025/06/02/empresas-banmedica-denuncia-a-mas-de-700-medicos-por-eventual-emision-fraudulenta-de-licencias.html)). Las cifras son de la propia empresa, y la nota no menciona proveedores externos.

### Los compradores

- **Diez isapres:** siete abiertas y tres cerradas ([Superintendencia de Salud, 26-nov-2026](https://www.superdesalud.gob.cl/noticias/2026/11/superintendencia-de-salud-informa-que-el-sistema-isapre-registro-un-resultado-de-32-794-millones-entre-enero-y-junio-de-2026/)).
  - Colmena, Banmédica, Consalud y Cruz Blanca concentran el 78,2 % de los beneficiarios, a septiembre de 2025 ([Superintendencia de Salud, 27-ene-2026](https://www.superdesalud.gob.cl/noticias/2026/01/sistema-isapre-registra-25-millones-de-beneficiarios-a-septiembre-de-2025/)).
  - Copia local de ambas noticias en [04](<../04 - Fuentes primarias/Superintendencia - Noticias sistema Isapre 2026-01 y 2026-11.txt>).
- **Las Compin, a través de las Seremi de Salud.** Son un comprador público, y no encontré licitaciones de detección de licencias.

### Contra el criterio

| Condición | ¿La cumple? |
| --- | --- |
| Comprador que ya paga a un tercero | **No probado.** No encontré a ninguna isapre ni Compin que le pague a un tercero por detectar licencias improcedentes. Empresas Banmédica tiene su propio plan desde 2020. Un estudio sobre un sistema predictivo de contraloría médica hecho con Fonasa no se pudo leer, porque la página exige JavaScript ([Revista Chilena de Salud Pública](https://revistasaludpublica.uchile.cl/index.php/RCSP/article/view/61265)) [Solo búsqueda] |
| Plata medida | **Sí.** $ 915.044 millones de cargo de las isapres en 2024; más de la mitad, por licencias reclamadas y falladas a favor del afiliado |
| Regla que se endurece ahora | **Sí.** La Circular 3895, con fases durante 2026 y un informe anual cada marzo |

**En contra** [Inferencia]:

- **Pocos compradores.** Son diez isapres, y cuatro tienen el 78,2 % de los beneficiarios. Cada venta es grande, pero hay pocas.
- **La primera ola ya está pasando.** Los plazos vencen en 2026, así que las isapres ya decidieron si construir o comprar. Quedan la mejora continua, la integración de herramientas y los informes anuales.
- **Los grandes construyen.** Empresas Banmédica tiene su propio plan, y la Suseso hace sus propios cruces.
- **Riesgo legal y de reputación.**
  - La Suseso puede multar al contralor médico que rechaza o modifica una licencia sin justificación, y la isapre responde solidariamente ([Suseso](https://www.suseso.gob.cl/622/w3-propertyvalue-781729.html)) [Solo búsqueda].
  - Un modelo que rechaza de más perjudica a personas enfermas.
- **Datos sensibles.** Las licencias traen diagnósticos, y les aplican los mismos límites de la Ley 21.719 que a la alternativa 1.

**A favor** [Inferencia]:

- Es la única regla encontrada que pide ciencia de datos con todas sus letras, con fechas y con un informe anual que hay que llenar.
- La plata es grande y la mide la Superintendencia de Salud.
- El 51,8 % sugiere un producto distinto del obvio. No se trata de rechazar más licencias, sino de rechazar mejor, para no terminar pagando igual tras el reclamo.

### Veredicto y cómo probarla

No supera a la alternativa 1: le falta lo que la 1 sí tiene, un comprador que ya le paga a un tercero. Queda como pista abierta, fuera del ranking.

Si la validación muestra que al menos dos isapres compran a terceros, entraría probablemente segunda, delante de la acreditación. Tendría más plata y una regla más cercana, aunque con menos compradores [Inferencia].

La prueba es barata y no requiere código:

- **Entrevistas.** Hablar con las áreas de riesgo o de contraloría médica de las cuatro isapres grandes. Preguntar:
  - cómo cumplen la Circular 3895: con un equipo propio o con un proveedor;
  - si compraron software, a quién y por cuánto;
  - cuánto les cuestan las licencias reclamadas que terminan pagando;
  - si pagarían por bajar esa cifra.
- **Seguir** si al menos 2 de las 4 compraron o están comprando a terceros, o si aceptan un piloto pagado.
- **Descartar** si las cuatro lo resolvieron en casa.

## 4. Otras ideas revisadas

| Idea | Veredicto | Motivo |
| --- | --- | --- |
| Detección de cobros atípicos para Fonasa | Descartada | La única licitación encontrada quedó desierta, con $ 30 millones para 6 meses, y Fonasa detecta con sus propios datos (sección 1) |
| Revisión de cuentas para aseguradoras complementarias | Descartada por ahora | Reciben la cuenta como segunda capa, pero no encontré que paguen a terceros por revisarla (sección 2) |
| Coordinar la ventanilla única para las clínicas | No es nueva | Es cobranza de cuentas, el terreno de Finapsys y de la alternativa 1 [Inferencia] |
| Ayudar a trabajadores a reclamar licencias rechazadas | Descartada | El reclamo es gratuito y en línea ante la Compin y la Suseso ([ChileAtiende](https://www.chileatiende.gob.cl/fichas/682-apelar-contra-una-isapre-el-rechazo-o-la-reduccion-de-una-licencia-medica)) [Solo búsqueda]. No encontré servicios pagados, y el comprador sería una persona con poca disposición a pagar [Inferencia] |
| Tramitar reembolsos de seguros complementarios | Descartada | Ya existe una startup, Gokei ([Chocale, julio de 2025](https://chocale.cl/2025/07/gokei-plataforma-automatiza-los-reembolsos-de-isapres-y-seguros-complementarios/)), y aseguradoras como MetLife tienen su propia aplicación ([MetLife](https://w3.metlife.cl/content/dam/metlifecom/cl/pdfs/folletos-2023/02-story-paso-a-paso-reembolsos-ok-1b-2.pdf)) [Solo búsqueda] |

## 5. ¿Cambia el ranking?

No.

- La alternativa 1 sigue primera y pierde a Fonasa como comprador vecino posible. Le queda la codificación GRD, que tiende a hacerse en casa.
- El control de licencias médicas es la pista nueva más seria, pero no entra al ranking sin un comprador que pague.

## 6. Lo que no está verificado

- **Mercado Público.** La ficha se leyó con la herramienta de lectura web, pero la descarga directa devolvió error 403. No hay copia local.
- **Asociación de Aseguradores y Chubb.** Solo búsqueda: el sitio del Minsegpres rechazó la lectura (error 403).
- **Estudio del sistema predictivo con Fonasa.** La Revista Chilena de Salud Pública exige JavaScript. No sé quién lo hizo, cuándo, ni si se usa.
- **Cumplimiento de la Circular 3895.** No encontré noticias ni avisos sobre cómo la cumplieron las isapres, ni si alguna compró software.
- **Caída de licencias en 2025.** La Suseso dice "más de un millón" menos. Las cifras de 8,1 y 7,0 millones solo las vi en resultados de búsqueda.
- **Cifras declaradas.** Las de Empresas Banmédica son de la propia empresa.
- **Plazo de la ventanilla única.** Los 45 días a 6 meses vienen de un documento comercial de EuroAmerica.

## Fuentes

**Primarias, con copia local en [04 - Fuentes primarias/](<../04 - Fuentes primarias/README.md>)**

- [Suseso: Compendio de normas sobre licencias médicas, Libro VI, Título V (Circular 3895), versión vigente desde el 5-nov-2026](https://www.suseso.gob.cl/622/alt-propertyvalue-833378.pdf) y [su página](https://www.suseso.gob.cl/622/w3-propertyvalue-833378.html)
- [Superintendencia de Salud: análisis del gasto en subsidios por incapacidad laboral del sistema isapre, 2024 (septiembre de 2025)](https://www.superdesalud.gob.cl/app/uploads/2026/03/ii-informe-del-gasto-sil-sistema-isapre.pdf)
- [Superintendencia de Salud, 27-ene-2026: cartera del sistema isapre](https://www.superdesalud.gob.cl/noticias/2026/01/sistema-isapre-registra-25-millones-de-beneficiarios-a-septiembre-de-2025/) y [26-nov-2026: resultados del primer semestre de 2026](https://www.superdesalud.gob.cl/noticias/2026/11/superintendencia-de-salud-informa-que-el-sistema-isapre-registro-un-resultado-de-32-794-millones-entre-enero-y-junio-de-2026/)
- [EuroAmerica: ventanilla única de reembolso hospitalario](https://www.euroamerica.cl/PDF/ficha-ventanilla-unica-ea.pdf) (documento de la empresa)

**Leídas en la web, sin copia local**

- [Mercado Público: licitación 591-41-LE21](https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=591-41-LE21)
- [ChileCompra, 26-oct-2021: Fonasa licita un sistema de prevención de fraudes](https://www.chilecompra.gob.cl/2021/10/fonasa-licita-desarrollo-tecnologico-para-sistema-de-prevencion-de-fraudes/)
- [T13, 9-sep-2026: fraude a Fonasa por $ 8 mil millones](https://www.t13.cl/noticia/nacional/un-examen-fertilidad-mujer-76-anos-forma-se-descubrio-fraude-fonasa-por-8-mil-m-9-9-2026)
- [Suseso, 24-feb-2026: fiscalización de licencias en 2025](https://www.suseso.gob.cl/605/w3-article-774794.html)
- [LexLatin, 30-may-2025: Ley 21.746](https://lexlatin.com/noticias/ley-otorgamiento-uso-licencias-medicas-chile)
- [BioBio, 6-nov-2025: circular de la Suseso sobre datos del SII y la PDI](https://www.biobiochile.cl/noticias/economia/tu-bolsillo/2025/11/06/nueva-norma-podran-pedir-datos-a-sii-pdi-y-fotos-en-redes-sociales-para-corroborar-licencias-medicas.shtml)
- [Pauta, 2-jun-2025: Empresas Banmédica denuncia a más de 700 médicos](https://www.pauta.cl/actualidad/2025/06/02/empresas-banmedica-denuncia-a-mas-de-700-medicos-por-eventual-emision-fraudulenta-de-licencias.html)

**Solo búsqueda**

- [Asociación de Aseguradores: presentación de 2025 en el sitio del Minsegpres](https://www.minsegpres.gob.cl/wp-content/uploads/2025/12/PPT-AACH.pdf)
- [Chubb: análisis razonado 2025](https://www.chubb.com/content/dam/chubb-sites/chubb-com/cl-es/pdf-cl/analisisrazonado2025vida.pdf)
- [Suseso: sanciones al contralor médico de isapre](https://www.suseso.gob.cl/622/w3-propertyvalue-781729.html)
- [Revista Chilena de Salud Pública: sistema predictivo de contraloría médica](https://revistasaludpublica.uchile.cl/index.php/RCSP/article/view/61265)
- [ChileAtiende: reclamo contra una isapre por licencia rechazada](https://www.chileatiende.gob.cl/fichas/682-apelar-contra-una-isapre-el-rechazo-o-la-reduccion-de-una-licencia-medica)
- [Chocale: Gokei](https://chocale.cl/2025/07/gokei-plataforma-automatiza-los-reembolsos-de-isapres-y-seguros-complementarios/) y [MetLife: reembolsos en su aplicación](https://w3.metlife.cl/content/dam/metlifecom/cl/pdfs/folletos-2023/02-story-paso-a-paso-reembolsos-ok-1b-2.pdf)
