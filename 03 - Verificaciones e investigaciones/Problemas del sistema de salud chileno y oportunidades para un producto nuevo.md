# Problemas del sistema de salud chileno y oportunidades para un producto nuevo

14 dic 2026 · @Cristobal

## Resumen

No hay una oportunidad clara: hay dos candidatas que se validan en paralelo con el mismo comprador, las clínicas privadas con hospitalización. La primera es la cobranza de sus cuentas a todos los pagadores; es la menos mala, no una apuesta segura. La segunda es la seguridad de la ficha clínica.

La conciliación de bonos ambulatorios es la tercera, y solo si las entrevistas muestran pérdidas. Los hospitales públicos son el premio posterior, no la entrada.

Tres hechos verificados sostienen ese orden:

- **El cobro de las cuentas clínicas es lento y tiene cifra.** Clínicas de Chile estima que el Estado debía unos $ 476 mil millones a las clínicas en enero de 2026 por pacientes de Fonasa, 27 % más que un año antes.
- **Ya hay quien paga por resolverlo.** Finapsys declara más de 20 clientes y más de US$ 90 millones en cuentas procesadas al mes.
- **Los incidentes de ciberseguridad en salud se multiplicaron.** Pasaron de unos 20 en 2025 a casi 50 entre enero y mediados de octubre de 2026, con reporte obligatorio a la ANCI.

**La cobranza tiene tres límites.** El mercado es chico: hay 71 prestadores privados de atención cerrada acreditados. Finapsys ya vende ese producto y nombra como cliente a una clínica de 84 camas. Y cerca del 82 % de la deuda del Estado ya era exigible, un tramo donde el cobro depende del pagador y no de un software.

**Cómo entrar en cobranza.** Las soluciones de Brasil revisadas auditan la cuenta contra la ficha y el contrato antes de enviarla, con personas detrás, y cobran por resultado. El plan adopta ese camino: el prototipo es un servicio con software y el piloto cobra un cargo fijo más una parte variable, medida contra una línea base.

**La ficha única tiene fecha.** La nueva forma de constatarla en la acreditación rige desde el 16 de diciembre de 2026, según la Circular IP N°68. La decisión depende de diez entrevistas a clínicas: cuánto del atraso en cobrar es del pagador y cuánto de su propio proceso, y si ven la ficha única como un riesgo.

El orden es un juicio sobre hechos verificados. Ninguna fuente pública mide todavía cuánto le duele cada problema al comprador, y esa es la primera pregunta para las entrevistas.

Todas las cifras se comprobaron abriendo su fuente al 14 de diciembre de 2026. Los datos que no se pudieron comprobar están listados al final y no sostienen ninguna conclusión.

## Problemas del sistema

Los problemas con cifra verificada son de espera, de capacidad mal usada, de información que no circula y de dinero que tarda en llegar. Casi todos se miden en el sector público.

| Problema | Dato verificado | A quién le duele | Fuente |
| --- | --- | --- | --- |
| Lista de espera quirúrgica en alza | 485.564 registros no GES al 30 de septiembre de 2026, 16,29 % más que un año antes; mediana de 301 días, 37 más | Pacientes de Fonasa, hospitales y gobierno | [The Clinic](https://www.theclinic.cl/2026/12/08/listas-de-espera-bajan-tiempos-para-consultas-de-especialidad-pero-cirugias-acumuladas-han-aumentado-un-16-en-un-ano) |
| Consultas de especialidad en espera | 2.499.742 registros, 2,97 % menos que un año antes; mediana de 225 días | Pacientes de Fonasa y atención primaria | [The Clinic](https://www.theclinic.cl/2026/12/08/listas-de-espera-bajan-tiempos-para-consultas-de-especialidad-pero-cirugias-acumuladas-han-aumentado-un-16-en-un-ano) |
| Dificultad de acceso en el seguro público | 37,4 % de los afiliados a Fonasa declaró dificultades para obtener atención en la CASEN 2024, frente a 16,4 % en Isapres | Pacientes de Fonasa | [LyD](https://lyd.org/wp-content/uploads/2026/04/TP-1732-APP-SALUD.pdf) |
| Pabellones subutilizados | Cerca de 15 % sin habilitar y uso cercano a 60 % en los habilitados, con datos de 2017 a 2019 | Hospitales públicos | [IPSUSS, 2022](https://www.ipsuss.cl/ipsuss/site/docs/20221125/20221125010103/uso_pabellones_en_chile__2022__aguilar__velasco__ipsuss_.pdf) |
| Horas médicas perdidas | 19 % de inasistencia a consultas de especialidad, unos 1,4 millones al año, con datos de 2019 | Hospitales públicos | [CMM U. de Chile](https://dev.eventos.cmm.uchile.cl/fondefnsp/wp-content/uploads/sites/138/2022/07/Resumen-Ejecutivo-FONDEF-NSP_02_v29jun2022.pdf) |
| Compras tecnológicas fallidas | El Hospital de La Florida dio por perdidos $ 4.228 millones de una ficha propia. Contraloría halló 22.055 licencias compradas por $ 3.238 millones y menos de 50 en uso, en una auditoría de 2018 y 2019 | Hospitales y Minsal | [CIPER](https://www.ciperchile.cl/2026/03/06/hospital-de-la-florida-desecha-su-proyecto-de-ficha-clinica-digital-y-se-pierden-los-mas-de-4-200-millones-invertidos/), [El Desconcierto](https://eldesconcierto.cl/2021/02/05/otro-golpe-a-redes-asistenciales-contraloria-detecta-gastos-injustificados-metas-incumplidas-e-irregularidades-en-adquisiciones-en-plataforma-hospital-digital) |
| Información que no viaja entre prestadores | La Superintendencia indicaba en 2025 que el reglamento de interoperabilidad no estaba aprobado. El Minsal fija la interoperabilidad total como meta para 2030 | Pacientes y todos los prestadores | [Superintendencia de Salud](https://www.superdesalud.gob.cl/app/uploads/2025/12/monografia-ficha-clinica-2025-3.pdf), [Minsal](https://www.minsal.cl/minsal-inicia-nueva-etapa-de-transformacion-digital-con-siete-proyectos-estrategicos-para-modernizar-la-atencion-de-salud/) |
| Ciberataques | 566 incidentes significativos reportados a la ANCI entre enero y el 15 de octubre de 2026, frente a 213 en todo 2025. En salud, de unos 20 a casi 50 | Prestadores públicos y privados | [BioBio](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/de-pasillo/2026/11/07/ciberataques-a-servicios-esenciales-organismos-han-reportado-566-incidentes-significativos-en-2026.shtml) |
| Deuda de la red pública con proveedores | $ 260 mil millones a fines de septiembre de 2025 según el Minsal, 55 % con menos de 30 días. La asociación de proveedores Adimech reporta US$ 7,3 millones con más de 180 días de atraso | Proveedores del Estado | [BioBio](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/articulos/2025/11/13/mas-de-150-millones-de-dolares-la-deuda-del-minsal-con-los-proveedores-de-la-salud.shtml) |
| Deuda del Estado con las clínicas privadas | Unos $ 476 mil millones a enero de 2026 por pacientes de Fonasa, 27 % más que un año antes, según el gremio Clínicas de Chile. De ellos, $ 390 mil millones eran exigibles a Fonasa y Servicios de Salud. Los pagos superan los dos a tres meses esperados | Clínicas privadas | [La Tercera](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/) |
| Cobro en varios pasos en el sector privado | El cobro de bonos pasa por un portal de I-MED y, para Fonasa, por una factura enviada por correo. El fundador de Finapsys declara que una cuenta clínica puede tardar seis meses en cobrarse | Clínicas y centros médicos privados | [I-MED](https://ayuda.imed.cl/bono-electronico/cobranza/cobro-isapres-o-fonasa-monto-bonificacion), [DF](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas) |
| Migración al seguro público | Fonasa cubre a 17.132.611 personas (85,2 %) y las Isapres a 2.517.305 (12,5 %) a diciembre de 2025. El seguro complementario de Fonasa quedó desierto por segunda vez en mayo de 2026 | Prestadores privados e Isapres | [Superintendencia de Salud](https://www.superdesalud.gob.cl/app/uploads/2026/07/4-1-7_analisis-de-isapre-con-perspectiva-de-genero-2025_final-2.pdf), [Radio U. de Chile](https://radio.uchile.cl/2026/05/12/fonasa-declaro-desierta-la-segunda-licitacion-de-la-cobertura-complementaria/) |

Los datos de pabellones e inasistencia son anteriores a la pandemia y son los más recientes que se pudieron abrir. LyD es un centro de estudios que defiende la colaboración público-privada; de su informe se usan solo cifras de la CASEN y de Fonasa.

La deuda del Estado con las clínicas es una estimación del gremio Clínicas de Chile. En julio de 2025, el 65 % venía de la Ley de Urgencia y de rebases: urgencias de pacientes del sistema público, no derivaciones programadas ([La Tercera](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/), [Emol](https://www.emol.com/noticias/Economia/2023/08/28/1105464/deuda-fonasa-clinicas-privadas.html)). La Dirección de Presupuestos respondió entonces que los recursos para pagar la Ley de Urgencia estaban disponibles ([La Tercera](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/)).

**La respuesta del Estado es comprar atención a privados.** El Presupuesto 2027 sube 4,7 % el gasto en Salud y destina recursos a comprar atenciones a clínicas ([Pauta](https://www.pauta.cl/actualidad/2026/10/01/presupuesto-2027-kast-propone-alza-del-gasto-de-15-y-prioriza-empleo-seguridad-y-proteccion-social.html)). La alerta oncológica traspasó $ 154 mil millones para 33.702 pacientes ([Minsal](https://www.minsal.cl/alerta-oncologica-servicios-de-salud-reciben-formalmente-154-mil-millones-para-ejecutar-plan-de-atencion-a-33-mil-pacientes-con-espera-prolongada/)), con $ 89.673 millones destinados a prestaciones en la red privada ([The Clinic](https://www.theclinic.cl/2026/06/02/mas-de-la-mitad-de-los-154-mil-millones-que-gobierno-inyecto-a-fonasa-para-listas-de-espera-oncologicas-esta-destinado-al-sector-privado/)). Un convenio de Minsal, Fonasa y Caja Los Andes abrió 50 mil casos de consulta de especialidad a prestadores privados desde septiembre de 2026 ([Radio U. de Chile](https://radio.uchile.cl/2026/08/14/kast-firma-convenio-para-reducir-listas-de-espera-y-asegura-que-en-algun-momento-no-se-utilizaron-bien-los-recursos/)).

**Esa compra llega por programas y está concentrada.** La alerta oncológica fijó una meta de 90 días, sumó 24 prestadores a los 61 adjudicados en la licitación de 2024 y permite tratos directos ([The Clinic](https://www.theclinic.cl/2026/06/02/mas-de-la-mitad-de-los-154-mil-millones-que-gobierno-inyecto-a-fonasa-para-listas-de-espera-oncologicas-esta-destinado-al-sector-privado/)). El convenio de consultas usa la red de prestadores de Caja Los Andes ([Radio U. de Chile](https://radio.uchile.cl/2026/08/14/kast-firma-convenio-para-reducir-listas-de-espera-y-asegura-que-en-algun-momento-no-se-utilizaron-bien-los-recursos/)).

## Terreno ocupado

El núcleo del software de salud ya tiene dueño: la ficha clínica y las transacciones de bonos. El espacio para un producto nuevo está en los flujos que cruzan instituciones y que ninguna ficha resuelve sola.

| Capa | Quién la ocupa | Dato verificado | Efecto en un producto nuevo | Fuente |
| --- | --- | --- | --- | --- |
| Bonos electrónicos | I-MED | 100 % de los bonos electrónicos en salud privada y 98 % en salud pública en 2025, según la FNE. Desde el 1 de diciembre de 2026 no puede exigir exclusividad y sus clientes pueden salir con 90 días de aviso | Todo producto de cobranza depende de sus datos; la prensa sobre el acuerdo no menciona obligación de abrirlos | [Diario Estrategia](https://www.diarioestrategia.cl/texto-diario/mostrar/6118314/tdlc-aprueba-acuerdo-extrajudicial-suscrito-entre-fne-e-i-med-elimina-restricciones-competencia-e-incorpora-pago-us-4-millones-beneficio-fiscal), [DF](https://www.df.cl/empresas/salud/tdlc-aprueba-acuerdo-entre-la-fne-e-i-med-que-contempla-pago-de-us-4) |
| Ficha en atención primaria | Rayen Salud | Declara operar en 4 de cada 5 recintos, atender a más de 11 millones de personas y tener ISO 27001 | Carril cerrado; los datos de atención primaria pasan por Rayen | [TXS+](https://txsplus.com/2026/09/capacidades-tecnologicas-transacciones/) |
| Ficha hospitalaria | InterSystems | Al menos 34 contratos vigentes con recintos de salud | Contratos largos; el espacio está alrededor de la ficha | [CIPER](https://www.ciperchile.cl/2026/03/06/hospital-de-la-florida-desecha-su-proyecto-de-ficha-clinica-digital-y-se-pierden-los-mas-de-4-200-millones-invertidos/) |
| Software para consultas y centros | HealthAtom, AgendaPro, Avantyra | HealthAtom declara más de 26.000 sucursales en 25 países. AgendaPro tiene más de 22 mil comercios en 17 países, con 35 % del negocio en Chile. Avantyra ya incluye conciliación de bonos | Mercado ocupado; las funciones simples se agregan al software de gestión | [Ecosistema Startup](https://ecosistemastartup.com/healthatom-saas-chileno-de-salud-abre-sede-en-madrid/), [Ex-Ante](https://www.ex-ante.cl/?p=371281), [Avantyra](https://avantyra.cl/) |
| Cobranza de cuentas clínicas | Finapsys | Declara más de 20 clientes, entre ellos las clínicas más grandes y tres aseguradoras, y más de US$ 90 millones procesados al mes con 14 personas. Vende suscripción mensual con piloto gratis y sin integración. Gestiona cuentas de Isapres, seguros complementarios, Fonasa, convenios y derivaciones GES | Competidor directo del primer producto. Prueba que se paga por cobranza; ya nombra como cliente a una clínica de 84 camas | [DF](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas), [Finapsys](https://www.finapsys.cl/), [La Tercera](https://www.latercera.com/pulso/noticia/la-nueva-meds-triplicara-sus-medicos-en-casi-una-decada/UBMOJYMWDRD2DJMKEXJGA7BTFM/) |
| Operación hospitalaria | WiseMed, GesNova Salud | WiseMed redujo 34 % el tiempo de urgencia a hospitalización en un piloto de seis meses. GesNova pilotea gestión quirúrgica en tres hospitales de la Región de Valparaíso | Los hospitales sí prueban empresas nuevas, pero ya hay pilotos en curso | [DF](https://www.df.cl/df-lab/innovacion-y-startups/la-formula-de-la-exposta-central-para-bajar-un-34-los-tiempos-de-espera-de), [Meganoticias](https://www.meganoticias.cl/nacional/509886-implementan-inteligencia-artifical-reducir-lista-de-espera-quirurgica-salud-vina-del-mar-21-12-2025.html) |
| IA clínica | Telepatía | Llegó a Chile en 2026 con US$ 42 millones levantados | Difícil de vender como producto único | [Forbes Chile](https://forbes.cl/ia/2026-11-12/la-ia-de-salud-que-ha-evitado-300-mil-errores-medicos-aterriza-en-chile) |
| Plataformas del Estado | Minsal | Receta electrónica pública y gratuita desde el 10 de diciembre de 2025. Siete proyectos digitales en curso, entre ellos historia clínica compartida, gestión de listas de espera y portal ciudadano | Donde el Estado construye, el espacio privado se cierra | [Minsal, receta](https://www.minsal.cl/ministerio-de-salud-lanza-sistema-nacional-de-receta-electronica/), [Minsal, proyectos](https://www.minsal.cl/minsal-inicia-nueva-etapa-de-transformacion-digital-con-siete-proyectos-estrategicos-para-modernizar-la-atencion-de-salud/) |

## Sectores donde atacar, en orden

Los dos primeros sectores comparten comprador, las clínicas privadas con hospitalización, y se validan en paralelo. El orden aplica tres criterios: dinero o presión con cifra verificada, un comprador privado que decide sin licitación y un terreno que no cierran un incumbente ni el Estado. Es un juicio propio sobre los hechos de las dos secciones anteriores.

| Orden | Sector | Problema que se ataca | Evidencia verificada a favor | En contra o sin medir | Decisión |
| --- | --- | --- | --- | --- | --- |
| 1 | Clínicas privadas con hospitalización | Armar bien la cuenta antes de enviarla y cobrarla a todos los pagadores: Isapres, seguros, Fonasa y Servicios de Salud | El Estado debía unos $ 476 mil millones a las clínicas en enero de 2026, 27 % más en un año, con pagos más lentos que los dos a tres meses esperados. Una cuenta puede tardar seis meses en cobrarse, según el fundador de Finapsys. Finapsys declara más de 20 clientes | Hay 71 prestadores privados de atención cerrada acreditados. Finapsys ya vende este producto, sin integración y con piloto gratis, y nombra como cliente a una clínica de 84 camas. Cerca del 82 % de la deuda del Estado ya era exigible. No hay cifra vigente de la deuda de las Isapres | Validar primero, en paralelo con el 2 |
| 2 | Clínicas y centros privados acreditados | Seguridad de la ficha y evidencia para la acreditación | Incidentes de salud de unos 20 a casi 50 en un año. Reporte obligatorio a la ANCI desde marzo de 2025. Multas de hasta 40.000 UTM a operadores de importancia vital. 581 establecimientos privados acreditados. La nueva constatación de ficha única rige desde el 16 de diciembre de 2026 | Los registros de acceso los controla el proveedor de la ficha. La ley de datos se postergó a octubre de 2027. Solo 3 % de las consultas sobre ficha única vino de clínicas privadas con hospitalización: en ese comprador pesa más el riesgo de seguridad que la acreditación | Validar en paralelo con el 1 |
| 3 | Centros médicos con pacientes de Fonasa e Isapres | Conciliar bonos, liquidaciones y pagos | Más de 80 millones de prestaciones Fonasa en privados en 2024. El cobro exige un portal y una factura por correo. I-MED ya no puede exigir exclusividad | Fonasa paga el bono en 5 días hábiles. I-MED concentra de 98 a 100 % de los bonos. Avantyra ya incluye conciliación. El dolor no está medido | Tercero, solo si las entrevistas muestran pérdidas |
| 4 | Hospitales públicos y Servicios de Salud | Uso de camas y pabellones | Piloto de WiseMed con 34 % menos de espera por cama. La Compra Ágil permite compras de hasta 100 UTM | Deuda y atrasos con proveedores. Ya hay pilotos de otras empresas. El Minsal prepara su propio proyecto de listas de espera | Después, por pilotos |
| 5 | Atención primaria municipal | Ficha única para acreditar los centros de atención primaria | 59 % de las consultas a la Superintendencia sobre ficha única vino de atención abierta pública. La acreditación debe cubrir el 80 % de los centros de atención primaria al 1 de julio de 2028. En febrero de 2025 la tenía el 17 % de 615 CESFAM | Comprador público, con Compra Ágil de hasta 100 UTM por compra. Varios incumplimientos son de protocolo y no de sistemas. Rayen declara 4 de cada 5 recintos. Historia clínica compartida es un proyecto del Minsal | Explorar aparte; no como primer producto |
| 6 | Aseguradores y empleadores | Control de licencias médicas | 3,5 millones de licencias entre enero y julio de 2026, 16,4 % menos que un año antes | Sin evidencia de demanda. I-MED tiene cerca de 70 % de las licencias electrónicas privadas | Explorar |
| 7 | Consultas y profesionales independientes | Agenda, ficha y notas con IA | Ninguna cifra a favor | HealthAtom y AgendaPro ocupan el mercado. Telepatía llegó con US$ 42 millones | Descartar |

**Por qué este orden.** Ninguno de los dos primeros es una oportunidad clara. La cobranza va primera porque tiene el dolor mejor documentado, y la seguridad va con ella porque su obligación de reporte ya rige y el comprador es el mismo. Los bonos van terceros porque Fonasa los paga en 5 días hábiles.

**El Estado es un pagador más, no un sector aparte.** El seguimiento de pacientes derivados tiene el mismo comprador que la cobranza y entra como un módulo de ese producto. La compra pública a privados llega por programas y con pocos prestadores, así que no sostiene un producto propio.

**Límites de la cobranza.** Son tres. El universo son decenas de compradores: 71 prestadores privados de atención cerrada acreditados. Finapsys ya ofrece el producto y nombra entre sus clientes a Clínica MEDS, de 84 camas. Y la mayor parte de la deuda del Estado ya era exigible, un tramo que un software no acelera.

**La complejidad no mide el tamaño.** De esos 71, 60 son de alta complejidad, pero esa etiqueta es el estándar de acreditación: MEDS, con 84 camas, se presenta como clínica de alta complejidad. No se encontró un dato público que separe clínicas grandes y medianas.

**Qué cambiaría el orden.** La cobranza baja si las entrevistas sitúan el atraso en el pago del pagador, o si varias clínicas ya usan o cotizan Finapsys. La seguridad pasa a primera si las clínicas ven como riesgo la nueva constatación de ficha única, que rige desde el 16 de diciembre de 2026. Los bonos suben si los centros cuantifican pérdidas por bonos rechazados o sin cobrar.

Fuentes de esta tabla: [La Tercera, deuda](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/), [La Tercera, MEDS](https://www.latercera.com/pulso/noticia/la-nueva-meds-triplicara-sus-medicos-en-casi-una-decada/UBMOJYMWDRD2DJMKEXJGA7BTFM/), [DF](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas), [Finapsys](https://www.finapsys.cl/), [LyD](https://lyd.org/wp-content/uploads/2026/04/TP-1732-APP-SALUD.pdf), [I-MED](https://ayuda.imed.cl/bono-electronico/cobranza/cobro-isapres-o-fonasa-monto-bonificacion), [BioBio](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/de-pasillo/2026/11/07/ciberataques-a-servicios-esenciales-organismos-han-reportado-566-incidentes-significativos-en-2026.shtml), [ANCI](https://anci.gob.cl/noticias/obligacion-de-reportar/), [NetProvider](https://www.netprovider.com/post/ley-marco-de-ciberseguridad-en-chile), [boletín de acreditación](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf), [presentación sobre ficha única](https://www.superdesalud.gob.cl/app/uploads/2026/08/reg-1-1-sis.pdf), [ChileCompra](https://www.chilecompra.gob.cl/ley-compra-agil/) y [Suseso](https://www.suseso.gob.cl/605/w3-article-788544.html).

## Oportunidades de producto

Cada uno de los tres primeros sectores admite un primer producto acotado, que trabaja sobre los sistemas existentes y no reemplaza la ficha. Las descripciones de producto son propuestas; los datos que las respaldan están verificados.

### 1. Cobranza de cuentas clínicas con todos los pagadores

Un servicio con software que revisa cada cuenta contra la ficha y el convenio antes de enviarla al pagador, y después sigue su cobro. El pagador puede ser Isapre, seguro complementario, Fonasa o Servicio de Salud. La auditoría solo acorta la parte del plazo que depende de la clínica.

1. Auditoría previa al envío: cruzar la cuenta con la ficha y el convenio para detectar prestaciones no cobradas, mal codificadas o sin respaldo. La consulta a la ficha la hace el personal de la clínica.
2. Revisión de los casos dudosos por una persona con oficio en auditoría de cuentas.
3. Seguimiento de cada cuenta por pagador: prefactura, validación, factura y pago, con su antigüedad.
4. Alertas de cuentas detenidas u objetadas, con su monto.
5. Módulo de pacientes derivados por el Estado: casos por programa, con su atención y su cobro.

**Respaldo verificado**

- Clínicas de Chile estima que el Estado debía unos $ 476 mil millones a las clínicas en enero de 2026 por pacientes de Fonasa, 27 % más que un año antes ([La Tercera](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/)).
- El gremio espera el pago dos a tres meses después de la atención y registra plazos mayores, sin precisar cuánto ([La Tercera](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/)).
- El fundador de Finapsys declara que una cuenta clínica puede tardar unos seis meses en cobrarse y que han acelerado el cobro «hasta 20 días»; la nota no aclara si ese es el plazo final o la reducción ([DF](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas)).
- Finapsys declara más de 20 clientes y más de US$ 90 millones en cuentas procesadas al mes ([DF](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas)).
- Las soluciones brasileñas revisadas actúan antes del envío. Rivio audita la ficha desde la internación y señala los errores antes de que la cuenta llegue al pagador; cerró una ronda de R$ 180 millones en 2026 ([Startups](https://startups.com.br/negocios/rodada-de-investimento/rivio-fecha-serie-a-de-r-180m-e-passa-de-r-1-bi-em-valuation/)). Revena arma la cuenta cruzando ficha, contratos y protocolos, y personas revisan los casos de baja confianza ([Jornal do Brás](https://jornaldobras.com.br/noticia/131838/com-ia-revena-inibe-ate-12-de-perdas-no-faturamento-de-hospitais)).
- En los hospitales privados de la Anahp, en Brasil, la objeción inicial fue de 15,93 % en 2025 y la pérdida final de 1,72 %, con 77 días de plazo medio de cobro ([Anahp](https://www.anahp.com.br/wp-content/uploads/2026/04/Balanco-Observatorio-9.pdf)). El costo está en el trabajo y el tiempo más que en plata perdida.
- Revena cobra solo cuando demuestra la pérdida evitada ([Baguete](https://baguete.com.br/public/noticias/revena-capta-r-40-mi-com-canary)).

**Límites verificados**

- El universo es chico: 71 prestadores privados de atención cerrada acreditados a septiembre de 2026, 60 de ellos de alta complejidad ([Superintendencia de Salud](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)).
- Finapsys ya vende este producto a prestadores y pagadores, con suscripción mensual, piloto gratis y sin integración. Gestiona cuentas de Isapres, seguros complementarios, Fonasa, convenios y derivaciones GES ([Finapsys](https://www.finapsys.cl/)). Su sitio nombra como cliente a Clínica MEDS, que tiene 84 camas ([La Tercera](https://www.latercera.com/pulso/noticia/la-nueva-meds-triplicara-sus-medicos-en-casi-una-decada/UBMOJYMWDRD2DJMKEXJGA7BTFM/)).
- De la deuda del Estado, $ 390 mil millones ya eran exigibles a Fonasa y a los Servicios de Salud, cerca del 82 % ([La Tercera](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/)). El gremio llama exigible a la deuda ya prefacturada ([La Tercera](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/)), así que en ese tramo el cobro depende del pagador más que de la clínica.
- En julio de 2025, el 65 % de esa deuda venía de la Ley de Urgencia y de rebases, no de derivaciones programadas ([La Tercera](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/)).
- La Dirección de Presupuestos sostuvo en 2025 que los recursos para pagar la Ley de Urgencia estaban disponibles ([La Tercera](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/)).
- El modelo exige personas: Rivio emplea a 87 y su empresa hermana a 38 ([Bloomberg Línea](https://bloomberglinea.com.br/startups/rivio-atrai-ex-cto-da-wildlife-como-socio-para-escalar-agentes-de-ia-em-hospitais)). Ni Rivio ni Revena publican resultados auditados.
- Una plataforma de cobro se vuelve infraestructura crítica: tras el ataque a Change Healthcare en 2024, el 94 % de casi mil hospitales encuestados en EE.UU. reportó impacto financiero ([AHA](https://www.aha.org/2024-03-15-aha-survey-change-healthcare-cyberattack-significantly-disrupts-patient-care-hospitals-finances)).
- Parte de las cuentas se paga por paquete de precio fijo, donde hay poco que auditar ítem por ítem. El bono PAD de Fonasa fija un precio por paquete en establecimientos privados en convenio ([ChileAtiende](https://www.chileatiende.gob.cl/fichas/38457-pago-asociado-a-un-diagnostico-pad-de-fonasa)), y las Isapres deben cubrir esos paquetes a más tardar desde el 1 de diciembre de 2026 ([Superintendencia de Salud](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)).
- La ley reserva la ficha: los terceros no relacionados con la atención no tienen acceso, y eso incluye al personal administrativo del mismo prestador sin vínculo con la atención ([Ley 20.584, artículo 13](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)). El artículo no menciona a empresas externas entre quienes pueden recibirla.

**Falta medir**

- Cuántas de esas clínicas ya son clientes de Finapsys o están cotizando con ella.
- Cuánto tarda hoy el cobro a Isapres y seguros. Las cifras de deuda de las Isapres que se encontraron son de 2022 a 2024.
- Qué parte del atraso con el Estado viene de documentos y rechazos, y qué parte de falta de pago.
- Cuánto pagaría una clínica mediana y con cuánto personal lleva hoy la cobranza.
- Objeción inicial y pérdida final de las cuentas en Chile, por separado. No se encontró una cifra pública.
- Si las cuentas se arman ítem por ítem o por paquetes, y cuántas personas y horas dedica la clínica a auditarlas.

**Modelo de cobro propuesto.** Un cargo fijo por cuenta auditada más una parte variable, ligada a un resultado medido frente a una línea base. Cobrar solo contra resultado, como Revena, deja poco ingreso al inicio y tarda en medirse, porque una cuenta demora meses en cobrarse. Es un supuesto que las entrevistas deben probar.

El sitio de Finapsys anuncia suscripción mensual con piloto gratis y no menciona un cobro por resultado ([Finapsys](https://www.finapsys.cl/)). En la deuda ya exigible el pago depende del pagador, y cobrar por ella sería cobrar por dinero que llegaría igual.

### 2. Seguridad de la ficha y evidencia para la acreditación

Un producto que vigila quién accede a la ficha, mantiene los datos críticos a mano cuando cae y deja lista la evidencia que piden la acreditación y la ANCI.

1. Revisión de los accesos a la ficha que entrega pocos casos, ya revisados por una persona.
2. Simulacro de la constatación de ficha única en los lugares que revisa el evaluador: número identificador, soportes, vinculación y acceso con clave personal.
3. Reporte de incidentes en el plazo que exige la ANCI, tres horas desde que se conoce el incidente.
4. Copia de solo lectura de los datos críticos de cada paciente, disponible cuando la ficha cae: alergias, medicamentos, diagnósticos y última evolución.

**Respaldo verificado**

- Los prestadores institucionales de salud deben reportar incidentes a la ANCI desde el 1 de marzo de 2025 ([ANCI](https://anci.gob.cl/noticias/obligacion-de-reportar/)).
- Un borrador de la ANCI, en consulta desde el 19 de noviembre de 2026, exigiría autenticación multifactor a los proveedores externos ([NetProvider](https://www.netprovider.com/post/ley-marco-de-ciberseguridad-en-chile)).
- Hay 1.009 prestadores acreditados, 581 de ellos privados, a septiembre de 2026 ([Superintendencia de Salud](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)).
- Un hospital público establece en su protocolo que, si cae el sistema electrónico de urgencia, se registra en papel hasta que la situación se regularice ([Hospital San Pablo de Coquimbo](https://www.hospitalcoquimbo.cl/wp-content/uploads/2023/11/5.-PROTOCOLO-MANEJO-DE-FICHA-CLINICA-ACTUALIZADO.pdf)).
- Un ciberataque iniciado el 14 de noviembre de 2026 afectó servidores del Hospital Clínico de la U. de Chile e interrumpió el agendamiento por web y teléfono. El hospital declaró que la continuidad clínica se mantuvo ([BioBio](https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/11/17/ciberataque-a-hospital-clinico-de-la-u-de-chile-activa-a-parlamentarios-por-efectos-del-hackeo.shtml)).
- La Circular IP N°68 sustituye la interpretación N°155, sobre cómo constatar la ficha única, y esa instrucción rige a los seis meses de su dictación: desde el 16 de diciembre de 2026 ([Circular IP N°68](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-ip-n-68-modifica-version-n-6_0001-1.pdf)).
- La nueva constatación verifica cuatro cosas: número identificador de la ficha, soportes de los registros, vinculación entre soportes, incluidos los exámenes, y proceso de acceso del personal. Con soporte electrónico, el acceso debe ser con clave personal e intransferible ([Circular IP N°68](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-ip-n-68-modifica-version-n-6_0001-1.pdf)).
- La misma circular excluye de la constatación las plataformas ministeriales nacionales, como SIGGES u Hospital Digital, desde el 16 de junio de 2026 ([Circular IP N°68](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-ip-n-68-modifica-version-n-6_0001-1.pdf)).
- Un hospital de EE.UU. que usa Epic resuelve las caídas con copias de solo lectura y documenta la atención en papel, que transcribe después ([RWJBarnabas Health](https://www.rwjbh.org/documents/epic/Epic-BCA-DOWNTIME-Tip-Sheet-version-012023.pdf)). La copia de solo lectura es la práctica habitual.

**Falta medir**

- Si los proveedores de ficha dan acceso a sus registros de entrada.
- Qué presupuesto de seguridad tiene una clínica mediana.
- Si la nueva constatación alcanza a los procesos de acreditación ya en curso el 16 de diciembre de 2026 o solo a las evaluaciones posteriores. La cláusula solo fija la fecha ([Circular IP N°68](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-ip-n-68-modifica-version-n-6_0001-1.pdf)).
- Con qué frecuencia y por cuánto tiempo cae la ficha en una clínica privada, y cómo se atiende en ese lapso. No se encontró un dato público.
- Si la copia de solo lectura puede declararse como un soporte más de la ficha. La monografía de la Superintendencia indica que, cuando hay ficha electrónica, el prestador no debe mantener registros paralelos con datos sensibles ([monografía](https://www.superdesalud.gob.cl/app/uploads/2025/12/monografia-ficha-clinica-2025-3.pdf)).

**Límite verificado.** Las clínicas privadas casi no consultan por ficha única. De 715 consultas a la Superintendencia en un año, 19 vinieron de atención cerrada privada (3 %) y 61 de atención abierta privada (9 %); cerca del 75 % vino de prestadores públicos ([presentación de agosto](https://www.superdesalud.gob.cl/app/uploads/2026/08/reg-1-1-sis.pdf)). En el comprador privado esta oportunidad se apoya más en el riesgo de seguridad que en la acreditación.

**Límite del monitoreo de accesos.** Las reglas simples marcan de más: en un estudio de Vanderbilt, al menos entre 16 % y 44 % de los accesos marcados tenía una explicación clínica ([AMIA 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5977720)). KLAS registró en 2023 que los tres clientes grandes de iatricSystems entrevistados planeaban reemplazarla por datos ruidosos ([TechTarget](https://www.techtarget.com/healthtechsecurity/news/366594239/KLAS-AI-Market-Consolidation-Impact-Patient-Privacy-Monitoring-Vendor-Trends)). El valor está en mostrar pocos casos buenos.

**Variante pública: ficha única para centros de atención primaria.** Una capa que vincule los soportes de la ficha bajo un solo número identificador y deje la evidencia para acreditar. Tiene otro comprador, municipios y Servicios de Salud, y por eso necesita su propia prueba.

- A favor: la acreditación debe cubrir el 80 % de los centros de atención primaria al 1 de julio de 2028, y los Servicios de Salud deben apoyar el ingreso de solicitudes antes del 31 de diciembre de 2026 ([Minsal](https://www.minsal.cl/wp-content/uploads/2026/03/Orientaciones-Tecnicas-COMGES-2026-Version-1.1-FINAL-Marzo-2026.pdf)).
- A favor: en febrero de 2025 solo el 17 % de 615 CESFAM estaba acreditado ([Superintendencia de Salud](https://www.superdesalud.gob.cl/noticias/2025/04/chile-avanza-hacia-los-1000-prestadores-de-salud-acreditados-en-2026-un-compromiso-con-la-calidad-y-seguridad-del-paciente/)). En septiembre de 2026 había 220 prestadores públicos de atención abierta de baja complejidad acreditados, no todos CESFAM ([boletín](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)).
- En contra: varios incumplimientos frecuentes son de protocolo y no de sistemas: documentos obsoletos o sin firma, procedimientos no descritos y personal que desconoce el protocolo ([presentación de agosto](https://www.superdesalud.gob.cl/app/uploads/2026/08/reg-1-1-sis.pdf)).
- En contra: el comprador es público y la Compra Ágil llega a 100 UTM por compra ([ChileCompra](https://www.chilecompra.gob.cl/ley-compra-agil/)). Rayen declara operar en 4 de cada 5 recintos, sin precisar cuántos son de atención primaria ([TXS+](https://txsplus.com/2026/09/capacidades-tecnologicas-transacciones/)).

### 3. Conciliación de bonos ambulatorios

Un panel que cruza atenciones, bonos, liquidaciones de Fonasa e Isapres y pagos recibidos, y marca lo rechazado o sin cobrar. Se construye solo si las entrevistas muestran pérdidas por esos bonos.

1. Carga de las exportaciones del portal de cobranza y de las cartolas bancarias.
2. Cruce por paciente, prestación y bono.
3. Alertas de diferencias, con su monto.

**Respaldo verificado**

- El 83 % de las prestaciones de Libre Elección son exámenes y consultas, y en 2024 hubo más de 500 mil cirugías por esa vía ([LyD](https://lyd.org/wp-content/uploads/2026/04/TP-1732-APP-SALUD.pdf)).
- Entre los afiliados a Fonasa, la medicina general fuera de establecimientos públicos subió de 20 % a 30,5 % entre 2009 y 2024, según la CASEN ([LyD](https://lyd.org/wp-content/uploads/2026/04/TP-1732-APP-SALUD.pdf)).
- El cobro a Fonasa se hace en un portal web y termina con una factura enviada por correo; la ayuda pública de I-MED no describe una API ([I-MED](https://ayuda.imed.cl/bono-electronico/cobranza/cobro-isapres-o-fonasa-monto-bonificacion)).

**Falta medir**

- Cuánto pierde un centro mediano en rechazos y atrasos. Ningún dato público lo mide, y Fonasa informa pago en 5 días hábiles.
- Qué datos entregan I-MED y las Isapres, y bajo qué contrato.
- Cuánto pagaría un centro por esto si su software de gestión ya lo incluye.

## Plan de entrada y criterios para parar

La entrada toma 16 semanas en tres etapas, y cada una termina con un criterio para seguir o parar. Las seis primeras deciden entre cobranza y seguridad. Los plazos y los umbrales son una propuesta de decisión, no datos.

*Diagram: Tres etapas en 16 semanas, cada una con un criterio para seguir (plan de entrada · 3 etapas, 3 criterios)*

Ninguna etapa empieza si la anterior no pasó su criterio. El prototipo solo recibe datos reales con contrato firmado.

El prototipo es un servicio con software, no un producto terminado. Así operan las soluciones de Brasil revisadas: venden un resultado y ponen personas para conseguirlo.

| Etapa | Semanas | Qué se hace | Sigue si |
| --- | --- | --- | --- |
| 1. Validar | 1 a 6 | Entrevistar a diez clínicas, con dos personas en cada una: finanzas o cuentas, y calidad o informática. Confirmar con dos Isapres, Fonasa, una aseguradora y un proveedor de ficha qué liquidaciones, exportaciones o registros entregan. Revisar con un abogado cómo puede un tercero trabajar con datos de la ficha | Un producto pasa los umbrales de la tabla siguiente y hay al menos una vía repetible, con revisión legal, para obtener sus datos |
| 2. Prototipo | 6 a 12 | Servicio con software en dos o tres clínicas socias, con contrato de confidencialidad y de tratamiento de datos firmado antes del primer archivo. En cobranza: auditar cuentas ya cerradas junto al equipo de cuentas de la clínica y recibir solo las discrepancias. En seguridad: simulacro de la constatación de ficha única y un mes de accesos entregado como pocos casos revisados por una persona. En ambos se fija una línea base | Las clínicas socias ven en el prototipo algo que no tenían identificado, como cobros omitidos, cuentas detenidas o accesos sin explicar |
| 3. Piloto pagado | 12 a 16 | Ofrecer a las clínicas socias y a las entrevistadas un piloto con cargo fijo por cuenta auditada y una parte variable, medida frente a la línea base en días hasta la prefactura y en objeciones | Al menos dos firman un piloto pagado o una carta de intención con precio |

**Umbrales de la etapa 1.** Si ningún producto pasa, no se construye ninguno. Si pasan los dos, parte el que tenga más clínicas dispuestas a un piloto pagado.

| Producto | Qué se mide en las entrevistas | Sigue si | Se detiene si |
| --- | --- | --- | --- |
| Cobranza de cuentas | Días entre el alta y la prefactura, y entre la prefactura y el pago, por pagador. Objeción inicial y pérdida final, por separado. Qué parte de la facturación es por paquete. Personas y horas dedicadas a auditar cuentas, y quién mantiene los convenios. Si la clínica usa o cotizó Finapsys | 5 o más clínicas atribuyen a su propio proceso un tercio o más del plazo de cobro, y 3 o menos usan o cotizan Finapsys | La mayoría sitúa el atraso en el pago del pagador, o 4 o más ya trabajan con Finapsys |
| Seguridad de la ficha | Qué ficha usan, quién controla sus registros de acceso y si se pueden exportar. Observaciones sobre ficha única en la última acreditación. Presupuesto y responsable de seguridad | 5 o más clínicas no pueden revisar accesos sin su proveedor de ficha o esperan observaciones en ficha única, y 3 o más nombran un presupuesto | Los proveedores de ficha ya entregan esos registros, o nadie nombra un presupuesto |
| Bonos ambulatorios | Monto mensual en bonos rechazados o sin cobrar, solo si el tema aparece | 3 o más centros dan una cifra de pérdida | Nadie la cuantifica |
| Ficha única en atención primaria | Cinco conversaciones aparte, con encargados de calidad de municipios o Servicios de Salud: qué observaciones de ficha única tuvieron, si las resolvió un protocolo o un sistema, y cómo comprarían | 3 o más describen un problema de sistemas y tienen una vía de compra | Lo resuelven con protocolos, o la solución depende de que su proveedor de ficha abra los datos |

**En paralelo**

- Conocer a Finapsys por sus clientes en las entrevistas. Es el competidor directo en seguimiento de cuentas: acercarse recién después de la etapa 1, y solo si una alianza tiene sentido.
- Si la variante pública pasa su prueba, inscribirse como proveedor del Estado para cotizar por Compra Ágil.
- Si una etapa no pasa su criterio, ese producto se detiene y se revisa el otro con lo aprendido.
- Sumar desde el prototipo a una persona con oficio en auditoría de cuentas y a otra en acreditación.
- Diseñar el producto para que la clínica siga facturando si falla, y dejar escritos los controles mínimos de seguridad antes de recibir datos.

El detalle de las validaciones previas, afirmación por afirmación, está en la [evaluación consolidada](https://claude.ai/artifact/QWggmyExnppxUdAULB6nPS).

## Qué no construir

Seis frentes quedan fuera: cuatro están ocupados y dos traen una carga que un equipo nuevo no puede absorber al partir.

- **Otra ficha con agenda para consultas.** HealthAtom declara más de 26.000 sucursales y 120.000 profesionales activos al mes; AgendaPro tiene más de 22 mil comercios en 17 países.
- **Un escriba clínico con IA como único producto.** Telepatía llegó a Chile en 2026 con US$ 42 millones levantados y ya trabaja con el Hospital del Profesor y con la red Wiclinic ([Forbes Chile](https://forbes.cl/ia/2026-11-12/la-ia-de-salud-que-ha-evitado-300-mil-errores-medicos-aterriza-en-chile)).
- **Una ficha completa para hospitales o atención primaria.** InterSystems tiene al menos 34 contratos vigentes y Rayen declara 4 de cada 5 recintos. El Hospital de La Florida perdió $ 4.228 millones intentando una ficha propia.
- **Lo que el Estado ya ofrece o anuncia.** La receta electrónica es pública y gratuita. La historia clínica compartida, la gestión de listas de espera y el portal ciudadano están entre los siete proyectos del Minsal, y el Presupuesto 2027 anuncia una ficha clínica compartida ([Pauta](https://www.pauta.cl/actualidad/2026/10/01/presupuesto-2027-kast-propone-alza-del-gasto-de-15-y-prioriza-empleo-seguridad-y-proteccion-social.html)).
- **Software que apoya el diagnóstico como primer producto.** El Decreto 25, publicado el 19 de marzo de 2026, suma al control sanitario 39 categorías, dos de ellas software, exigibles entre 24 y 36 meses después ([Cuatrecasas](https://www.cuatrecasas.com/es/latam/art/farmaceutico-sanitario-incorporan-nuevos-dispositivos-medicos-regimen-control-sanitario)). El proyecto de ley de IA sigue en el Senado y el Ejecutivo anunció una indicación sustitutiva ([ATM Chile](https://www.atmchile.com/insights/regulacion-ia-chile-senado-eu-ai-act)).
- **Depender del sector público para la caja del primer año.** El Minsal reconocía $ 260 mil millones de deuda con proveedores a fines de septiembre de 2025, y hay facturas con más de 180 días de atraso ([BioBio](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/articulos/2025/11/13/mas-de-150-millones-de-dolares-la-deuda-del-minsal-con-los-proveedores-de-la-salud.shtml)). Las clínicas estiman que el Estado les debía unos $ 476 mil millones en enero de 2026 ([La Tercera](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/)).

## Datos excluidos por no estar verificados

Estos datos aparecen en los análisis anteriores y quedaron fuera porque su fuente no se pudo abrir, no los contiene o es antigua. Ninguna conclusión de este documento depende de ellos.

- **Deuda hospitalaria de $ 419.399 millones y atrasos de 300 días.** La cifra no se encontró.
- **Plazo exacto en que el Estado paga a las clínicas.** El gremio dice que supera los dos a tres meses esperados, sin dar una cifra.
- **Deuda actual de las Isapres con las clínicas.** Las cifras encontradas son de 2022 a 2024.
- **Más de 6.600 cirugías suspendidas en el primer trimestre de 2025.** La página no abrió.
- **114 prestadores y 15 laboratorios como operadores de importancia vital.** La fuente citada no trae la cifra.
- **Cantidad total de clínicas y centros médicos privados.** La única estimación abierta, unas 150 clínicas, no indica año ni fuente ([Ochisap](https://www.ochisap.cl/infraestructura-asistencial/)).
- **Estado actual del reglamento de la Ley 21.668.** No se confirmó en fuente oficial a diciembre de 2026.
- **Costos, versiones y caídas de TrakCare en hospitales chilenos.** Fuentes no revisadas.
- **Trámite de Fonasa para revisar bonos rechazados.** La página no abrió.
- **Notas con IA ya incluidas en las fichas.** No revisado.
- **Versión gratuita de Telepatía en Chile.** La fuente abierta no la menciona.
- **Rango de precios de HealthAtom y cifras de Reservo, Cero, Keirón, Speaknosis y Colaboramed.** No revisados.
- **Las 3,7 millones de licencias médicas citadas en prensa.** Se usó la cifra de la Suseso, 3,5 millones.

## Fuentes

Todas estas páginas se abrieron y leyeron para este documento el 14 de diciembre de 2026. Varias se leyeron desde copias almacenadas entre el 8 de noviembre y el 14 de diciembre. Las cifras de Finapsys, Rayen, HealthAtom, AgendaPro, Telepatía, Rivio y Revena son declaraciones de las propias empresas. La deuda del Estado con las clínicas es una estimación del gremio Clínicas de Chile.

**Sistema y cifras**

- [The Clinic: listas de espera al tercer trimestre de 2026](https://www.theclinic.cl/2026/12/08/listas-de-espera-bajan-tiempos-para-consultas-de-especialidad-pero-cirugias-acumuladas-han-aumentado-un-16-en-un-ano)
- [LyD: colaboración público-privada en salud](https://lyd.org/wp-content/uploads/2026/04/TP-1732-APP-SALUD.pdf)
- [IPSUSS: uso de pabellones en Chile, 2022](https://www.ipsuss.cl/ipsuss/site/docs/20221125/20221125010103/uso_pabellones_en_chile__2022__aguilar__velasco__ipsuss_.pdf)
- [CMM U. de Chile: ausentismo en consultas de especialidad](https://dev.eventos.cmm.uchile.cl/fondefnsp/wp-content/uploads/sites/138/2022/07/Resumen-Ejecutivo-FONDEF-NSP_02_v29jun2022.pdf)
- [CIPER: ficha clínica del Hospital de La Florida](https://www.ciperchile.cl/2026/03/06/hospital-de-la-florida-desecha-su-proyecto-de-ficha-clinica-digital-y-se-pierden-los-mas-de-4-200-millones-invertidos/)
- [El Desconcierto: Contraloría y Hospital Digital](https://eldesconcierto.cl/2021/02/05/otro-golpe-a-redes-asistenciales-contraloria-detecta-gastos-injustificados-metas-incumplidas-e-irregularidades-en-adquisiciones-en-plataforma-hospital-digital)
- [Superintendencia de Salud: beneficiarios de Fonasa e Isapres a diciembre de 2025](https://www.superdesalud.gob.cl/app/uploads/2026/07/4-1-7_analisis-de-isapre-con-perspectiva-de-genero-2025_final-2.pdf)
- [Radio U. de Chile: segunda licitación desierta del seguro complementario de Fonasa](https://radio.uchile.cl/2026/05/12/fonasa-declaro-desierta-la-segunda-licitacion-de-la-cobertura-complementaria/)
- [Pauta: Presupuesto 2027](https://www.pauta.cl/actualidad/2026/10/01/presupuesto-2027-kast-propone-alza-del-gasto-de-15-y-prioriza-empleo-seguridad-y-proteccion-social.html)
- [Minsal: traspaso de $ 154 mil millones por la alerta oncológica](https://www.minsal.cl/alerta-oncologica-servicios-de-salud-reciben-formalmente-154-mil-millones-para-ejecutar-plan-de-atencion-a-33-mil-pacientes-con-espera-prolongada/)
- [The Clinic: recursos oncológicos destinados a la red privada](https://www.theclinic.cl/2026/06/02/mas-de-la-mitad-de-los-154-mil-millones-que-gobierno-inyecto-a-fonasa-para-listas-de-espera-oncologicas-esta-destinado-al-sector-privado/)
- [Radio U. de Chile: convenio de Minsal, Fonasa y Caja Los Andes](https://radio.uchile.cl/2026/08/14/kast-firma-convenio-para-reducir-listas-de-espera-y-asegura-que-en-algun-momento-no-se-utilizaron-bien-los-recursos/)
- [BioBio: deuda del Minsal con proveedores](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/articulos/2025/11/13/mas-de-150-millones-de-dolares-la-deuda-del-minsal-con-los-proveedores-de-la-salud.shtml)
- [Suseso: licencias médicas a julio de 2026](https://www.suseso.gob.cl/605/w3-article-788544.html)
- [La Tercera: deuda del Estado con las clínicas a enero de 2026](https://www.latercera.com/pulso/noticia/deuda-del-estado-con-clinicas-cierra-en-el-gobierno-de-boric-sobre-los-us-520-millones-con-alza-de-27-en-el-ultimo-ano/)
- [La Tercera: composición de la deuda del Estado con las clínicas, septiembre de 2025](https://www.latercera.com/pulso/noticia/clinicas-alertan-por-fuerte-aumento-en-ultimos-dos-meses-de-la-deuda-que-el-estado-mantiene-con-ellas-apuntan-a-hacienda/)
- [La Tercera: respuesta de la Dirección de Presupuestos a las clínicas](https://www.latercera.com/pulso/noticia/dipres-responde-a-las-clinicas-que-reclaman-su-deuda-no-hay-razones-para-anticipar-que-no-se-va-a-pagar/)
- [Emol: deuda de rebase de los Servicios de Salud, 2023](https://www.emol.com/noticias/Economia/2023/08/28/1105464/deuda-fonasa-clinicas-privadas.html)
- [Hospital San Pablo de Coquimbo: protocolo de manejo de ficha clínica única](https://www.hospitalcoquimbo.cl/wp-content/uploads/2023/11/5.-PROTOCOLO-MANEJO-DE-FICHA-CLINICA-ACTUALIZADO.pdf)
- [BioBio: ciberataque al Hospital Clínico de la U. de Chile, noviembre de 2026](https://www.biobiochile.cl/noticias/nacional/region-metropolitana/2026/11/17/ciberataque-a-hospital-clinico-de-la-u-de-chile-activa-a-parlamentarios-por-efectos-del-hackeo.shtml)

**Empresas y plataformas**

- [Diario Estrategia: el TDLC aprueba el acuerdo entre la FNE e I-MED](https://www.diarioestrategia.cl/texto-diario/mostrar/6118314/tdlc-aprueba-acuerdo-extrajudicial-suscrito-entre-fne-e-i-med-elimina-restricciones-competencia-e-incorpora-pago-us-4-millones-beneficio-fiscal)
- [DF: fecha y compromisos del acuerdo con I-MED](https://www.df.cl/empresas/salud/tdlc-aprueba-acuerdo-entre-la-fne-e-i-med-que-contempla-pago-de-us-4)
- [I-MED: ayuda sobre cobranza a Isapres y Fonasa](https://ayuda.imed.cl/bono-electronico/cobranza/cobro-isapres-o-fonasa-monto-bonificacion)
- [DF: Finapsys](https://www.df.cl/df-mas/punto-de-partida/en-stanford-nacio-la-idea-como-finapsys-acelero-el-cobro-de-cuentas)
- [Finapsys: sitio de la empresa](https://www.finapsys.cl/)
- [TXS+: entrevista a Rayen Salud](https://txsplus.com/2026/09/capacidades-tecnologicas-transacciones/)
- [Ecosistema Startup: HealthAtom](https://ecosistemastartup.com/healthatom-saas-chileno-de-salud-abre-sede-en-madrid/)
- [Ex-Ante: AgendaPro](https://www.ex-ante.cl/?p=371281)
- [Avantyra: conciliación de bonos](https://avantyra.cl/)
- [DF: WiseMed en la ex Posta Central](https://www.df.cl/df-lab/innovacion-y-startups/la-formula-de-la-exposta-central-para-bajar-un-34-los-tiempos-de-espera-de)
- [Meganoticias: GesNova Salud](https://www.meganoticias.cl/nacional/509886-implementan-inteligencia-artifical-reducir-lista-de-espera-quirurgica-salud-vina-del-mar-21-12-2025.html)
- [Forbes Chile: Telepatía](https://forbes.cl/ia/2026-11-12/la-ia-de-salud-que-ha-evitado-300-mil-errores-medicos-aterriza-en-chile)
- [Minsal: Sistema Nacional de Receta Electrónica](https://www.minsal.cl/ministerio-de-salud-lanza-sistema-nacional-de-receta-electronica/)
- [Minsal: siete proyectos de transformación digital](https://www.minsal.cl/minsal-inicia-nueva-etapa-de-transformacion-digital-con-siete-proyectos-estrategicos-para-modernizar-la-atencion-de-salud/)
- [La Tercera: Clínica MEDS, noviembre de 2024](https://www.latercera.com/pulso/noticia/la-nueva-meds-triplicara-sus-medicos-en-casi-una-decada/UBMOJYMWDRD2DJMKEXJGA7BTFM/)

**Marco legal y regulatorio**

- [ANCI: obligación de reportar incidentes](https://anci.gob.cl/noticias/obligacion-de-reportar/)
- [BioBio: 566 incidentes significativos en 2026](https://www.biobiochile.cl/especial/bbcl-investiga/noticias/de-pasillo/2026/11/07/ciberataques-a-servicios-esenciales-organismos-han-reportado-566-incidentes-significativos-en-2026.shtml)
- [NetProvider: guía de la Ley 21.663](https://www.netprovider.com/post/ley-marco-de-ciberseguridad-en-chile)
- [Superintendencia de Salud: boletín de acreditación a septiembre de 2026](https://www.superdesalud.gob.cl/app/uploads/2026/10/boletin-n3-2026-acreditacion-enero-septiembre-2026-1.pdf)
- [Superintendencia de Salud: presentación sobre ficha única, agosto de 2026](https://www.superdesalud.gob.cl/app/uploads/2026/08/reg-1-1-sis.pdf)
- [Superintendencia de Salud: circulares para entidades acreditadoras](https://www.superdesalud.gob.cl/tax-instrucciones-dictadas-por-la-superintendencia/para-entidades-acreditadoras-6266/circulares-6267/)
- [Superintendencia de Salud: monografía sobre ficha clínica](https://www.superdesalud.gob.cl/app/uploads/2025/12/monografia-ficha-clinica-2025-3.pdf)
- [Diario Constitucional: Ley 21.855 posterga la Ley 21.719](https://www.diarioconstitucional.cl/estudios-juridicos/alerta-legal-nueva-ley-de-proteccion-de-datos-personales-se-posterga-al-15-de-octubre-de-2027)
- [Cuatrecasas: Decreto 25 y dispositivos médicos](https://www.cuatrecasas.com/es/latam/art/farmaceutico-sanitario-incorporan-nuevos-dispositivos-medicos-regimen-control-sanitario)
- [ATM Chile: proyecto de ley de IA](https://www.atmchile.com/insights/regulacion-ia-chile-senado-eu-ai-act)
- [ChileCompra: Compra Ágil](https://www.chilecompra.gob.cl/ley-compra-agil/)
- [Minsal: Orientaciones Técnicas de Compromisos de Gestión 2026](https://www.minsal.cl/wp-content/uploads/2026/03/Orientaciones-Tecnicas-COMGES-2026-Version-1.1-FINAL-Marzo-2026.pdf)
- [Superintendencia de Salud: avance de la acreditación a febrero de 2025](https://www.superdesalud.gob.cl/noticias/2025/04/chile-avanza-hacia-los-1000-prestadores-de-salud-acreditados-en-2026-un-compromiso-con-la-calidad-y-seguridad-del-paciente/)
- [Superintendencia de Salud: Circular IP N°68, 16 de junio de 2026](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-ip-n-68-modifica-version-n-6_0001-1.pdf)
- [Ley 20.584, artículo 13: reserva de la ficha clínica](https://www.suseso.gob.cl/612/w3-propertyvalue-130630.html)
- [ChileAtiende: Pago Asociado a un Diagnóstico de Fonasa](https://www.chileatiende.gob.cl/fichas/38457-pago-asociado-a-un-diagnostico-pad-de-fonasa)
- [Superintendencia de Salud: Circular IF N°518, Pago Asociado a Diagnóstico en Isapres (texto refundido)](https://www.superdesalud.gob.cl/app/uploads/2026/06/circular-if-518-texto-refundido.pdf)

**Soluciones internacionales**

- [Anahp: 9.º balance del Observatorio, marzo de 2026](https://www.anahp.com.br/wp-content/uploads/2026/04/Balanco-Observatorio-9.pdf)
- [Startups: Serie A de Rivio](https://startups.com.br/negocios/rodada-de-investimento/rivio-fecha-serie-a-de-r-180m-e-passa-de-r-1-bi-em-valuation/)
- [Bloomberg Línea: equipo de Rivio](https://bloomberglinea.com.br/startups/rivio-atrai-ex-cto-da-wildlife-como-socio-para-escalar-agentes-de-ia-em-hospitais)
- [Jornal do Brás: Revena](https://jornaldobras.com.br/noticia/131838/com-ia-revena-inibe-ate-12-de-perdas-no-faturamento-de-hospitais)
- [Baguete: ronda y modelo de cobro de Revena](https://baguete.com.br/public/noticias/revena-capta-r-40-mi-com-canary)
- [AMIA 2017: efectividad de las reglas de auditoría de accesos](https://pmc.ncbi.nlm.nih.gov/articles/PMC5977720)
- [TechTarget: KLAS 2023 sobre monitoreo de privacidad](https://www.techtarget.com/healthtechsecurity/news/366594239/KLAS-AI-Market-Consolidation-Impact-Patient-Privacy-Monitoring-Vendor-Trends)
- [RWJBarnabas Health: guía de caídas de Epic](https://www.rwjbh.org/documents/epic/Epic-BCA-DOWNTIME-Tip-Sheet-version-012023.pdf)
- [AHA: encuesta sobre el ataque a Change Healthcare](https://www.aha.org/2024-03-15-aha-survey-change-healthcare-cyberattack-significantly-disrupts-patient-care-hospitals-finances)
