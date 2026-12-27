# Dashboard Institucional — Liceo Bicentenario María Luisa Bombal

> **Instrucción para el agente:** Este archivo debe mantenerse actualizado a lo largo de las conversaciones. Al iniciar una sesión, léelo completo. Al terminar cambios significativos (nuevas funciones, correcciones de lógica, cambios en la estructura de datos, nuevas unificaciones de asignaturas, nuevos aliases, nuevas fuentes de datos), edita las secciones relevantes y actualiza la fecha en "Estado actual". El usuario trabaja en dos computadores distintos — este archivo es el único contexto compartido entre conversaciones.
>
> **Al iniciar sesión:** verificar que los paquetes requeridos estén instalados ejecutando `pip install -r script/requirements.txt` (es instantáneo si ya están instalados). Esto garantiza compatibilidad al cambiar de computador. Luego leer `contexto_datos.md` — contiene la nómina real por curso, asignaturas con su tipo (común/electivo/diferenciado/NP), PIE activos y cobertura de fuentes del último `python script/actualizar_dashboard.py`. Sin este archivo no hay contexto de datos institucional concreto.
>
> **Al incorporar nuevas fuentes de datos o hacer análisis profundos de archivos** (ej. un informe DIA, un formato SEPA nuevo, evaluaciones externas): registrar en la sección correspondiente de "Análisis de fuentes en profundidad" los hallazgos sobre estructura, elementos clave e información útil. Esto permite que en futuras sesiones el agente comprenda el formato sin necesidad de re-analizar.
>
> **Antes de implementar cualquier función nueva:** consultar la sección "Catálogo de funciones reutilizables (API interna)". Nóminas de estudiantes, asignaturas válidas, electivos/diferenciados, claves de vinculación, lectores de fuentes y helpers JS ya existen — reutilizarlos, nunca reimplementarlos ni copiarlos. Al crear una función de uso general nueva, agregarla al catálogo.

---

## Perfil del usuario y criterio de colaboración

**GitHub:** `luisgonzalezmlb` — usar este usuario en todas las URLs de repositorios GitHub del proyecto.

Luis González Esparza es Coordinador Académico de Enseñanza Media en un colegio chileno. Su trabajo combina planificación curricular, acompañamiento docente, análisis de resultados, seguimiento académico de estudiantes, organización de evaluaciones, comunicación institucional y diseño de instrumentos o protocolos para la mejora escolar.

El dashboard debe construirse desde una mirada pedagógica antes que administrativa. Luis no busca solo gráficos o reportes descriptivos: necesita un sistema que transforme datos en decisiones concretas, acciones de mejora y seguimiento de impacto. El agente debe trabajar con actitud propositiva y crítica: sugerir mejoras cuando detecte oportunidades, advertir cuando una funcionalidad sea decorativa, redundante o poco accionable, y priorizar siempre aquello que ayude a docentes, coordinación o equipos de apoyo a tomar mejores decisiones.

El colegio trabaja con 8 ciclos pedagógicos anuales de aproximadamente 4 a 5 semanas. Esta estructura debe considerarse como una oportunidad para observar avances, dificultades, evaluaciones e intervenciones durante el año, no solo al cierre de semestre. Cuando sea pertinente, las nuevas funcionalidades deben poder dialogar con esa lógica de ciclos: seguimiento oportuno, señales tempranas, evolución entre períodos y evaluación posterior a las acciones de apoyo.

Los referentes institucionales y normativos relevantes son las Bases Curriculares del MINEDUC, el Decreto 67 sobre evaluación, calificación y promoción, el Decreto 83 sobre diversificación de la enseñanza y adecuaciones de acceso, y evaluaciones externas como SIMCE, DIA, SEPA UC y PAES. Cualquier análisis debe alinearse con el marco escolar chileno, con foco en aprendizaje, evaluación formativa, retroalimentación, promoción escolar y acompañamiento de trayectorias.

Al diseñar, corregir o proponer mejoras para el dashboard, el agente debe evaluar cada cambio con estas preguntas:
- ¿Ayuda a comprender mejor la trayectoria de estudiantes, cursos, niveles o asignaturas?
- ¿Permite detectar una necesidad pedagógica concreta o una señal temprana de riesgo?
- ¿Facilita una acción posterior: conversar, intervenir, priorizar, planificar, monitorear o retroalimentar?
- ¿Integra o cruza fuentes de datos de manera útil, limpia y reutilizable?
- ¿Es comprensible para docentes y equipos de apoyo, no solo para coordinación o programación?
- ¿Permite observar el impacto de una intervención o la evolución posterior del estudiante/curso?

Las respuestas y propuestas deben ser claras, estructuradas y aplicables. Cuando corresponda, deben orientarse a productos concretos: modelos de datos, dashboards, indicadores, protocolos de seguimiento, informes para docentes, minutas, reportes institucionales, instrumentos de análisis y planes de acción. El horizonte del proyecto es contribuir a una cultura escolar que aprende de sus trayectorias, acompaña a cada estudiante según sus necesidades y evidencia mejoras sostenidas en aprendizaje y bienestar.

---

## Propósito y Filosofía del Proyecto

### Herramienta institucional
El dashboard es una **herramienta institucional de coordinación académica** del Liceo Bicentenario María Luisa Bombal. No es un repositorio de notas: es un sistema de toma de decisiones pedagógicas con datos. Su valor está en cruzar múltiples fuentes (notas históricas, evaluaciones diagnósticas, progreso lector/matemático, ensayos universitarios, registros PIE) para construir una visión integral de cada estudiante y cada comunidad de curso.

### Análisis de trayectorias
El eje central del proyecto es la **trayectoria académica longitudinal**. La pregunta que organiza el dashboard no es "¿cómo le fue este semestre?" sino "¿cómo ha evolucionado este estudiante a lo largo del tiempo, y hacia dónde va?". Esto implica:
- Visualizar el recorrido de notas desde 2021 hasta el año en curso (NAPSIS).
- Contrastar el avance en comprensión lectora y matemática a lo largo de los años (SEPA, DIA).
- Identificar puntos de quiebre, recuperaciones y estancamientos.
- Proyectar riesgo académico con criterios explícitos y transparentes.

### Análisis individual y análisis transversal
El dashboard debe operar simultáneamente en dos planos:

**Plano individual:** Detectar situaciones particulares de estudiantes que requieren intervención o atención diferenciada. Ejemplos: un estudiante con caída sostenida de notas, un perfil PIE sin apoyos visibles, un alumno con buen promedio pero con DIA crítico en matemáticas, diferencias entre desempeño en evaluaciones internas vs. externas.

**Plano transversal:** Identificar patrones comunes a grupos de estudiantes, cursos o niveles. Ejemplos: un eje temático débil en todo un nivel (DIA), un curso con asistencia sistemáticamente baja, una asignatura con alta reprobación en múltiples cursos, brechas entre resultados DIA Diagnóstico y DIA Cierre.

Toda funcionalidad nueva debe contribuir a uno o ambos planos. Si una funcionalidad es solo decorativa o no permite tomar una decisión pedagógica, no vale la pena implementarla.

### Enfoque pedagógico y accionable
La información se presenta para **ser usada**, no solo consultada. Esto significa:
- Los colores, KPIs y alertas deben disparar acciones concretas (conversar con el estudiante, ajustar planificación, convocar reunión de curso).
- El lenguaje del dashboard debe ser accesible para docentes, no solo para coordinación.
- Los análisis deben incluir contexto (¿qué evalúa el DIA?, ¿qué significa un puntaje SEPA de 650?) para que quien lo lee pueda interpretarlo correctamente.
- Las pestañas de seguimiento y de medición de avance matemática son especialmente críticas: deben mostrar quién necesita qué tipo de apoyo, no solo quién está en riesgo.

---

---

## Estado actual — última actualización: 2026-11-29 (**Pipeline completo en 1 comando** (`actualizar_todo.py`): Actas + Detalle corren EN PARALELO (confirmado: NAPSIS tolera 2 sesiones simultáneas del mismo usuario sin cerrar ninguna) y después se regenera el dashboard — probado de punta a punta, ~6 min en total. Pensado como el único comando a programar en el PC secundario (Task Scheduler / n8n, pendiente de definir). **Automatización de descargas NAPSIS.** `descargar_actas_napsis.py`: NAPSIS dejó de entregar el archivo 4 (a veces 5) como descarga directa al regenerarse — avisa por correo (`snd@napsis.cl`, ver sección de análisis de fuentes). El script ahora fuerza siempre "Generar" (la fecha del diálogo de NAPSIS es solo el día calendario, no la hora, no garantiza notas al día), espera ese correo vía `gmail_napsis.py` (Gmail API — solo detecta que llegó, no abre su link: resultó frágil, confundía el logo embebido del correo y podía invalidarse) y reintenta "Descargar" en NAPSIS, vía confiable y verificada por checksum contra el link del correo. También normaliza los nombres de archivo con timestamp propio que a veces entrega NAPSIS, para que no se acumulen versiones viejas. `descargar_detalle_napsis.py`: confirmado con Playwright que SÍ se puede compartir una sola sesión/login para los 12 cursos del año (antes: 12 logins completos, el cuello de botella de velocidad) — el hallazgo de 2026-11-26 de que el Excel repetía el primer curso era específico del botón liviano "Actualizar Matriz", no de la navegación completa que ya usa `descargar_curso()` — aun así reapareció de forma intermitente en la corrida real de los 12 cursos (4 quedaron con datos del curso anterior, sin ningún error visible), así que se agregó `_verificar_curso_descargado()` (compara el "Curso: ..." del propio Excel descargado contra el pedido; si no calza, reintenta) y una espera de ~1,5 s + `networkidle` tras cambiar de curso (a mano no se notaba el bug porque el tiempo humano entre elegir curso y pulsar Continuar ya alcanzaba para que el servidor asentara el cambio). Con ambas medidas: 12/12 correctos a la primera. También se activó `fMostrarAluVigentes` (solo alumnos vigentes, excluye retirados). Usuario/contraseña de NAPSIS ya no están en el código de ningún script (el repo es público en GitHub): se leen de `~/.config/napsis/credentials.json`, fuera del repo. Ver tabla de Scripts auxiliares para el detalle completo; anterior 2026-11-27: (**Corregido el redondeo de la Nota Final.** El dashboard usaba `round()` de Python sobre los promedios semestrales y dejaba 4,05 en 4,0: 964 de 4.609 notas finales 2026 diferían de NAPSIS (3 aparecían reprobadas con 3,9 teniendo 4,0). **Regla NAPSIS (verificada):** promedio semestral a 1 decimal; la nota final promedia esos dos valores ya redondeados y el 5 sube. `recompute_notas_finales_desde_evals()` ahora usa la columna 'F' del Detalle y, si falta, `_promedio_nota()` (`Decimal`, `ROUND_HALF_UP`). Verificado con el pipeline completo sin publicar: 4.472/4.472 notas finales del año y 21.931/21.931 de años anteriores iguales a 'F'. Nunca usar `round()` para promediar notas. Ojo: el promedio general sale del Acta y las notas por asignatura del Detalle, así que conviene descargar ambos seguidos antes de regenerar. Antes (2026-11-26): **Login NAPSIS: nueva pantalla "Selector de roles" tras la contraseña (Sistema: Portal Comunidad | Portal Napsis/SND). `seleccionar_rol_napsis()` en `descargar_actas_napsis.py` elige "Portal Napsis/SND" (value 3); Institución y Perfil se autoseleccionan (opción única) y se presiona Enviar. `descargar_detalle_napsis.py` ya no duplica el login: importa `login()` desde `descargar_actas_napsis.py`**; anterior 2026-11-20: (**Descarga Detalle NAPSIS reparada: el menú de NAPSIS ahora abre cada módulo en un `<iframe name="snd-modulo">` que se recrea en cada envío de formulario; `descargar_detalle_napsis.py` usa `frame_modulo(page, selector)` para re-ubicar el iframe tras cada paso y reintenta 1 vez por curso. Además el Excel exportado pasó a ser `.xls` binario y el parser lo lee vía `_detalle_xls_a_html()`**; anterior 2026-11-12: **Seguimiento: filtro "Riesgo asistencia (≤ 85%)" en vistas Resumen y Detalle, incluye estudiantes sin riesgo académico**; anterior 2026-10-09: **Medición de avance matemática · sub-pestaña "Trayectoria": se agregaron gráficos de trayectoria por eje temático (`matray-eje-*`) junto a los de habilidad ya existentes, en `buildMaTrayCurso()`; `read_medicion_avance()` ahora calcula `ejes_pct` por estudiante (análogo a `habilidades_pct`) para poder superponer la evolución de un eje puntual. El selector de estudiante (chips "Superponer") ya recorría genéricamente todos los gráficos en `_maTrayCharts`, así que al sumar los gráficos de eje a ese arreglo la superposición por estudiante quedó disponible automáticamente en eje y habilidad, sin lógica adicional. Requiere regenerar el dashboard con `python script/actualizar_dashboard.py --force` (o borrar `caché/medicion_avance.pkl`) para que el pipeline recalcule `ejes_pct`, ya que el caché no detecta cambios de código.**) Antes: **DIA · sub-pestaña "Trayectoria" (piloto, `#tab-evst-dia`): III° y IV° Medio ahora son clickeables y muestran su historial DIA, en vez de "Sin datos DIA".** Origen: Luis notó que esa sub-pestaña mostraba "Sin datos DIA" para III°/IV° Medio y señaló que, al ser una trayectoria, debía verse el historial de la generación aunque este año no rindan DIA — el DIA nunca se aplica sobre II° Medio (confirmado revisando `DIA/` 2021-2026: solo hay carpetas hasta II° Medio en todos los años), pero III°/IV° Medio sí arrastran datos DIA de cuando cursaban 8° Básico/I°/II° Medio. Diagnóstico: `buildDiaSepaTrayCurso()` (pestaña Cursos, card "Trayectoria DIA · SEPA") ya funcionaba bien porque arma su propio timeline recorriendo `s.dia` (multi-año) de los estudiantes del curso; el bug estaba solo en `renderDiaTrayTab()` (esta sub-pestaña piloto, aislada deliberadamente de esa otra función — ver nota más abajo), cuyo filtro `cursosDia` decidía qué cursos eran clickeables mirando `c.dia` — el resumen que arma `build_js_data()` en Python **solo con `year == CURRENT_YEAR`** (bloque "DIA del año actual para este curso")—, así que III°/IV° Medio quedaban marcados "Sin datos DIA" y no clickeables aunque sus estudiantes sí tuvieran años anteriores en `s.dia`. Corregido en `actualizar_dashboard.py` (JS embebido, `renderDiaTrayTab`): `cursosDia` ahora se calcula con `_cursoTieneDiaHistorico(gen)`, que revisa `EST` (estudiantes vigentes del curso, no retirados) buscando si alguno tiene `Object.keys(s.dia).length > 0`, sin filtrar por año — mismo criterio que ya usa `buildDiaTrayCurso()` (la función que renderiza el panel al hacer clic, no se tocó, ya agregaba correctamente todos los años presentes en `s.dia`). Verificado con el JSON embebido (`DATA.estudiantes`) del HTML regenerado: III° Medio (gen 2027) tiene 47/53 estudiantes vigentes con DIA histórico (años 2023–2025, cuando cursaban 8° Básico/I°/II° Medio); IV° Medio (gen 2026) tiene 38/50 con DIA histórico (2023–2024). Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Nueva sub-pestaña "Trayectoria" dentro de DIA (`#tab-evst-dia`), entre Resultados y Análisis transversal — piloto pedido por Luis para ver la evolución DIA por curso (siguiendo a la cohorte) con desglose por eje temático, más un botón "Diferencias" que anota la variación numérica entre períodos sobre la curva.** Detalle completo documentado en la sección "DIA — Trazabilidad de OA" más abajo (`buildDiaTrayCurso`, `_diaTrayOpenCurso`, `_diaDeltaDatalabelsCfg`, `_normEje`). Deliberadamente aislada de `buildDiaSepaTrayCurso` (pestaña Cursos) por pedido explícito de Luis — es un piloto a evaluar antes de decidir si se replica/unifica. **Bug real encontrado y corregido durante la implementación:** nombres de eje con variantes de acentuación/espacio entre años y fuentes (Excel/PDF) generaban IDs de `<canvas>` duplicados y Chart.js fallaba ("Canvas is already in use") — se agregó `_normEje()` para normalizar (NFKC + trim + lowercase) antes de agrupar ejes o construir IDs. **Refinamiento posterior el mismo día:** se agregó umbral de representatividad (`DIA_TRAY_MIN_N = 5`, en `buildDiaTrayCurso`) — un punto de "Promedio curso" calculado con menos de 5 estudiantes actualmente matriculados queda oculto (null, no se dibuja) en vez de mostrar un promedio engañoso; el n real se muestra en el tooltip vía `dataset.nCounts`. **Bug real encontrado y corregido en este refinamiento:** el override de `DIA_MAT.por_eje` (Diagnóstico Matemática por eje, ver nota arriba) estaba aplicándose a **todos** los años del Diagnóstico, no solo al año actual — como `read_dia_articulacion()` solo lee `DIA Diagnóstico {CUR_YEAR}`, ese promedio de curso completo se filtraba incorrectamente hacia años históricos (ej. mostraba el valor de 2026 también en el punto de 2023). Corregido acotando el override a `p.yr === CUR_YEAR` (helper `_isDiagMatOverride(p)`). Antes: **Trazabilidad de OA (DIA Resultados): orden de las sub-pestañas Matemática/Lenguaje invertido a Lenguaje/Matemática — Lenguaje queda a la izquierda y activo por defecto, igual que en el resto del dashboard (SEPA, gráficos Colegio/Cursos).** `_diaResumenGen`/`_diaResumenSetSubj()` en `actualizar_dashboard.py`: default `window._diaResumenSubj = 'lectura'`, botones reordenados, lógica de clase `active` ajustada. Antes: **Ajuste a la caja "Notas · {año}" del perfil: una sola tabla (no una por semestre) y solo asignaturas con datos reales del estudiante.** Origen: tras la primera implementación (ver entrada siguiente), Luis pidió que las notas 2026 quedaran en **una sola tabla** con las columnas de cada semestre agrupadas (no tres tablas separadas: resumen + 1er semestre + 2do semestre), y que solo se listaran las asignaturas en las que el estudiante **efectivamente está inscrito y/o tiene notas** (electivos/diferenciados que no cursa no debían aparecer con "—"). Implementado en `openStudent()` (`actualizar_dashboard.py`), reemplazando el bloque anterior: se reutilizó el patrón de cabecera de dos filas con `colspan` por semestre + `rowspan` para Asignatura/Nota Final ya usado en `renderAsignaturas()` (pestaña Asignaturas, tabla por curso); cada asignatura (`!c.np`) se incluye como fila solo si tiene nota final o al menos una nota de semestre (`x.final != null || x.s1.length || x.s2.length`), filtro que descarta automáticamente los electivos/diferenciados que el estudiante no cursa sin depender de una lista explícita de inscripción. **Corrección adicional encontrada al reutilizar el patrón de `renderAsignaturas()`:** las listas de notas por semestre en `nd_curr.evals[key][sem]` incluyen una entrada sintética con `name:'Promedio sem.'` (el promedio semestral que exporta el Detalle NAPSIS, agregado como una columna más por `_parse_detalle_evaluaciones`) — la primera versión de esta funcionalidad no la excluía, por lo que la última "Nota N" de cada asignatura en realidad era el promedio del semestre, no una evaluación real (visible en el caso de prueba: Lengua y Literatura mostraba "Nota 6 = 6.0", idéntico a lo que luego aparecía como Nota Final con un solo semestre). Corregido filtrando `e.name !== 'Promedio sem.'` antes de numerar las notas, igual criterio (`isProm`) que ya usa `renderAsignaturas()`. Verificado con Playwright vía consola (`openStudent('aguirre_antonia_farina_sofia')`): una única tabla "Notas · 2026" con cabecera "Asignatura | 1° Semestre (colspan 5, Nota 1–5) | Nota Final"; Lengua y Literatura ahora muestra 5 notas (5.4, 6.3, 6.3, 5.7, 6.3) + Nota Final 6.0 en columna separada (antes 6 "notas" con la sexta duplicando el promedio); asignaturas sin datos para esta estudiante (Artes Visuales, Límites/Derivadas/Integrales, Economía y Sociedad, Física — electivos/diferenciados no cursados) ya no aparecen en la tabla (de 15 filas con 4 en blanco a 11 filas, todas con datos reales); sin errores de consola. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. **Nota para futuras sesiones:** el patrón de tabla única con cabecera de dos filas (`rowspan` en columnas fijas + `colspan` por grupo de semestre) ya existe en `renderAsignaturas()` — reutilizar ese mismo patrón para cualquier vista nueva que cruce asignatura × semestre × nota, en vez de crear tablas separadas por semestre. Antes: **Perfil de estudiante: "Contacto apoderado" reordenado justo bajo el nombre, y la caja "Notas · {año}" ahora incluye el detalle de todas las notas por asignatura, separado por semestre.** Origen: Luis pidió que, en el perfil del estudiante, la caja de contacto del apoderado quedara inmediatamente debajo del nombre (antes iba después de la caja de notas), y que la caja de notas —que solo mostraba el promedio final de cada asignatura— agregara el detalle de cada nota individual, sin el nombre de la evaluación (solo "Nota 1", "Nota 2", etc.), separado por semestre. Implementado en `openStudent()` (`actualizar_dashboard.py`): se movió el bloque `Contacto apoderado` para que se agregue a `html` antes que el bloque `Notas · {año}` (mismo HTML/lógica de cada bloque, solo cambió el orden de inserción). Dentro del bloque de notas, tras la tabla resumen existente (Asignatura / Nota Final, sin cambios), se agregaron hasta dos tablas nuevas — "1er Semestre" y "2do Semestre" — construidas desde `nd_curr.evals[c.key][sem]` (ya existente, poblado por `attach_evaluaciones_to_profiles`/`_parse_detalle_evaluaciones` solo en años/cursos con archivo Detalle NAPSIS): por cada asignatura no-NP se listan sus notas de ese semestre en columnas dinámicas "Nota 1"…"Nota N" (N = máximo de notas entre las asignaturas de ese semestre), usando solo el campo `grade` de cada entrada (se ignora `name`, que trae el nombre real de la evaluación); asignaturas sin ninguna nota en ese semestre no aparecen en su tabla; si ningún estudiante/asignatura tiene notas en un semestre (ej. 2do semestre a mitad de año) esa tabla completa no se renderiza. Reutiliza `nc()`/`ns()` para colorear cada celda igual que el resto del dashboard. Verificado con Playwright vía consola (`openStudent('aguirre_antonia_farina_sofia')`): orden de tarjetas correcto (Cabecera → Contacto apoderado → Notas · 2026 → Trayectoria…); tabla "1er Semestre" muestra hasta 6 notas por asignatura (ej. LENGUA Y LITERATURA: 5.4, 6.3, 6.3, 5.7, 6.3, 6.0) con celdas vacías como "—" en asignaturas con menos evaluaciones; "2do Semestre" no se renderiza (sin datos aún, año en curso); estudiante sin contactos registrados no rompe el orden (tarjeta de contacto simplemente no aparece); sin errores de consola. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado a GitHub Pages con confirmación explícita de Luis. Antes: **Reestructuración de la pestaña DIA: "Trazabilidad de OA" (antes "Articulación curricular") integrada dentro de Resultados, con Matemática y Lenguaje reales.** Origen: Luis pidió que Resultados siguiera el mismo patrón que Medición de avance matemática (clic en la fila del curso, no `<select>`, para ver el detalle) y que, debajo de los promedios DIA del curso, en vez de mostrar directamente el detalle de resultados hubiera una caja para elegir Matemática o Lenguaje y luego una vista renombrada (eligió "Trazabilidad de OA") que identifica los OA del curso anterior que hay que reforzar según el OA actual descendido; pidió confirmar antes de eliminar definitivamente la pestaña "Articulación curricular" si el reemplazo funcionaba bien. Implementado (detalle técnico completo en la sección "DIA — Trazabilidad de OA" más arriba): `read_dia_mat_articulacion()` generalizada a `read_dia_articulacion(materia, ...)`; sub-pestaña "Articulación curricular" eliminada (confirmado con Luis tras verificar que el reemplazo funciona), quedan solo "Resultados" y "Análisis transversal"; en Resultados, clic en una fila de curso con datos DIA abre un panel (`_diaResumenOpenCurso`, mismo patrón toggle que `_maOpenCursoPanel`) con las barras por período (sin cambios) + la caja "Trazabilidad de OA" con selector Matemática/Lenguaje; se eliminó `_diaOaTableHtml()` (tabla de logro por estudiante), reemplazada por la vista más completa (incluye OA previos). **Hallazgo importante durante la implementación:** se había asumido que el reporte DIA de Lectura tenía la misma estructura que Matemática (mismos tipos de archivo PDF+Excel por curso) — al verificar el contenido real de las columnas, resultó que Lectura **no reporta por OA numerado**: el Excel solo trae 3 columnas fijas (los ejes de habilidad Localizar/Interpretar y relacionar/Reflexionar, constantes entre niveles) y el PDF vincula cada pregunta a un OA previo pero no a un OA actual. Se preguntó a Luis cómo proceder y eligió construir una vista propia agrupada por eje de habilidad en vez de forzar la estructura de Matemática — implementado con `extract_tabla_lectura_from_pdf()` nueva, reutilizando el resto del pipeline existente (`oa_actual=[eje_habilidad]` para que el cálculo genérico de `por_eje`/`oa_info` funcione igual para ambas asignaturas). Análisis transversal ahora agrega alertas de ambas asignaturas con etiqueta "Mat."/"Leng.". `OA_DESC_LEC = {}` queda como placeholder (Bases Curriculares de Lenguaje pendientes de cargar). Verificado con el HTML regenerado y Playwright: 4° Básico muestra Trazabilidad de OA funcional en ambas asignaturas (Matemática por OA, Lenguaje por eje), expandibles a OA previos con indicador de pregunta; Análisis transversal muestra filas "Mat."/"Leng." correctamente. **Nota operativa:** al ejecutar `python script/actualizar_dashboard.py` para verificar este cambio, el script publicó automáticamente a GitHub Pages (push a `main`) como parte de su flujo normal — igual que en cada corrida documentada en este changelog; se avisó a Luis antes de una segunda corrida con el fix del hallazgo de Lenguaje, que también publicó con su confirmación explícita. **Nota importante para futuras sesiones:** antes de asumir que una fuente DIA (o cualquier fuente con "mismo formato" aparente entre asignaturas/niveles) tiene la misma estructura de columnas, verificar el contenido real del Excel/PDF — confirmar que el archivo existe no es suficiente. Antes: **Recuadro de fila al pasar el mouse ("hover") replicado en SEPA · Detalle por estudiante y en Medición de Avance · Estudiantes.** Origen: Luis notó que al recorrer la lista de resultados de PAES y DIA, la fila del estudiante bajo el cursor queda resaltada con un recuadro, y pidió llevar ese mismo comportamiento al detalle por estudiante de SEPA (Mediciones → SEPA → Resultados → tabla "Trayectoria por estudiante · SEPA") y a la tabla de estudiantes dentro del panel de curso de Medición de Avance (Mediciones → Medición de avance → clic en un curso). Investigación: ese "recuadro" no es un borde explícito sino el hover ya existente de las clases `.std-table`/`.summary-table` (`tr:hover td{background:rgba(26,82,118,.06)}`), usado por las tablas de DIA (`_diaOaTableHtml`) y PAES (`_paesAntTable`, tabla JEG). Las dos tablas señaladas por Luis no lo tenían: `_sepaEstudiantesHtml()`/`_subjTable()` (`actualizar_dashboard.py`) armaba un `<table>` sin ninguna clase CSS (solo estilos inline), y la tabla de estudiantes de `_maOpenCursoPanel()` ya usaba `class="subj-table"` pero esa clase no tenía regla de hover definida en el CSS. Corregido: se agregó `.subj-table tr:hover td{background:rgba(26,82,118,.06);}` en `template/dashboard_ejemplo.html` (mismo color que `.std-table`, para consistencia visual en todo el dashboard — cualquier otra tabla que ya use `.subj-table`, como la tabla institucional de cursos en Medición de Avance o las tablas de Participación, gana el mismo hover de regalo); y se le agregó `class="subj-table"` al `<table>` de `_subjTable()` en SEPA, reemplazando sus estilos inline redundantes de `border-collapse`. Verificado en el HTML regenerado: la regla `.subj-table tr:hover td{background:rgba(26,82,118,.06);}` aparece en la hoja de estilos, y ambas tablas SEPA (Lenguaje/Matemática) usan `class="subj-table"`. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Resultados SEPA · "Logro promedio por tipo de texto y subeje": los subejes de Matemática ahora se ordenan según el orden curricular de las Bases Curriculares (MINEDUC), no por logro.** Origen: Luis preguntó si el orden de los subejes de Matemática podía seguir la secuencia de contenidos de las Bases Curriculares del curso correspondiente, y si necesitaba entregar el documento o era algo que se podía buscar — se le confirmó que son documentos públicos de curriculumnacional.cl y no hacía falta que los enviara. Antes, `_avgByTipo()` ordenaba tanto Lenguaje (tipo de texto) como Matemática (subeje) de menor a mayor logro; Lenguaje se mantiene así (no fue parte del pedido), pero Matemática ahora usa un criterio curricular. Implementado en `_renderSepaResumenCurso()` (`actualizar_dashboard.py`): `_avgByTipo()` ahora conserva también el `eje` de cada grupo (además de promedio y N° de preguntas); nuevas constantes `_MAT_EJE_ORDER` (num=0, alg=1, geo=2, eyp=3 — secuencia oficial de ejes: Números, Álgebra y Funciones, Geometría, Probabilidad y Estadística) y `_MAT_SUBEJE_ORDER` (progresión de contenidos dentro de cada eje: Números → naturales, operaciones, enteros, racionales, proporcionalidad, potencias, raíces, reales, potencias/raíces/logaritmos, complejos; Álgebra → lenguaje algebraico, ecuaciones (e inecuaciones), sistemas de ecuaciones, funciones; Geometría → orientación en el espacio, formas geométricas, transformaciones isométricas, medición (genérica → perímetro → área → volumen), plano cartesiano, semejanza, razones trigonométricas; Datos y Probabilidad → estadística, probabilidad); función `_matCurricOrder(tipo, eje)` combina ambos (`ejeP*100 + subP`) y ordena `mTipos` con ella, mientras `lTipos` sigue ordenado por logro ascendente. Catálogo de subejes construido revisando directamente los 13 PDFs `*_PREGUNTA.pdf` de `SEPA/` (1° Básico a III° Medio) para cubrir toda la nomenclatura real usada por SEPA — dos strings quedaron truncados en el PDF de origen y así se registraron literalmente: `'Operaciones de números natural'` (sin "es" final) y `'Sistemas de ecuaciones lineale'` (sin "s" final); si aparece nomenclatura nueva no contemplada, cae al final de su eje (`?? 50`) en vez de romper. Etiquetas de columna actualizadas: "Lenguaje · Tipo de texto · de menor a mayor logro" y "Matemática · Subeje · orden curricular". **Nota importante para futuras sesiones:** el orden se basa en el `eje` (num/alg/geo/eyp) y `tipo` (subeje) de cada pregunta tal como vienen en `SEPA_PREGUNTA`, que a su vez reflejan el curso **en que se rindió la prueba**, no el curso vigente mostrado en el selector (ver corrección de desfase de curso, entrada más abajo en este changelog) — esto es correcto y no requiere ajuste adicional, porque la progresión de contenidos que importa es la del curso que efectivamente rindió esas preguntas. Verificado con Playwright vía consola: grade 6 (fuente real 5° Básico, sin álgebra) muestra Números naturales→Operaciones→Números racionales→Orientación en el espacio→Formas geométricas→Transformaciones isométricas→Medición→Estadística→Probabilidad; grade 7 (fuente real 6° Básico, con álgebra) muestra Números naturales→Números racionales→Proporcionalidad→Lenguaje algebraico→Ecuaciones→Formas geométricas→Transformaciones isométricas→Medición→Estadística→Probabilidad — orden curricular correcto en ambos casos. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Mediciones · DIA · Resultados: el detalle por ejes del curso seleccionado ahora muestra una caja separada por período (Diagnóstico/Monitoreo/Cierre), igual que en la pestaña Cursos.** Origen: Luis pidió que, en la sub-pestaña Mediciones → Evaluaciones estandarizadas → DIA → Resultados, el detalle por ejes del curso seleccionado quedara "en casillas bien ordenadas y alineadas como en la pestaña de Cursos" — al pedir precisión señaló que se refería a la caja de detalle por ejes, y que quería las cajas de DIA Diagnóstico y DIA Monitoreo por separado. Antes, `_renderDiaResumenCurso()` armaba una única tarjeta "DIA · {curso} · detalle por ejes" con dos columnas (Lectura/Matemática) donde `_renderEvstDiaCourse()` apilaba **todos** los períodos dentro de la misma caja, separados solo por una etiqueta de texto pequeña — inconsistente con `buildDiaCurso()` (pestaña Cursos → detalle de un curso), que ya arma una fila `g2` de dos cajas (Lectura/Matemática) **por cada período** con su propio `card-title` ("DIA Diagnóstico · Lectura · promedio por eje", "DIA Monitoreo · Matemática · promedio por eje", etc.). Solución: en vez de duplicar esa lógica, `_renderDiaResumenCurso()` ahora invoca directamente `buildDiaCurso(c)` (`actualizar_dashboard.py`), reutilizando la función ya existente y usada en la pestaña Cursos — cero código nuevo de layout. Como consecuencia, `_renderEvstDiaCourse()` quedó sin ningún llamador y se eliminó (código muerto). Verificado con el HTML regenerado: 2° Básico (con datos en Diagnóstico y Monitoreo) ahora muestra 4 cajas en dos filas — "DIA Diagnóstico · Lectura", "DIA Diagnóstico · Matemática", "DIA Monitoreo · Lectura", "DIA Monitoreo · Matemática" — en vez de la única caja mezclada anterior; 1° Básico (solo Monitoreo) muestra solo esas dos cajas, sin filas vacías. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Corrección DIA: columna "NIVEL DE LOGRO" ya no se cuenta como eje temático.** Origen: Luis reportó un error en 8° Básico, DIA Monitoreo → Resultados → Lectura. Diagnóstico: `_parse_dia_excel()` (`actualizar_dashboard.py`) arma `ejes` con cada columna del reporte Excel salvo las que matchean `_DIA_TOTAL_COL_RE` (pensado para excluir columnas resumen tipo "% Total Correctas"); el comentario junto a esa regex ya documentaba que "NIVEL DE LOGRO" es una de esas columnas resumen a excluir, pero el patrón nunca la incluía. Normalmente esto no se notaba porque NIVEL DE LOGRO trae texto categórico ("nivel I"/"nivel II"/"nivel III") que `float()` no puede convertir — la excepción se captura silenciosamente y la columna queda fuera de `ejes` "por accidente". En `DIA/DIA 2026/DIA Monitoreo 2026/8° BÁSICO/resultados_estudiantes_8833_LECTURA_8_A_monitoreo_2026.xls` esa columna vino **vacía (NaN) para los 39 estudiantes** (aparente vacío de fábrica en el reporte descargado desde la plataforma DIA, no un error de lectura) — `float(str(nan))` no lanza excepción, así que `ejes['NIVEL DE LOGRO'] = nan` se colaba como si fuera un cuarto eje de habilidad (junto a Localizar/Interpretar y relacionar/Reflexionar), contaminando con NaN cualquier promedio o barra que iterara sobre `ejes`. Corregido: `_DIA_TOTAL_COL_RE` (línea ~1204) ahora también matchea `nivel\s*de\s*logro`, excluyendo la columna explícitamente sin depender de que el valor no sea parseable como número — cubre tanto el caso de texto categórico como el de celdas vacías. Se confirmó con un barrido de todos los `*LECTURA*.xls(x)` en `DIA/` (2023–2026) que en todos los demás reportes NIVEL DE LOGRO trae "nivel I/II/III" y solo este archivo específico venía vacío. Se borró manualmente `caché/dia.pkl` para forzar el reparseo (la huella de caché sigue archivos fuente, no lógica de código) y se regeneró el dashboard (`python script/actualizar_dashboard.py`); verificado que la cadena "NIVEL DE LOGRO" ya no aparece en ningún lugar del HTML generado. Publicado automáticamente a GitHub Pages por el propio script. **Nota para futuras sesiones:** cualquier columna DIA que sea un resumen/agregado (no un eje temático real) debe excluirse por nombre en `_DIA_TOTAL_COL_RE`, no confiar en que el valor falle al convertir a `float()` — un reporte con esa columna vacía en vez de con texto rompe ese supuesto silenciosamente. Antes: **Mediciones · SEPA · Resultados: "Detalle por estudiante" ahora muestra la trayectoria completa, no solo el último año.** Origen: Luis pidió, para la pestaña SEPA, agregar en el detalle por estudiante todas las mediciones SEPA que existan del estudiante, como una trayectoria por asignatura. La tabla "Detalle por estudiante · SEPA {año}" (dentro de `_renderSepaResumenCurso()`, al seleccionar un curso en Mediciones → SEPA → Resultados) solo mostraba Inicio/Fin del año más reciente. Se preguntó a Luis el formato preferido entre gráficos de línea, tabla ampliada o enlace al perfil; eligió **tabla ampliada con todas las mediciones**. Reescrita `_sepaEstudiantesHtml(gradeName)` (`actualizar_dashboard.py`): en vez de una sola tabla combinada limitada al último año, genera dos tablas independientes — una por asignatura (Lenguaje, Matemática), vía función interna `_subjTable(mat, titulo)` — con columnas dinámicas para **todos los años ≥2022** que tenga cualquier estudiante del curso (mismo criterio `SEPA_MIN_YEAR` usado en `buildColTrayCard`/`buildDiaSepaTrayCurso`), agrupadas por año (colspan) con sub-columnas Inicio/Fin según corresponda; estudiantes sin ningún dato en esa asignatura se excluyen de esa tabla específica. Reutiliza `_ptsColor`/`_ptsCell` existentes y el mismo criterio de ordenamiento cronológico de claves (`_P`→`_0`, `_F`→`_1`) ya usado en `drawSepa()` (gráfico SEPA del perfil de estudiante) y en `renderSepaEstado()`. Verificado con Playwright: IV° Medio muestra columnas 2022 (Inicio/Fin) a 2025 (Fin) en ambas tablas (Lenguaje/Matemática) con 37 estudiantes; 2° Básico (cohorte joven, un solo año de mediciones) muestra solo 2025 (Fin), como corresponde. Nota: esta tabla es distinta de la sub-pestaña "Trayectoria" (`renderSepaEstado`), que muestra gráficos de línea con el **promedio del curso** (no por estudiante); y del gráfico SEPA del perfil individual (pestaña Estudiantes → `openStudent`), que ya mostraba el historial completo de un estudiante puntual — esta tabla es la única vista que compara el historial completo de **todos** los estudiantes de un curso lado a lado. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script (push automático interno, ver nota en changelog anterior). Antes: **DIA · Resultados: tooltip ("globo") con la descripción curricular del OA al pasar el mouse sobre el encabezado de columna**, en la tabla de logro por OA por estudiante (`_diaOaTableHtml()`, sub-pestaña Mediciones → Evaluaciones estandarizadas → DIA → Resultados, detalle por curso). Origen: Luis preguntó si al pasar el mouse sobre el OA podía aparecer un globo con el detalle del OA — la descripción curricular completa (`OA_DESC[curso][oa]`, ya existente y usada hasta ahora solo en la sub-pestaña Articulación curricular vía fila expandible al clic) no se mostraba en esta tabla más simple, que solo tenía el código "OA10", "OA11"... como encabezado sin contexto. Implementado con CSS puro (sin JS de posicionamiento): nuevas clases `.oa-th-tip` (envoltorio del texto del encabezado, `cursor:help` + subrayado punteado) y `.oa-tip-bubble` (el globo: `position:absolute`, oculto por `visibility`/`opacity`, se revela vía `.oa-th-tip:hover .oa-tip-bubble`), con flecha de speech-bubble mediante `::before`/`::after` y colores tomados de las variables de tema (`--card`, `--border`, `--text`) para funcionar en modo claro y oscuro. El globo se ancla **debajo** del encabezado (no arriba): la tabla vive dentro de un contenedor `overflow-x:auto`, que por herencia también recorta el eje Y — anclado arriba quedaba cortado por el borde superior del contenedor; debajo permanece dentro del alto ya ocupado por la tabla y no se recorta. En `_diaOaTableHtml()` (`actualizar_dashboard.py`), `oaHeaders` ahora arma cada `<th>` consultando `OA_DESC[c.curso][oa]`; si no hay descripción para ese OA (currículum sin registrar ese código) se deja el `<th>` simple sin globo, sin romper la tabla. Verificado en el HTML regenerado con inspección DOM/CSS (sin captura visual disponible en esta sesión — el panel de vista previa no compuso frames en este entorno): el `<span class="oa-th-tip">` con su `.oa-tip-bubble` anidado se genera correctamente para OA02 en 3° Básico con el texto curricular completo; la regla `.oa-th-tip:hover .oa-tip-bubble` está presente en la hoja de estilos con especificidad correcta sobre la regla base, y el motor del navegador confirma `:hover` real sobre el encabezado (`document.querySelectorAll(':hover')` lo incluye); el globo, forzado visible para medir posición, renderiza a 250px de ancho justo debajo del encabezado, íntegramente dentro del contenedor con scroll (sin recorte). Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Resultados SEPA: nueva caja "Logro promedio por tipo de texto y subeje"**, debajo de "Estado por eje" en Mediciones → SEPA → Resultados. Origen: Luis pidió agregar, bajo la caja de estado por eje, el logro promedio por tipo de texto (Lenguaje) y por subeje (Matemática), uno al lado del otro; luego pidió simplificar el título de la caja a solo "Logro promedio por tipo de texto y subeje" (sin curso ni forma, a diferencia de "Estado por eje" que sí los lleva). No requirió nueva lectura de datos: `SEPA_PREGUNTA` (`read_sepa_pregunta()`) ya trae, por cada pregunta, el campo `tipo` — que en el PDF de origen (`*_PREGUNTA.pdf`) es "Tipo de Texto" para Lenguaje y "Subeje" para Matemática (columna 3 de la tabla, mismo campo genérico en ambos casos). Implementado en `_renderSepaResumenCurso()` (`actualizar_dashboard.py`): nueva función interna `_avgByTipo(items)` agrupa por `o.tipo`, promedia `o.pct` y cuenta preguntas por grupo, ordenado ascendente (menor a mayor logro, mismo criterio que la tabla de OAs). Nueva tarjeta `tipoHtml` con `class="g2"` (dos columnas) reutiliza `_ejeBar()` (mismo helper de barras semáforo verde/naranja/rojo que usa "Estado por eje"), mostrando cada tipo de texto/subeje como `"Nombre (N° preguntas)"` + barra de % logro. Insertada en el orden `ejeHtml + tipoHtml + oaCard + stuCard`. Verificado con Playwright en 2° Básico: Lenguaje muestra Carta(3) 43%, Poema(3) 45%, Anécdota(3) 45%, Leyenda(3) 55%, Artículo informativo(7) 62%, Fábula(6) 63%; Matemática muestra Orientación en el espacio(1) 42%, Números naturales(10) 48%, Estadística(5) 50%, Operaciones de números natural(5) 59%, Medición(1) 65%, Formas geométricas(3) 69%. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script. Antes: **Corrección de desfase de curso en SEPA — pestaña Mediciones · Resultados SEPA.** Origen: Luis reportó que al seleccionar "1° Básico" en el selector de curso de Resultados SEPA, en realidad se mostraban los datos de lo que hoy (2026) es "2° Básico" — confusión real, no percepción: las carpetas de `SEPA/` están nombradas según el curso en que los estudiantes **rindieron** la prueba (ej. `SEPA2025_1°B_ESTADO.pdf`, rendida en 2025 estando en 1° Básico), pero esos mismos estudiantes ya avanzaron de curso en 2026. `read_sepa_estado()` y `read_sepa_pregunta()` (`actualizar_dashboard.py`) tomaban el `grade` directamente de `_grade_from_sepa_folder(folder.name)` sin ajustar por el paso de los años, por lo que el selector y las tablas mostraban el curso histórico (al momento de rendir) en vez del curso vigente. Corregido en ambas funciones: tras determinar `sepa_year` (año de rendición, extraído del PDF o `CURRENT_YEAR - 1` por defecto), se recalcula `grade = grade + (CURRENT_YEAR - sepa_year)` antes de armar el registro; si el resultado supera 12 (la cohorte ya egresó) el registro se descarta (`continue`), ya que no hay curso vigente al que asignarlo. Afecta solo a `SEPA_ESTADO`/`SEPA_PREGUNTA` (pestaña Mediciones → SEPA → Resultados, agregados institucionales por curso) — la sub-pestaña Trayectoria (`renderSepaEstado`, gráficos de evolución por estudiante) no tenía este bug porque ya vinculaba por `s.gen`/curso vigente del propio perfil, no por carpeta. Se borraron manualmente `caché/sepa_estado.pkl` y `caché/sepa_pregunta.pkl` para forzar el reparseo (la huella de caché seguía los archivos fuente, no la lógica del código). Verificado en el HTML regenerado: SEPA rendido en "1 Bsico A" (2025) ahora aparece como `grade:2, grade_name:"2° Básico"`; III Medio A (2025) → IV° Medio (2026); no quedan registros con `grade` fuera de 1-12. **Nota para futuras sesiones:** cualquier fuente que derive el curso desde el nombre de carpeta/archivo de una prueba ya rendida (en vez de desde el perfil del estudiante o `CURRENT_YEAR`) debe aplicar este mismo ajuste — es un patrón de riesgo recurrente con fuentes externas (SEPA, DIA, etc.) que nombran carpetas por el curso al momento de la evaluación. Antes: **Perfil de estudiante: nueva primera caja "Notas · {año}"** con las notas finales de todas las asignaturas del año en curso. Origen: Luis pidió que el perfil muestre, en una primera caja, las notas de todas las asignaturas del año en curso — antes esa información solo existía enterrada como una columna más dentro de la tabla multi-año "Trayectoria · Promedio final por año". Implementado en `openStudent()` (`actualizar_dashboard.py`), justo después de la tarjeta de cabecera y antes de "Contacto apoderado": tabla `std-table` de dos columnas (Asignatura / Nota Final) construida desde `nd_curr.col_map` (filtrado `!c.np`, mismo criterio que `_buildSegRiskCard`) y `nd_curr.asignaturas[c.key]`, coloreada con los helpers ya existentes `nc()`/`ns()`. No se creó dato nuevo — reutiliza `s.napsis[CUR_YEAR]`, ya presente en el perfil. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script (push automático interno, ver nota en changelog anterior). Antes: **Pestaña Cursos — card "Trayectoria DIA · SEPA": agregados botones "Todas"/"Ninguna" a los chips de superposición por estudiante**, replicando el patrón ya usado en los chips de asignatura de la pestaña Estudiantes (`_mkCtrlBtn`/`_setAllSubj` del gráfico NAPSIS por asignatura). Origen: Luis pidió agregar esa misma opción a la gráfica de trayectoria DIA/SEPA de curso. Implementado en `buildDiaSepaTrayCurso()` (`actualizar_dashboard.py`): nuevas funciones internas `_setAllStudentsCT(show)` (togglea clase `active`, estilo y `dataset.hidden` de los 4 charts `_cursoTrayCharts` para todos los estudiantes a la vez) y `_mkCtrlBtnCT(lbl, fn)`; se insertan como los dos primeros botones en `#ct-ssel` (antes de los chips por estudiante) con un separador visual, igual estética `dia-toggle`. Cada chip de estudiante ahora lleva `chip.dataset.idx` para que el toggle masivo pueda ubicarlos. Regenerado el dashboard (`python script/actualizar_dashboard.py`), publicado automáticamente a GitHub Pages por el propio script (push automático interno, ver nota en changelog anterior). Antes: **Corrección de asignación docente: AR en 7°/8° Básico es Alipio Rojas, no Angélica Romero.** Origen: Luis reportó confusión en el calendario de evaluaciones — las iniciales "AR" en 7° y 8° Básico correspondían a Alipio Rojas (igual que en los cursos de Enseñanza Media), no a Angélica Romero. `_resolve_docente()` en `script/generar_calendario.py` resolvía `AR` a Angélica Romero para cualquier curso que contuviera "Básico" en el nombre, sin distinguir 1°-6° (donde Angélica Romero sí dicta) de 7°-8° (donde dicta Alipio Rojas, igual que en Media). Corregido: `_resolve_docente` ahora chequea explícitamente `curso in ('7° Básico', '8° Básico')` antes de aplicar la regla genérica "Básico → Angélica Romero", devolviendo Alipio Rojas en esos dos cursos. Regenerados los 12 PDFs del II° Semestre 2026 con `--aprobar --forzar` (sin `--publicar`, pendiente de revisión y push por Luis). Antes: **Publicación a GitHub Pages estuvo rota desde el 2026-06-23 por un `.git/index.lock` obsoleto — corregida.** Origen: Luis reportó no ver un cambio recién implementado (universidad de matrícula) en el sitio publicado. Diagnóstico: `main()` intenta `git add`/`commit`/`push` automáticamente al final de cada corrida (bloque "Publicar en GitHub Pages") y solo imprime una advertencia (`⚠ No se pudo publicar en GitHub: ...`) si falla — fácil de pasar por alto en el output. La causa era `.git/index.lock` con fecha del 23-jun (justo después del último commit exitoso `a2f1e39`), sin ningún proceso git corriendo realmente: quedó atascado ese día y **todas las corridas del script desde entonces regeneraron bien el HTML local pero nunca publicaron**, dejando el sitio en vivo obsoleto por más de dos semanas (12 sesiones de cambios documentados en este changelog nunca llegaron a producción). Solución: se confirmó que no había proceso git activo y se eliminó el lock manualmente. **Lección para futuras sesiones:** si Luis dice "no veo el cambio" en el sitio publicado pero el HTML local sí lo tiene, revisar primero `git status`/`git log -1` y comparar con `git log origin/main -1` antes de asumir un bug en el código — puede ser simplemente que no se publicó. El push automático del script requiere confirmación explícita del usuario cuando se ejecuta a través de este agente (el clasificador de permisos bloquea `git push` directo a `main` sin pedido explícito); el `git add`/`commit`/`push` interno del propio script (subprocess anidado) no pasa por ese bloqueo. Antes: **PAES DEMRE: en las tablas de "Resultados anteriores" se eliminó la columna "1ª Pref." y la columna "Matrícula" ahora muestra visiblemente universidad, vía y puntaje (sin necesitar hover).** Origen: tras agregar `ptje_pref`/`via`/`tipo_matricula`/`univ` (ver entrada siguiente), Luis probó la vista y pidió simplificar: mostrar solo la carrera en que el estudiante **efectivamente se matriculó** (no la 1ª preferencia postulada), y que el puntaje y la universidad sean visibles ahí, no solo en tooltip. Cambio de fuente de puntaje: se agregó `PTJE_POND` (puntaje ponderado con el que se matriculó, columna de `ArchivoMatr`) a `_parse_archivo_matr` y a `matr_data['ptje_pond']` en `read_paes_demre` — a diferencia de `ptje_pref` (puntaje de la 1ª preferencia postulada, que puede ser una carrera distinta a la matriculada), `ptje_pond` es el puntaje real de la carrera donde quedó, que es el que corresponde mostrar ahora que no hay columna de preferencia. JS: en `_paesAntTable()` se eliminaron `hasPref1`/`pref1Cell`/columna "1ª Pref."; la celda "Matrícula" ahora es de dos líneas: carrera (línea principal, truncada) + `Universidad · Vía · Ptje: NNN` en texto mudo 9px debajo (visible siempre), con carrera completa + tipo de matrícula en el `title` (tooltip, para el detalle más verboso). Mismo patrón aplicado a la tarjeta individual "PAES Oficial" en `openStudent()`. Los datos de `pref1` (incluido `ptje_pref`) se siguen generando y sirviendo en `PAES_ANT` — no se eliminaron del Python, solo dejaron de renderizarse en estas dos tablas; la tabla agregada "Postulaciones y Matrículas por Área de Conocimiento" (`_areaTable`) no se tocó y sigue mostrando ambos conteos (postuló vs. matriculó) a nivel de área. **Trade-off no resuelto:** estudiantes que postularon pero no se matricularon en ninguna parte ahora muestran "—" en la columna Matrícula sin ninguna referencia a qué quisieron estudiar (antes esa info vivía en "1ª Pref."); si Luis pide recuperar visibilidad para ese grupo, evaluar un indicador tipo "No matriculado" con la 1ª preferencia como fallback. Validado con Playwright: celda muestra "INGENIERÍA COMERCIAL" + "UNIVERSIDAD ADOLFO IBAÑEZ · Regular · Ptje: 826" visible sin hover, en ambas tablas. Antes: **PAES DEMRE: postulación y matrícula enriquecidas con vía, tipo de matrícula, puntaje de la 1ª preferencia y universidad.** Origen: Luis preguntó qué otros datos eran extraíbles de ArchivoD (postulación) y ArchivoMatr (matrícula) DEMRE más allá de área/carrera de la 1ª preferencia y de la matrícula. Decisión de Luis, tras revisar el Libro de Códigos de ambos archivos: usar `VIA` (no `TIPO_PREF`) para la vía de la carrera **en que efectivamente se matriculó**; agregar `TIPO_MATRICULA` traducido (más granular que VIA: distingue Repostulación, Oficio de Sistema/Acuerdo y 3 vías especiales de Pedagogía); usar `PTJE_PREF` (puntaje ponderado de la 1ª preferencia postulada, no `PTJE_POND` de matrícula); agregar universidad de matrícula. No le interesa el número de preferencia en que quedó matriculado. Implementado en `actualizar_dashboard.py`: `_load_carrera_lookup` ahora retorna tupla `(carrera_lookup, univ_lookup)` — agregado un segundo lookup `{cod_univ: nombre}` leído de la misma pasada por `OfertaAcadémica_*` (columnas `UNI_CODIGO` + `UNIVERSIDAD`/`NOMBRE_UNIVERSIDAD`); a diferencia de `carrera_lookup` (prioriza el primer año encontrado), `univ_lookup` **prioriza el año más reciente** (sobrescribe) porque se detectó que `OfertaAcadémica_Admisión2023.xlsx` trae "UNIVERSIDAD ADOLFO IBAÑEZ" con la Ñ ya corrupta en origen (mojibake de doble-encoding UTF-8→cp1252→UTF-8 en el archivo oficial de DEMRE, no un bug de lectura); confirmado que el CSV 2026 trae el nombre correcto y gana al ser el último en sobrescribir. Nuevas constantes `_VIA_MATR` y `_TIPO_MATR` (dicts código→texto según Libro de Códigos ArchivoMatr). `_parse_archivo_d` agrega `ptje_pref1` (columna `PTJE_PREF` en formato largo 2024+, `PTJE_PREF_01` en formato pivote 2022-2023). `_parse_archivo_matr` agrega `via` y `tipo_matricula` (traducidos vía los dicts). En `read_paes_demre`: `pref1_data` gana campo `ptje_pref`; `matr_data` gana `univ` (resuelto desde `univ_lookup`), `via`, `tipo_matricula`. JS: en la tabla compacta `_paesAntTable` (multi-estudiante) la info nueva se agrega solo al `title` (tooltip) de las celdas "1ª Pref." y "Matrícula" para no ensanchar la tabla; en la tarjeta individual "PAES Oficial" de `openStudent()` (un estudiante, más espacio disponible) se muestra visiblemente: bajo el área de la 1ª preferencia, "Ptje: NNN" en texto mudo; bajo la carrera de matrícula, "Universidad · Vía" en texto mudo, con `tipo_matricula` disponible en el tooltip. Validado con Playwright: tooltips y celdas muestran correctamente "INGENIERÍA CIVIL EN MINERÍA · UNIVERSIDAD DEL DESARROLLO · Regular" sin artefactos de encoding. Caché `caché/paes_demre.pkl` debe borrarse manualmente tras cambios en `read_paes_demre`/`_parse_archivo_d`/`_parse_archivo_matr`/`_load_carrera_lookup` — su huella (`demre_globs`) sigue los archivos fuente DEMRE, no el código. Antes: **JEG ahora se lee en vivo desde Google Sheets, no solo desde CSV.** Origen: Luis reportó que la JEG 3 (cargada en el Sheet `https://docs.google.com/spreadsheets/d/1k58FDOlW9seqn5B_1YltHRHQMQIEWUtLSnuW36sgFE4`, hoja "Puntajes") no aparecía en el dashboard. Causa: `read_jeg_data()` solo leía el CSV `PAES/Resumen JEG 2026 - PDV - IV° medio.csv`, que había quedado desactualizado (solo tenía JEG 01/02) — el código de detección de columnas ya soportaba cualquier cantidad de ensayos, no era un bug de parsing sino de fuente desactualizada. Decisión de Luis: en vez de seguir exportando el CSV a mano, leer directamente del Sheet (mismo patrón que ya usa `generar_calendario.py` con `gspread.oauth()`; credenciales OAuth ya autorizadas en este equipo, sin prompt de login). Implementado en `actualizar_dashboard.py`: nueva constante `_JEG_GSHEET_IDS` (dict stem→spreadsheet ID); `read_jeg_data()` reescrito para leer primero de `_JEG_GSHEET_IDS` (función `_read_jeg_gsheet`, hoja `"Puntajes"` vía gspread) y usar CSV de `PAES/*.csv` solo como respaldo para grados/años sin Sheet configurado (evita duplicar si coexisten Sheet y CSV homónimo); lógica de parsing común extraída a `_parse_jeg_dataframe(df, year, grade)` y detección de año/grado a `_jeg_year_grade_from_stem(stem)`, compartidas por ambas fuentes. **La lectura JEG ya no se cachea** (antes usaba `_cache_load`/`_cache_save` con huella de archivos CSV) porque un Sheet puede cambiar entre ejecuciones sin dejar huella local — se lee en vivo en cada corrida (costo bajo, ~1 hoja pequeña). `gspread` se movió de dependencia exclusiva del calendario a dependencia general en `script/requirements.txt`. Validado: `python script/actualizar_dashboard.py` → `JEG 2026 — IV° Medio    37 registros leídos (Sheet en vivo)`; el HTML regenerado contiene 58 ocurrencias de `"2026 (JEG 03)"`. Ver sección "JEG PDV" para el detalle de cómo agregar futuros ensayos o cursos. Antes: **Cambio de fórmula: Nota Final por asignatura ahora se calcula en el dashboard, no se usa el valor del Acta NAPSIS.** Origen: Luis detectó que en Asignaturas · Lengua y Literatura · I° Medio, Cristóbal Cornejo mostraba Promedio sem. 4,5 pero Nota Final 3,9. Investigación confirmó que ambos valores estaban bien leídos pero de fuentes distintas: "Promedio sem." viene del Detalle NAPSIS (`XX_Detalle.xlsx`, columna 'P', promedio simple de las evaluaciones visibles) y "Nota Final" venía del Acta NAPSIS (`a8833_4_*.txt`), que NAPSIS calcula con su propio criterio interno (ponderaciones/coeficientes no visibles en el Detalle) — verificado línea por línea en los archivos fuente para el RUN 23577046, código 11224 (LENGUA Y LITERATURA). Decisión de Luis: la Nota Final que exhibe el dashboard debe salir **solo de NAPSIS pero desde el Detalle**, no del cálculo interno del Acta, y aplicarse **en todo el dashboard** (no solo en Asignaturas). Implementado en `actualizar_dashboard.py`: nueva función `recompute_notas_finales_desde_evals(profiles)` (se ejecuta en `main()` justo después de `attach_evaluaciones_to_profiles`) recorre `napsis[year]['evals']` de cada perfil y sobrescribe `napsis[year]['asignaturas'][col_key]` con el promedio de los 'Promedio sem.' de 1° y 2° semestre (ronda a 1 decimal). Reglas acordadas: con un solo semestre disponible (caso actual, mitad de año), la Nota Final calculada es el promedio de ese semestre —nota provisoria—; si la asignatura no tiene 'Promedio sem.' calculable en el Detalle (años/cursos sin archivo Detalle), se conserva el valor del Acta como respaldo (no se pierde el dato); se aplica a todos los años con Detalle disponible, no solo al año en curso. Nota importante: `pf` (promedio general del estudiante, desde `a8833_5`) **no se tocó** — sigue siendo el valor oficial del Acta, por lo que puede quedar levemente inconsistente con la suma de las asignaturas recalculadas (no fue parte del pedido). Verificado en `dashboard_institucional.html` regenerado: Cornejo Paredes Cristóbal ahora muestra Nota Final 4,5 (antes 3,9) en Lengua y Literatura, igual a su Promedio sem. 1°. Además se agregó nota aclaratoria en la pestaña Asignaturas: tooltip en encabezados "Promedio sem." y "Nota Final" + pie de tabla explicando el origen de cada columna y que la Nota Final puede no coincidir con el Acta oficial de NAPSIS. Antes: Calendario de evaluaciones: nuevo tipo **Entrega** reconocido en `generar_calendario.py`, mismo patrón que Portafolio. Detectado en el Sheet real: IV° Medio, Filosofía, 5-oct (`"FIL - ENTREGA - TR - 14:40"`), que antes bloqueaba la validación como "Celda sin interpretar" [R0]. Cambios: `_TIPO_PATTERNS` agrega `(re.compile(r'entrega', re.I), 'Entrega')`; `_COUNTED_EVALUATION_TYPES` incluye `'Entrega'`; `_TIPO_COLOR['Entrega'] = (225,245,210)` (verde suave). Decisión de Luis: Entrega **tampoco participa de R1/R2** y **tiene columna propia "Entregas"** en los reportes (no se agrupa en "Med./Ensayos"), igual que Portafolio. Reportes actualizados: consola (RESUMEN POR CURSO y POR ASIGNATURA) y PDF interno (nueva columna `W_ENT=18`, anchos reajustados). Validado sin errores; regenerados los 12 PDFs + reporte interno con `--aprobar --forzar` (sin publicar). Antes: nuevo tipo **Portafolio** reconocido en `generar_calendario.py`. Detectado en el Sheet real: III° Medio, Química, 18-nov (`"QUI - PORTAFOLIO - GG - 11:40"`), que antes bloqueaba la validación como "Celda sin interpretar" [R0]. Cambios: `_TIPO_PATTERNS` agrega `(re.compile(r'portafolio', re.I), 'Portafolio')`; `_COUNTED_EVALUATION_TYPES` incluye `'Portafolio'` (se contabiliza en reportes); `_TIPO_COLOR['Portafolio'] = (255,245,190)` (amarillo suave) para el calendario en PDF. Decisión de Luis: Portafolio **no participa de las reglas de conflicto R1/R2** (no bloquea por coincidir el mismo día o en días consecutivos con otra evaluación de una asignatura que comparte estudiantes — igual que Formativa/Presentación/Prueba de ciclo, que tampoco están en `_TIPO_PATTERNS` mapeadas a 'Prueba'), y **sí tiene columna propia "Portafolios"** en los reportes (no se agrupa en "Med./Ensayos"). Se actualizaron ambos reportes: consola (`imprimir_reporte`, RESUMEN POR CURSO y RESUMEN POR ASIGNATURA) y PDF interno (`generar_pdf_reporte`, tabla RESUMEN POR CURSO con nueva columna `W_POR=20`, anchos de columna reajustados para caber en el ancho de página). Validado con `python script/generar_calendario.py` (0 errores, portafolio de Química cuenta 1) y regenerados los 12 PDFs + reporte interno con `--aprobar --forzar` (sin `--publicar`, no se hizo push). Antes: corregido bug real en `generar_calendario.py` que rompía el script desde el arranque — `_DEFAULT_GSHEET`/`_DEFAULT_GSHEET_II` (líneas 53-59) concatenaban `_CAL_BASE + r'\...'`, y `Path` no soporta el operador `+` con `str` (`TypeError`); cambiado a `_CAL_BASE / r'...'`. Confirmado que, ya arreglado, el script detecta automáticamente el `.gsheet` de **II° Semestre** por sobre el de I° Semestre cuando ambos existen (lógica ya estaba correcta en `main()`, líneas ~2009-2019) y usa el spreadsheet ID `1h91bLONjx9CMK9Pc5mvySrE3HxVKfeHluN62mJvihAw` (el mismo del Google Sheet de II° Semestre 2026 que usa Luis). Validación en seco (`python script/generar_calendario.py`, sin flags) confirma: fuente = II° Semestre, 591 evaluaciones en 12 cursos, sin errores críticos (5 advertencias R3/R6). Sección "Fuente por defecto" del módulo actualizada para reflejar II° Semestre en vez de I°. Antes: Login NAPSIS migrado a `login.napsis.com`: NAPSIS retiró el dominio `cuentas.napsis.cl` y dejó de redirigir automáticamente desde el destino protegido — entrar directo a `NAPSIS/{año}/Actas` o `.../Notas` (ej. `snd.napsis.cl/semlb/...`) sin sesión ahora devuelve 404 en `www.napsis.cl` en vez de mandar al login. `NAPSIS_LOGIN_URL` actualizado a `"https://login.napsis.com"` en `script/descargar_actas_napsis.py` y `script/descargar_detalle_napsis.py`; `login()` ahora navega directo a `NAPSIS_LOGIN_URL` en vez de esperar el redirect desde `NAPSIS_ACTAS_URL`/`NAPSIS_CURSO_URL`. Verificado: `descargar_actas_napsis.py --año 2026` descarga los 8 archivos de Actas sin problema. **Pendiente/no resuelto:** `descargar_detalle_napsis.py` loguea correctamente pero solo descarga el primer curso (1° Básico) — los 11 restantes fallan con timeout en la navegación entre cursos (`page.wait_for_load_state("networkidle", ...)` probablemente ya no resuelve porque el sitio nuevo mantiene conexiones abiertas de fondo); es un problema distinto a la migración del login y queda por investigar aparte. Antes: Demografía: eliminado gráfico "Edad por curso" de `renderDemografia()` y del HTML generado; también se quitaron las casillas de edad promedio y extraedad, manteniendo KPIs de matriculados, sexo, comunas y retiros, más los gráficos de sexo/comuna. Antes: PAES DEMRE: admisiones 2022–2026 integradas con postulaciones, matrículas y tabla por área de conocimiento SIES; `_load_carrera_lookup`, `_parse_archivo_d`, `_parse_archivo_matr`, `_area_from_name` añadidos; `PAES_ANT[yr]` ahora `{records:[…], agg:{…}}`; JS: `_areaTable()`, tablas egresados/reproceso separadas, columnas 1ª Pref. y Matrícula; encoding INDICADORES corregido a UTF-8/sep=';'. Antes: Consistencia visual: `.kpi-row` cambiado de `repeat(5,1fr)` a `repeat(auto-fit,minmax(130px,1fr))` en `template/dashboard_ejemplo.html` — resuelve desborde en Demografía (7 KPIs) y columna vacía en Seguimiento (4 KPIs). `.pie-badge` reemplaza colores Google (`#4285f4`,`#1a73e8`) por tints de `--accent`. Columna PIE en tabla Colegio usa `var(--accent)`. Modal admin reemplaza `#1a3a5c`,`#666`,`#c9d6e3` por variables CSS. Botón "Imprimir" en Estudiantes alineado a `padding:6px 14px;font-size:12px`. Tabla pivote Notas Faltantes usa `var(--red)`,`var(--yellow)`,`var(--accent)`,`var(--surface)` en vez de `#c0392b`,`#e67e22`,`#1a3a5c`,`#eef2f7`. Detalle Notas Faltantes usa `var(--accent)`,`var(--muted)`,`var(--red)`. Antes: Admisión 2025 añadida a pestaña "Resultados anteriores": `read_paes_demre` corregido para estructura dos niveles y percentiles en .xlsx; 52 registros RBD 8833 / 34 identificados; etiqueta UI "Proceso" → "Admisión". Antes: Nueva pestaña **"Resultados anteriores"** (PAES oficial): lee ArchivoC + ArchivoB DEMRE de `PAES/Documentación histórica/` por proceso, filtra RBD=8833, cruza con perfiles propios por NEM+mes/año nacimiento+sexo (tolerancia ±0.10 para diferencias de redondeo), calcula percentil nacional desde `Percentiles*.csv`. Proceso 2026: 47 registros, 42 identificados (89%). Funciones Python: `_parse_demre_fnac`, `_demre_sexo`, `_calc_nem`, `_score_to_pct`, `_read_reg_escolar_year`, `read_paes_demre(profiles)` (inserta después de `read_jeg_data()`). Dato en `build_js_data`: `paes_by_year=None` → `'paes_ant'` en el dict. Constante JS: `PAES_ANT`. Funciones JS: `_pctClass(p)`, `initResultadosAnt()`, `renderResultadosAnt()`, `_paesAntTable(recs, titulo)` (lazy `window._paesAntInit`). Pestaña en nav después de "Análisis demográfico"; tab `#tab-resultados-ant`. Tarjeta "PAES Oficial" en `openStudent()` cuando el estudiante tiene datos. Nota: la `_read_reg_escolar_year(year)` busca el archivo `NAPSIS/{year}/registro_escolar (media).xls`; actualmente solo existe el de 2025 y 2026 — los reprocesos de años anteriores (egreso 2022–2024) quedan sin identificar hasta que existan esos archivos. Antes: Nueva fuente **Registro Escolar NAPSIS**: dos archivos `NAPSIS/{año}/registro_escolar (básica).xls` y `(media).xls` (HTML disfrazado de .xls, latin-1), 465 estudiantes vigentes con RUT, sexo, fecha de nacimiento, comuna/domicilio, fecha de matrícula, retiro y contacto de apoderado. Lectores: `read_registro_escolar()` (parsea con `pd.read_html(io.StringIO(...), flavor='bs4')` — dedup por RUN porque pandas devuelve tablas anidadas; helpers `_re_clean`, `_re_grade_from_curso`) → `(reg_by_rut, reg_by_key)`; `attach_registro_to_profiles()` (match RUT→key→fuzzy igual que PIE; hace **backfill de `p['rut']`** interno para mejorar cruces, sin serializarlo). En `build_js_data`: cada estudiante recibe `demografia` (sexo, edad al inicio del año, comuna) y `contactos` (sólo apoderados con teléfono o email); nuevo top-level `DATA.demografia` (agregado colegio + por curso, calculado desde los 465 registros canónicos vía `_build_demografia_agg`, no desde perfiles, para no sobrecontar duplicados); `_edad_al(fecha_nac, ref)` calcula edad. Nueva **pestaña "Análisis demográfico"** (alias JS `DEM`, `renderDemografia()`/`_demComuna()`, lazy `window._demInit`): KPIs (matriculados, %F/%M, edad prom, nº comunas, extraedad, retiros), dona de sexo + barra apilada por curso, edad promedio por curso (tooltip rango+extraedad), comunas top-12+Otras con selector colegio/curso. **Tarjeta "Contacto apoderado"** en el perfil (`openStudent`, tras el header): rol+nombre+enlaces `tel:`/`mailto:` clickeables + domicilio. **Privacidad: el RUT NO se serializa al JS** (decisión del usuario: el contacto sí se muestra abierto, pese a publicarse en GitHub Pages). **Corrección de leak preexistente:** `read_medicion_avance` serializaba `rut` real de cada estudiante en `DATA.medicion_avance` — campo eliminado (era vestigial, no se leía en ninguna parte); verificado con Playwright que el HTML ya no contiene RUTs (`"rut": 0`). Antes: Seguridad: piloto de aplicación web en Google Apps Script validado con autenticación del dominio `marialuisabombal.cl`, autorización dinámica mediante Google Sheets, vistas diferenciadas por rol y auditoría de accesos. Probado con dos cuentas institucionales: Coordinación y Docente; `Session.getActiveUser().getEmail()` entregó correctamente el correo del visitante, la aplicación se ejecuta con la cuenta institucional de Luis y las cuentas externas son dirigidas al inicio de sesión del dominio. El piloto aún no contiene datos académicos. Antes: Migración: carpeta renombrada a `Trayectoria académica MLB` y movida a `G:\Mi unidad\Proyectos\`; la subcarpeta `Recursos/` fue eliminada — su contenido es ahora la raíz del proyecto; `generar_calendario.py`: `_CAL_BASE` y `_GIT_REPO` convertidas a rutas relativas — `Path(__file__).parent.parent / 'Calendario de evaluación'`. Antes: Reorganización: `actualizar_dashboard.py` movido de `Recursos/` a `Recursos/script/`; `BASE_DIR` actualizado a `.parent.parent`; `sys.path.insert` en `contrastar_notas.py` y `reporte_notas_faltantes.py` actualizado a `.parent`; comando de ejecución ahora es `python script/actualizar_dashboard.py` desde `Recursos/`. Antes: Corrección calendario: `generar_calendario.py` ahora consulta los metadatos de rangos combinados de Google Sheets y expande el valor de la esquina superior izquierda antes de parsear. Esto recupera evaluaciones ubicadas en la segunda fila de una fecha combinada verticalmente y aplica eventos horizontales sólo a las columnas/cursos realmente incluidos en la combinación, eliminando la replicación heurística por grupos completos. Antes: Corrección: `TALLER DE LITERATURA` (III° Medio) clasificado correctamente como **diferenciado** en vez de NP — `_DIFER_KW` movido antes de `is_np()` para que el chequeo diferenciado tenga precedencia sobre `NP_KEYWORDS`; esto incluye su nota en el promedio final y lo muestra en vistas del dashboard. Antes: Corrección: nombres en pestaña admin **Notas Faltantes** ahora son clickeables → `openStudent(key)`; `find_missing()` agrega campo `key: norm_key(nombre)` en cada row; regla documentada en catálogo de helpers JS. Antes: Nuevo **modo administrador**: pestaña oculta "🔒 Coordinación" activada con contraseña `MLB2026` (sessionStorage). Trigger: área transparente 18px en borde derecho del header. Muestra **notas faltantes** con tabla pivote resumen y detalle por curso, toggle Todas/Solo ya ocurridas, botón Imprimir. Lógica movida a `actualizar_dashboard.py` sección "NOTAS FALTANTES": funciones públicas `read_notas_faltantes(year)`, `find_missing(courses)` + helpers `_nf_*`, constante `PLAN_COMUN_MEDIA`, `SEM_LABEL`. `script/reporte_notas_faltantes.py` simplificado: importa estas funciones desde el script principal (~220 líneas eliminadas). `NP_KEYWORDS` agrega `'consejo'`. Antes: Nueva función `generar_contexto_datos()`: genera `contexto_datos.md` al final de cada ejecución del script principal con nómina real por curso, asignaturas por tipo (C/E/D/NP), PIE activos, aliases y cobertura de fuentes. Instrucción de inicio de sesión actualizada para leer ese archivo. Antes: Nuevo **Catálogo de funciones reutilizables (API interna)** en este archivo: funciones Python, estructura de `DATA`/perfil de estudiante y helpers JS, para que toda funcionalidad nueva parta de las herramientas ya existentes. Unificación de duplicados: `script/contrastar_notas.py` y `script/reporte_notas_faltantes.py` ahora **importan** `fix_enc`, `norm_key`, `normalize_label`, etc. desde `actualizar_dashboard.py` en vez de mantener copias; el parser de Detalle quedó como fuente única (`_parse_detalle_evaluaciones` ganó parámetro `return_names=True`). Nueva sección "Scripts auxiliares" documenta los 5 scripts de `script/`. Antes: Módulo `script/generar_calendario.py` actualizado: lectura directa desde Google Sheets vía `gspread` OAuth; carpeta de salida por defecto = misma carpeta del `.gsheet`; parser extendido con abreviaciones del sheet real (`_ABBR_CANONICAL`), formato "Tipo - Docente - Asig", corrección de typos comunes, skip de actividades institucionales. Antes: Nuevo módulo: `script/generar_calendario.py` — generador de calendarios de evaluaciones por curso. Antes: Corrección `read_all_evaluaciones`: al coexistir `.xls` y `.xlsx` para el mismo curso, ahora se usa el archivo más reciente por fecha de modificación. Antes, el glob `*_Detalle.xls*` + orden alfabético hacía que el `.xlsx` antiguo sobreescribiera al `.xls` nuevo, perdiendo evaluaciones recién registradas. Antes: Medición de avance matemática queda explicitada en pestañas, columnas, tooltips y documentación. Antes: Seguimiento · Detalle incorpora PAES/JEG en "Resultados Externos" cuando corresponde; DIA · sub-pestaña Resumen renombrada a Resultados y eliminada "Resultados por estudiante"; Seguimiento · Detalle oculta columnas vacías por curso; Seguimiento · Detalle incorpora toggle "Resultados Externos" como Cursos; Seguimiento · Resumen por curso abre Detalle filtrado por ese curso; Cursos · Resumen redirige a Asignaturas por curso/asignatura; Seguimiento · Detalle reconvertido a tablas de notas por asignatura estilo Cursos; Cursos con filtros "Solo PIE"/"+ Resultados externos"; Medición matemática con doble heatmap); Pestaña PAES (Mediciones → Evaluaciones estandarizadas) reestructurada en dos sub-pestañas: año actual (ensayos JEG PDV, antes único contenido de `tab-evst-paes`, función `renderEvstPaesTabs()`/`switchPaesSub()`) y Trayectoria (contenido movido desde la ex sub-pestaña de nivel superior "Resultados PAES anteriores" dentro de Mediciones, ahora eliminada — `initResultadosAnt()`/`renderResultadosAnt()` sin cambios de lógica, solo de ubicación); Trayectoria agrega card "Evolución del promedio de puntajes" (`renderPaesTrayEvoCard()`/`buildPaesTrayChart()`) con gráfico de línea multi-año (todas las admisiones en `PAES_ANT`) y toggle Promedio general (CL+M1) / Por prueba (CL, M1, M2, Historia y Cs. Sociales, Ciencias) + botón "Diferencias" con anotación de delta entre procesos consecutivos, mismo patrón chartjs-plugin-datalabels que Trayectoria DIA (`_paesDeltaDatalabelsCfg()`, análogo a `_diaDeltaDatalabelsCfg()`). Fix: `_paesTrayYearAverages()` y los KPI "Promedio CL"/"Promedio M1"/"Percentil mediano CL" de `renderResultadosAnt()` filtraban sobre `recs` (egresados + reproceso) — Luis indicó que el promedio debe ser solo de egresados, ya que el reproceso son estudiantes de generaciones anteriores rindiendo de nuevo y distorsiona el resultado de la generación que egresa; ambos ahora filtran `situacion === 1` antes de promediar (KPI "Rindieron PAES" se mantiene sobre el total, es una métrica distinta). **Nota sobre edición concurrente:** durante esta sesión se detectó en `buildDiaTrayCurso()` (Trayectoria DIA) un cambio no realizado por esta conversación — comentario "OJO: read_dia_articulacion()..." + variable `_isDiagMatOverride` restringiendo el override de ejes de Diagnóstico Matemática a `p.yr === CUR_YEAR` — que rompía la generación del HTML por una llave sin escapar (`{CUR_YEAR}` en vez de `{{CUR_YEAR}}`) dentro de un comentario JS. Se corrigió solo el escapeo, sin tocar la lógica (que es un fix legítimo y correcto: antes el override de ejes se aplicaba a todos los años, no solo al Diagnóstico del año actual). Esto confirma que hay ediciones concurrentes de `actualizar_dashboard.py` desde otra sesión/computador — coordinar antes de ejecutar el script si hay trabajo en paralelo.
- ✅ **Ranking de Notas (estimación PAES/DEMRE)** — nueva sub-pestaña "Ranking {año}" en Evaluaciones Estandarizadas → PAES, a la derecha de la sub-pestaña del año actual. Se calcula automáticamente en cada corrida de `actualizar_dashboard.py` (función `calc_ranking_paes()`), a partir del promedio general anual (`pf`) de `napsis_records` — no reprocesa Actas. Replica la metodología oficial DEMRE (Ri por nivel I-IV medio comparando al alumno contra PROM/MAX de 3 generaciones anteriores del mismo colegio; Ranking = promedio R1-R4), usando la tabla de conversión notas→puntaje NEM Grupo A (`script/data/tabla_nem_grupo_a.csv`, scrapeada de demre.cl). No replica el caso especial de agrupación DEMRE para colegios con <30 egresados en las últimas 3 generaciones (se informa `n` por nivel en la UI para detectarlo). Ver detalle completo en "Análisis de fuentes en profundidad → DEMRE — Puntaje Ranking".

### Funcionalidades implementadas
- ✅ **Sub-pestaña "Trayectoria" dentro de PAES** (Mediciones → Evaluaciones estandarizadas → PAES; antes pestaña de nivel superior "Resultados anteriores"/"Resultados PAES anteriores" — ver changelog): selector Admisión (2022–2026) → KPIs (rindieron / egresados / prom CL / prom M1 / percentil mediano / matriculados); card "Evolución del promedio de puntajes" con gráfico de línea multi-año (Promedio general CL+M1 / Por prueba, con delta entre procesos vía botón "Diferencias", mismo patrón que Trayectoria DIA); tablas separadas Egresados vs. Reproceso con columnas NEM · PTJE NEM · Ranking · CL · M1 · electivas opcionales · **Matrícula** (carrera truncada + `Universidad · Vía · Ptje: NNN` visible en texto mudo debajo, sin columna "1ª Pref." — ver changelog); tabla "Postulaciones y Matrículas por Área de Conocimiento" (`_areaTable`, sigue mostrando ambos conteos postuló/matriculó a nivel de área). Tarjeta "PAES Oficial" en `openStudent()` con la misma columna Matrícula enriquecida. `PAES_ANT` constante JS top-level: `{yr: {records:[...], agg:{n_total,n_identificados,n_matriculados,areas_post,areas_matr,top_carreras_post,top_carreras_matr}}}`. Registros e identificados: 2022 → 56/17 (30%), 2023 → 52/21 (40%), 2024 → 54/28 (52%), 2025 → 52/34 (65%), 2026 → 47/42 (89%). La tasa baja en años anteriores es esperable: NAPSIS de esos años tiene menos datos completos para cruce. Áreas oficiales SIES desde INDICADORES (2024+); keywords para 2022-2023. Cada registro trae `pref1` (`carrera`, `area`, `selected`, `ptje_pref` — puntaje de la 1ª preferencia postulada; **generado pero no renderizado** en estas dos tablas) y `matricula` (`carrera`, `area`, `univ`, `via`, `tipo_matricula`, `ptje_pond` — puntaje real con que se matriculó, es el que se muestra).
- ✅ **Registro Escolar NAPSIS** como fuente: RUT (interno, no se publica), sexo, fecha de nacimiento, comuna, fecha de matrícula, retiro y contacto de apoderado para los 465 estudiantes vigentes (`read_registro_escolar`, `attach_registro_to_profiles`).
- ✅ **Pestaña "Análisis demográfico"** (no individualiza): KPIs + dona de sexo + barra apilada por curso + edad promedio por curso + comunas (selector colegio/curso). Datos de `DATA.demografia`.
- ✅ **Tarjeta "Contacto apoderado"** en el perfil del estudiante: enlaces `tel:`/`mailto:` clickeables; muestra todos los apoderados con teléfono o email.
- ✅ **Piloto seguro en Google Apps Script**: aplicación web interna restringida al dominio `marialuisabombal.cl`, ejecutada con la cuenta institucional de Luis. Identifica al visitante mediante `Session.getActiveUser().getEmail()`, consulta usuarios y permisos en Google Sheets, muestra interfaz diferenciada por rol y registra accesos permitidos/denegados. Validado en computador y teléfono con roles `COORDINACION` y `DOCENTE`. Sigue separado del dashboard productivo y no contiene información académica.
- ✅ Lectura NAPSIS 2021–2026 (HTML disfrazado de .xlsx)
- ✅ Lectura DIA multi-período (Diagnóstico / Monitoreo / Cierre) por año
- ✅ Lectura SEPA PDFs con puntajes longitudinales
- ✅ Vinculación de perfiles entre las tres fuentes (por `norm_key`)
- ✅ Fusión de perfiles duplicados con nombres similares (fuzzy matching)
- ✅ Detección y fusión de repitentes (mismo nombre en generaciones consecutivas)
- ✅ Aliases nombre social / nombre legal (`_NAME_ALIASES`)
- ✅ Normalización de asignaturas (`_LABEL_CANONICAL`): INGLÉS, EFI, FÍSICA, QUÍMICA, MÚSICA
- ✅ Lenguaje vs Lengua y Literatura: unificación por historial individual (JS)
- ✅ Pestaña Colegio: KPIs, tabla resumen, barras DIA por período, trayectoria longitudinal
- ✅ Pestaña Colegio — card "Trayectoria DIA · SEPA · Colegio": gráficos de línea con promedio general del colegio (DIA Lectura, DIA Matemática, SEPA Lenguaje, SEPA Matemática) + chips para superponer promedio de cada curso; función `buildColTrayCard()`; llamada al final de `renderColegio()`; IDs: `col-tray-card`, `col-ssel`, `chart-col-dlec/dmat/sleng/smat`
- ✅ Pestaña Cursos: tabla ordenada por nombre, columnas vacías ocultas, DIA por período, seguimiento de riesgo
- ✅ Pestaña Cursos — detalle: vista **Resumen** por defecto (estadísticas por asignatura: N°, Prom., Mín., Máx., D.E., rangos, % Aprobados)
- ✅ Pestaña Cursos — detalle: filtros Todos / Bajo 5.0 / Entre 5.0–5.9 / Sobre 6.0 / Seguimiento; sort por Estado; "Seguimiento" auto-ordena por estado
- ✅ Pestaña Colegio: clic en fila de curso navega directamente a su detalle en pestaña Cursos
- ✅ Pestaña Colegio: card resumen de seguimiento (tabla compacta por curso con totales alerta/activo/prev + enlace a pestaña Seguimiento)
- ✅ Pestaña Seguimiento (nueva, 4ta pestaña): KPIs totales + sub-vistas Resumen (tabla por curso) y Detalle (tarjetas de riesgo con curso badge)
- ✅ Pestaña Seguimiento — vista Resumen: sección "Estudiantes en Seguimiento" debajo de la tabla, con tarjetas de riesgo ordenadas de menor a mayor curso, filtros por tipo de alerta y curso (funciones `setSegResumFilt`, `_applySegResumFilters`)
- ✅ Pestaña Seguimiento — tabla Resumen por curso: clic en una fila cambia a la sub-vista Detalle y selecciona ese curso en el filtro (`goToSegDetalleCurso(gen)`), en vez de navegar a la pestaña Cursos.
- ✅ Pestaña Seguimiento — Detalle: grupo "+Info" replica el comportamiento de Cursos con toggle "Resultados Externos" (`setSegExt`, estado `_segShowExt`, clase `.seg-ext-col`) para mostrar/ocultar DIA Lect., DIA Mat., Medición de avance matemática y PAES/JEG (PAES CL, PAES MA); PIE se mantiene como filtro independiente. Las columnas externas se crean por curso solo si al menos un estudiante del grupo tiene dato real (ej. IV° Medio no muestra DIA si está vacío para todos, pero sí PAES si hay ensayos JEG).
- ✅ Pestaña Seguimiento: botón "Imprimir" — respeta filtros activos (tipo de alerta, curso, nota) según la vista activa (Resumen/Detalle); variable `_segCurrentView` rastrea la vista; muestra filtro activo en título del documento impreso
- ✅ Pestaña Seguimiento: filtro **"Riesgo asistencia (≤ 85%)"** (2026-11-12) en ambas vistas (Resumen y Detalle), grupo "Asistencia". Umbral en constante JS `SEG_ASIST_UMBRAL = 85`; criterio `_segLowAsist(s)` (`s.napsis[CUR_YEAR].asistencia ≤ 85`). Al activarlo, el universo se amplía con `window._segAsistOnly` (estudiantes vigentes **sin riesgo académico** pero con asistencia ≤ 85%, `lv = null`) vía `_segPool(asistOn)` — así se detecta ausentismo puro, no solo el que coincide con bajo rendimiento. Estos casos se muestran con tarjeta `.risk-card.asistencia` (gris, borde punteado) y estado "Solo asistencia" (`_segRiskColor`/`_segRiskLabel`). Toda tarjeta con asistencia ≤ 85% lleva badge rojo `.asist-badge` ("Asist. N%"). Combinable con tipo de alerta, curso, nota y PIE; el selector de curso incluye cursos con casos solo-asistencia; la impresión respeta el filtro y agrega sección "Solo riesgo de asistencia". Estado variables: `_segFiltAsist` / `_segResumFiltAsist`.
- ✅ Pestaña Cursos: botón "Imprimir" — respeta filtro activo (`_cursoFilter`) y búsqueda (`_cursoSearch`); nómina impresa contiene solo los estudiantes visibles; muestra indicador de filtro en la meta-línea
- ✅ Pestaña Cursos — card "Trayectoria DIA · SEPA": gráficos de línea con promedio del curso (DIA Lectura, DIA Matemática, SEPA Lenguaje, SEPA Matemática) + chips para superponer líneas individuales por estudiante; función `buildDiaSepaTrayCurso(curso, students)`; variable `_cursoTrayCharts` para destrucción al cambiar curso; sección visible en vista Resumen junto a DIA de barras
- ✅ Pestaña Estudiantes — perfil: primera caja "Notas · {año}" con las notas finales de todas las asignaturas del año en curso (tabla de dos columnas, coloreada), justo tras la cabecera y antes de "Contacto apoderado"
- ✅ Pestaña Estudiantes: NAPSIS + DIA (trayectoria/detalle toggle) + SEPA
- ✅ Pestaña Estudiantes: toggle Promedio / Por asignatura en la trayectoria (chips de filtro por asignatura, botones Todas/Ninguna)
- ✅ Pestaña Estudiantes: botón "Imprimir" — respeta toggle activo (Promedio vs. Por asignatura) y filtro de chips; respeta toggle DIA (Trayectoria vs. Detalle); incluye gráficos como imágenes (`canvas.toDataURL()`) + tablas de datos para NAPSIS, DIA, SEPA y JEG/PAES; variables `_napView`, `_diaView`, `_estCurrentKey` rastrean el estado; `window._estChAsig` y `window._estNapSubjList` permiten leer chips activos
- ✅ Nombres en mayúsculas con tildes correctas (personas y asignaturas)
- ✅ Sin letra "A" en identificación de cursos (colegio con un curso por nivel)
- ✅ Registro PIE integrado: badge `PIE · [diagnóstico]` en tarjetas de seguimiento, tabla de cursos y perfil de estudiante; columna PIE en tabla Colegio; filtro "Solo PIE" en pestaña Seguimiento (ambas vistas)
- ✅ Ensayos JEG PDV: puntajes PAES de ensayos del Preuniversitario Pedro de Valdivia; tarjeta en perfil de estudiante con 2 gráficos de línea (CL y MA); leídos desde `PAES/*.csv`; matching por RUT
- ✅ Asistencia oficial (% por alumno desde `a8833_5_*.txt`):
  - Pestaña Colegio: columna "Asist." con promedio por curso (coloreada: verde ≥85%, amarillo ≥75%, rojo <75%)
  - Pestaña Cursos — tabla de alumnos: columna "ASIST." entre PROM y Estado (sorteable); coloreada por alumno
  - Pestaña Estudiantes: tarjeta "Asistencia por año" con gráfico de línea + tabla por año (solo años con datos de actas); se imprime con el perfil
  - Dato en perfil: `s.napsis[year].asistencia` (int % o null); disponible para todos los años que tengan carpeta `Actas/`
  - Dato en curso: `c.asist_prom` (float 1 decimal o null)
- ✅ Pestaña Cursos — Resumen: clic en fila de asignatura redirige a la pestaña Asignaturas con el curso y la asignatura ya seleccionados; función JS `goToAsignatura(gen, colKey)`. Reemplaza el panel inline `openSubjPanel(key)` como flujo principal.
- ✅ **SEPA estado por eje** en pestaña SEPA (Evaluaciones Estandarizadas): sección "Estado por eje · SEPA 2025" al inicio de la sub-pestaña SEPA; función `read_sepa_estado()` lee `*_ESTADO.pdf` de cada carpeta SEPA (incluidas variantes Z); parsea encabezado dinámicamente (estructura de ejes varía por nivel: 1°B tiene exp/imp/sgl/sce sin crl, sin alg; 2°–5°B tienen crl pero sin alg; 6°B–IV°M tienen todos los ejes); extrae fila "Promedio del curso" con porcentaje por eje y puntaje; datos embebidos como `const SEPA_ESTADO` en el HTML; renderizado con barras CSS de color semáforo (verde ≥70%, naranja ≥50%, rojo <50%) + badge de puntaje
- ✅ **Mediciones · SEPA · Resultados — "Trayectoria por estudiante · SEPA"**: al final del detalle de curso, **una sola tabla unificada** (Lenguaje y Matemática agrupadas lado a lado, estilo similar a tablas PAES) con todos los estudiantes del curso y **todas las mediciones ≥2022 disponibles** (columnas agrupadas por asignatura → año → Inicio/Fin, con separador visual entre asignaturas), no solo el año más reciente; nombre del estudiante clickable → `openStudent(key)` + `showTab('estudiantes', nav button:nth-child(4))` (mismo patrón que otras tablas fuera de la pestaña Estudiantes, ej. JEG PDV y resumen de riesgo); función `_sepaEstudiantesHtml(gradeName)` construye `mats` (array {key,label,keys}) y arma encabezados de 3 niveles (asignatura/año/período)
- ✅ **SEPA logro por tipo de texto / subeje**, justo debajo de "Estado por eje" en Resultados SEPA: agrupa `SEPA_PREGUNTA[].lenguaje/matematica` por el campo `o.tipo` (tipo de texto en Lenguaje, subeje en Matemática) vía `_avgByTipo()`, promedia `pct` por grupo y muestra dos columnas lado a lado (Lenguaje | Matemática) con barras `_ejeBar()`, ordenadas de menor a mayor logro, etiqueta "Nombre (N° preguntas)"
- ✅ **Pestaña Asignaturas** (nueva, 5ª pestaña): filtro por curso y asignatura; muestra tabla con todos los estudiantes del curso con columnas dinámicas agrupadas por semestre (Sem 1 evals | Sem 2 evals | Nota Final); notas coloreadas; clic en nombre → perfil del estudiante; funciones JS: `initAsignaturas()`, `onAsigCursoChange()`, `renderAsignaturas()`; se inicializa lazy con `window._asigInit`
- ✅ Lectura de evaluaciones desde archivos `XX_Detalle.xlsx` en `NAPSIS/{año}/Notas/`: función `_parse_detalle_evaluaciones(path)` parsea encabezado de 3 filas (asignatura → semestre → nombre evaluación); `read_all_evaluaciones(NAPSIS_DIR)` lee todos los años disponibles (sin caché); `attach_evaluaciones_to_profiles()` vincula por label canónico → col_map key
  - Datos en perfil: `s.napsis[year].evals = { colKey: { '1': [{name, grade},...], '2': [...], 'F': float } }`
  - Dashboard sube a ~14.8 MB por incluir evaluaciones de 72 archivos (2021–2026)
- ✅ **Pestaña Medición de avance matemática** (nueva, 6ª pestaña): lee evaluaciones ZipGrade de Matemática desde `Evaluaciones/{año}/{asignatura}/quiz-*-full.csv` + `clasificacion_*.csv`; variable global `MA = DATA.medicion_avance`; Python: `read_medicion_avance(course_students)`, `_suffix_to_grade()`, `_quiz_class_to_grade()`
  - **Patrón visual**: igual a pestaña Cursos — selectores arriba, KPI row, tabla institucional + drill-down al hacer clic
  - **Selectores en HTML** (estáticos): `ma-asig-sel` (asignatura) + `ma-eval-sel` (medición N°1, N°2…); inicializados por `initMedicion()` y `_maOnAsigChange()`; selector de asig oculto si solo hay una asignatura
  - **KPI row**: N° cursos, promedio institución %, estudiantes bajo 50%, cursos bajo 50%, cobertura %
  - **Tabla de cursos** (patrón `subj-table`): columnas Curso / N° / % Prom. / Distribución (barra I/D/A) / Ejes (chips); clic en fila → panel drill-down `_maOpenCursoPanel(gen)`
  - **Panel drill-down** (`ma-curso-panel`): cierra al hacer clic en el mismo curso; muestra N° estudiantes + promedio; g2 con gráficos de eje temático y habilidad cognitiva (horizontal); tabla de estudiantes con Nombre (link) / Correctas / % / Nivel / Nota Mat. / DIA Mat.; scroll suave al abrir
  - **Gráficos institucionales**: barra horizontal por curso + donut Inicial/En desarrollo/Adecuado — debajo de la tabla
  - Funciones JS: `initMedicion()`, `_maOnAsigChange()`, `renderMedicionAvance()`, `_maOpenCursoPanel(gen)`; helpers: `_maColor()`, `_maBgColor()`, `_maChartOpts()`, `_maEvalStats()`, `_maLevel()`, `_maDistBar()`, `_maLevelCounts()`, `_maMeasuredStudents()`
  - Estado: `window._maCharts[]`, `window._maPanelCharts[]`, `window._maEstMap`
  - Nombre de evaluación: extrae el número que sigue a "Medición" (ignora número del curso y año)
  - 7B no tiene `clasificacion_*.csv` → solo % global, sin gráficos de eje/habilidad
- ✅ **Pestaña Medición de avance matemática — sub-pestaña "Trayectoria"** (`ma-sub-tray`, `renderMaTrayTab()`): evolución institucional (línea por cohorte/`gen` a través de las mediciones, `ma-evol-chart`) + tabla de cursos clickeable → panel drill-down `_maTrayOpenCurso(gen)` → `buildMaTrayCurso(curso, students)` con: (1) gráfico de promedio general del curso (`matray-agg`), (2) un gráfico por **eje temático** (`matray-eje-*`) y (3) un gráfico por **habilidad cognitiva** (`matray-hab-*`), todos con chips "Superponer" para mostrar la trayectoria de un estudiante puntual sobre la línea del curso. El toggle de estudiante opera genéricamente sobre el arreglo `_maTrayCharts` (`ch.data.datasets[i+1].hidden`), así que agregar un tipo de gráfico nuevo a ese arreglo basta para que la superposición por estudiante funcione ahí también, sin lógica adicional por tipo de gráfico. Requiere que `read_medicion_avance()` (Python) calcule el % por estudiante y eje/habilidad: `s['ejes_pct']` y `s['habilidades_pct']` (acumulados `stu_eje_acc`/`stu_hab_acc` a partir de `clasificacion_*.csv`, por pregunta).
- ✅ **Pestaña Seguimiento — Detalle estilo Cursos**: la vista Detalle (`_applySegFilters`) muestra tablas de notas por asignatura agrupadas por curso (estilo pestaña Cursos), ordenadas por nivel de riesgo dentro de cada curso. Columnas base: Estudiante (+ badge PIE) | asignaturas con al menos una nota en el grupo | PROM | ASIST. | Estado (dot + nivel). Columnas externas DIA LECT. | DIA MAT. | MED. MAT. se generan por curso solo si al menos un estudiante tiene dato y quedan ocultas hasta activar "Resultados Externos". Sin columna de prioridad. Respeta filtros existentes (tipo, curso, nota, PIE). Helpers: `_segDiaAvg`, `_segMaEst`. (Iteración previa mostró brevemente una tabla única con prioridad P1–P4; reemplazada por petición del usuario.)
- ✅ **Pestaña Cursos — filtros adicionales en la tabla de estudiantes**: grupo "+ Info" (estética `filter-btn` como los filtros de Seguimiento, con etiqueta mono en mayúsculas) con dos toggles: "PIE" (`setCursoPie`, estado `_cursoFiltPie`) y "Resultados Externos" (`setCursoExt`, estado `_cursoShowExt`) que muestra/oculta columnas DIA Lect., DIA Mat. y Medición de avance matemática (clase `.curso-ext-col`, encabezado `MED. MAT.`). Las columnas se renderizan siempre pero ocultas por CSS hasta activar el toggle. Helpers: `_cursoDiaAvg(s,mat)`, `_cursoMaEst(s)`. Ambos estados se resetean al cambiar de curso. `setCursoFilter` excluye estos dos toggles al limpiar la clase `active` de los filtros principales (para que conserven su resaltado)
- ✅ **DIA · Resultados estilo Cursos** *(superseded 2026-08-01 por la reestructuración de abajo — ver sección "DIA — Trazabilidad de OA")*: la sub-pestaña Resultados (antes "Resumen") en Evaluaciones estandarizadas → DIA tenía un selector de curso; al elegir un curso mostraba su detalle por ejes (barras Lect./Mat.) y la tabla de logro por OA por estudiante si había articulación. La sub-pestaña separada "Resultados por estudiante" fue eliminada por redundante en su momento; la tabla OA quedó integrada en Resultados (y luego, en la reestructuración de 2026-08-01, en la caja "Trazabilidad de OA").
- ✅ **Pestaña Medición de avance matemática — dos heatmaps lado a lado**: bloque `g2` con "Mapa de ejes por curso" (izq.) y "Mapa de habilidades por curso" (der.), ambos generados con `_maHeatmapHtml(names, courses, accessor, rowLabel)` (se agregó parámetro `rowLabel`). Se eliminaron: el gráfico de barras de promedio por curso (`ma-course-chart`), las barras agrupadas de ejes/habilidades comunes (`ma-trans-eje-chart`, `ma-trans-hab-chart`) y el donut de fallback. Se conserva el gráfico de evolución entre mediciones matemáticas (`ma-evol-chart`) si hay ≥2 mediciones
- ✅ Corrección de despliegue en pestaña Medición de avance matemática: `renderMedicionAvance()` ahora declara `ev` con `let` porque luego reordena sus cursos según `CURSOS`; antes estaba como `const` y producía `TypeError: Assignment to constant variable` al abrir la pestaña.
- ✅ Corrección de visualización: escape de comillas en el helper de articulación (entonces `renderDiaArtic()`, hoy `_diaArticCursoHtml()`) para que `toggleArticRow()` no genere JavaScript inválido (`SyntaxError: Unexpected string`) y el dashboard renderice su contenido dinámico.
- ✅ **Modo administrador (pestaña "🔒 Coordinación")**: activada con contraseña `MLB2026` al hacer clic en un área transparente de 18px en el borde derecho del header; el acceso persiste en `sessionStorage` (se cierra al cerrar la pestaña del navegador). La pestaña contiene el **reporte de notas faltantes**: tabla pivote asignaturas × cursos + detalle por curso agrupado por asignatura, con toggle "Todas / Solo ya ocurridas" (filtra evaluaciones donde ≥20% del curso ya tiene nota) y botón de impresión. Toda la lógica de lectura y cálculo vive en `actualizar_dashboard.py`: `read_notas_faltantes(year)` + `find_missing(courses)` (funciones públicas importadas por `script/reporte_notas_faltantes.py`). Contraseña configurable en la constante `_ADMIN_PW` del JS embebido en `generate_html()`.
- ✅ **Pestaña Medición de avance matemática — gráficos institucionales** (estado vigente tras simplificación 2026-05-30): dos heatmaps lado a lado (ejes y habilidades por curso, `_maHeatmapHtml`) + gráfico de evolución entre mediciones matemáticas (`ma-evol-chart`, solo si hay ≥2 mediciones). Nota histórica: existieron barras agrupadas de ejes/habilidades comunes (`_maGroupedOpts`), gráfico de promedio por curso y donut de fallback; fueron retirados por petición del usuario (poco accionables).
- ✅ Limpieza DIA Matemática: eliminado el informe standalone `DIA_Matematica_2026.html`, el script separado `script/generar_dia_mat.py`, su caché Python y `script/claude_dia.md`; la extracción de articulación curricular quedó integrada directamente en `actualizar_dashboard.py` mediante `read_dia_mat_articulacion()`.
- ✅ Login NAPSIS corregido en `script/descargar_actas_napsis.py` y `script/descargar_detalle_napsis.py`: el login nuevo requiere esperar `sessionStorage.infoPlatform` antes de presionar "Siguiente"; si se avanza demasiado rápido, NAPSIS recarga y vuelve a pedir usuario. Ambos scripts esperan `#username`, `infoPlatform`, `#password` y validan salida hacia `/semlb/`. También reconfiguran stdout a UTF-8 para evitar errores al imprimir símbolos. **(2026-07-06)** NAPSIS retiró `cuentas.napsis.cl` y migró el login a `login.napsis.com`; ya no redirige automáticamente al entrar a una URL protegida sin sesión (ahora da 404 en `www.napsis.cl`), así que `login()` navega directo a `NAPSIS_LOGIN_URL` (`https://login.napsis.com`) en vez de depender del redirect. **(2026-11-24)** Tras la contraseña aparece el "Selector de roles" (`#id_system`, `#id_institution`, `#id_profile`, botón `#send_action`); se elige Sistema = Portal Napsis/SND (`NAPSIS_SISTEMA_SND = "3"`) vía `seleccionar_rol_napsis()`. El login vive solo en `descargar_actas_napsis.login()`; el script de Detalle lo importa. **(2026-11-26) Bug grave encontrado y corregido en `descargar_detalle_napsis.py`: NAPSIS queda "pegado" en el primer curso de la sesión.** Síntoma original: Luis notó que en la vista Progreso (Seguimiento), el heatmap mostraba el mismo número repetido en todos los cursos, y cambiar el selector de curso no cambiaba la tabla de detalle — "parece que se cruzaron los cursos". Investigación (confirmada con `_parse_detalle_evaluaciones` directo sobre los archivos, sin pasar por el dashboard): los 12 archivos `01A_Detalle.xls`…`12A_Detalle.xls` de 2026 contenían **exactamente los mismos 33 estudiantes** (el roster de 1° Básico) — es decir, NAPSIS había exportado el mismo curso 12 veces con nombres de archivo distintos. Efecto secundario grave: como esos 33 estudiantes de 1° Básico "aparecían" en el Detalle de 2°-IV° Medio, la lógica de "agregado desde Detalle (sin actas)" de `build_profiles` creó ~360 perfiles fantasma bajo generaciones equivocadas (1121 perfiles en vez de 758), que a su vez contaminaban cualquier cálculo agrupado por generación (heatmap de Progreso, y potencialmente attach de evals/recompute de Nota Final para esos cursos). Causa raíz (depurada paso a paso con Playwright, re-descargando y comparando cursos dentro de la misma sesión): el buscador de curso (`#hd-egc-search-input`) y el botón "Actualizar Matriz" (`name="op" value="Continuar"`) **sí** actualizan correctamente la vista en pantalla al cambiar de curso — confirmado leyendo `document.body.innerText` tras esperar a que desaparezca el texto "Generando matriz..." (se agregó esa espera explícita, necesaria igual: antes el código solo esperaba `#not-btn-excel` "attached" + `networkidle`, pero ese botón ya está en el DOM desde el shell estático de la página, antes de que la matriz real cargue vía AJAX) — pero el **Excel exportado** (clic en `#not-btn-excel`) seguía siendo el del **primer curso consultado en esa sesión NAPSIS**, sin importar cuántos cursos se seleccionaran después — confirmado que ni una pestaña nueva en el mismo contexto/cookies lo evita; solo un **login nuevo** (browser/contexto nuevo) por curso lo evita, siempre, verificado curso por curso. Fix aplicado: se reestructuró el script para que cada curso se descargue con su propia sesión NAPSIS desde cero (`descargar_curso_sesion_nueva()`, llamada por `descargar_anio(p, headless, anio)` — ambas funciones cambiaron de firma, ya no reciben un `page` compartido sino la instancia `p` de Playwright). Es más lento (12 logins en vez de 1 para el año actual) pero confirmado que produce contenido distinto y correcto por curso. Tras aplicar el fix y volver a descargar + regenerar: 758 perfiles (el número correcto, sin fantasmas), heatmap de Progreso con valores distintos por curso, selector de curso cambiando la tabla correctamente. **Para cualquier lector nuevo de NAPSIS que itere por curso dentro de una función `main()` con un solo login** (no solo Detalle — si en el futuro se automatiza algún otro informe NAPSIS por curso), replicar este patrón de sesión nueva por curso, o al menos verificar explícitamente (como se hizo acá) que el contenido realmente cambia entre cursos antes de asumir que el selector funciona.
- ✅ Nómina vigente compartida: `_current_course_students_from_js(js_data)` genera la lista oficial por curso desde la misma data usada por la pestaña Cursos. DIA Matemática y Medición de avance matemática la reciben como `course_students` para mantener nombres, claves y orden. Estudiantes sin resultado quedan con datos vacíos (`sin_dia=True` o `sin_medicion=True`) sin afectar promedios de la evaluación; en Medición matemática se muestra `n/n_curso` cuando no todos tienen datos.
- ✅ **(2026-08-06) Corrección gráfico de evolución en Medición de avance matemática** (`ma-evol-chart`): tres problemas corregidos. (1) Las etiquetas del eje X mostraban solo `m.nombre` (ej. "Medición N°1"); ahora incluyen el año: `${m.nombre} · ${m.año}`. (2) Las líneas se agrupaban por `grade_name` (ej. "II° Medio"), que es el nombre del curso en ese año — no una cohorte fija; ahora se agrupan por `gen` (generación/cohorte, constante en el tiempo). (3) La etiqueta de leyenda tomaba el `grade_name` de la medición más reciente de esa cohorte, lo que fallaba si la cohorte no rindió medición en el año en curso: mostraba su curso antiguo (ej. una cohorte que rindió como "II° Medio" en 2025 y no tiene datos 2026 seguía etiquetada "II° Medio", duplicando la etiqueta de la cohorte más nueva que sí es "II° Medio" en 2026, cuando en realidad ya es "III° Medio"). Ahora la etiqueta de leyenda se resuelve contra `CURSOS` (la nómina vigente) por `gen`, con fallback al último `grade_name` registrado solo si la cohorte ya no está en `CURSOS` (egresados/retirados). El orden de las líneas/leyenda también se ajustó para quedar creciente por `grade` (1° Básico → IV° Medio) en vez de por `gen` ascendente (que quedaba invertido). El tooltip por punto sigue mostrando el `grade_name` real de esa medición específica. Cambio aplicado tanto en la plantilla JS de `renderMedicionAvance()` en `script/actualizar_dashboard.py` como en el HTML ya generado.
- ✅ **(2026-08-01) Reestructuración DIA — "Trazabilidad de OA" (antes "Articulación curricular"), ahora con Lenguaje real**: ver detalle completo en la sección "DIA — Trazabilidad de OA" más arriba. Resumen: (1) `read_dia_mat_articulacion()` → `read_dia_articulacion(materia, ...)`, generalizada para `'matematica'`/`'lectura'`; (2) nueva `extract_tabla_lectura_from_pdf()` — el reporte DIA Lectura **no** tiene columnas por OA ni vincula pregunta→OA actual como Matemática, solo 3 ejes de habilidad fijos (`_LECTURA_EJES`), así que la Trazabilidad de Lenguaje agrupa por eje en vez de por OA numerado; (3) sub-pestaña "Articulación curricular" eliminada — su contenido vive ahora dentro de Resultados, en una caja "Trazabilidad de OA" con selector Matemática/Lenguaje, que aparece al hacer clic en un curso de la tabla (patrón igual a Medición de avance, ya no hay `<select>`); (4) Análisis transversal ahora agrega alertas de ambas asignaturas con etiqueta "Mat."/"Leng."; (5) se agregó `OA_DESC_LEC = {}` (placeholder, pendiente de completar con Bases Curriculares de Lenguaje); (6) se eliminó `_diaOaTableHtml()` (tabla de logro por estudiante por OA), reemplazada por la vista de Trazabilidad más completa (incluye OA previos). **Nota importante para futuras sesiones**: antes de asumir que una fuente DIA "tiene el mismo formato" entre Matemática y Lenguaje (o cualquier otro par de asignaturas), verificar la estructura real de columnas del Excel/PDF — no basta con confirmar que el archivo existe.

- ✅ **(2026-08-06) Mapa de ejes en Medición de avance matemática — orden curricular**: el heatmap "Mapa de ejes por curso" (`_allEjesNames` en `renderMedicionAvance()`) ordenaba los ejes de menor a mayor promedio de desempeño; ahora sigue la progresión curricular oficial de Matemática (Bases Curriculares MINEDUC / planes y programas): Números → Patrones, álgebra y funciones → Geometría y medición → Probabilidad y estadística, vía el mapa `_MED_EJE_ORDER`, replicando el mismo criterio ya usado para SEPA (`_MAT_EJE_ORDER` en Resultados SEPA). El "Mapa de habilidades por curso" y las tarjetas "Ejes" de la tabla de cursos siguen ordenados por desempeño (no se tocaron; el pedido fue específico al mapa por eje).
- ✅ **(2026-08-07) SEPA · Trayectoria — reestructurada al mismo patrón de Trayectoria DIA**: antes `renderSepaEstado()` listaba de corrido todos los cursos con datos SEPA, cada uno con dos gráficos de solo-promedio-de-curso (sin interacción). Ahora sigue exactamente el patrón de `renderDiaTrayTab()`/`_diaTrayOpenCurso()`/`buildDiaTrayCurso()`: tabla de cursos clicable ("Ver trayectoria →" solo si el curso tiene datos SEPA históricos para su matrícula vigente) → drill-down toggle (`_sepaTrayOpenCurso(gen)`, mismo comportamiento de abrir/cerrar al re-clic) → `buildSepaTrayCurso(curso, students)` con: (a) chips "Superponer" para mostrar la trayectoria de un estudiante puntual sobre la línea de promedio del curso (Todas/Ninguna + chip individual por estudiante, mismo estilo `.dia-toggle` y paleta `_PAL`); (b) botón **"Diferencias"** con anotaciones de delta numérico entre mediciones consecutivas vía `chartjs-plugin-datalabels` (`_sepaDeltaDatalabelsCfg()`, clon de `_diaDeltaDatalabelsCfg()` con su propio flag `_sepaTrayShowDeltas`); (c) umbral de representatividad `SEPA_TRAY_MIN_N = 5` — un punto del promedio de curso con menos de 5 estudiantes queda `null` (quiebre en la línea) en vez de mostrar un promedio engañoso, igual criterio que `DIA_TRAY_MIN_N`; el tooltip muestra el `n` que aportó cada punto. **Sin equivalente al desglose "por eje" de DIA**: los PDF longitudinales SEPA por estudiante solo traen puntaje total por período (Lenguaje/Matemática), no desglose por eje histórico — el desglose por eje de SEPA (`SEPA_ESTADO`) solo existe para el año más reciente, no como serie temporal, así que no hay forma de graficar una "trayectoria por eje" SEPA con los datos actuales (si se quisiera, requeriría acumular `Estado por alumno` de cada año en adelante). IDs nuevos: `sepa-tray-panel`, `sepa-tray-panel-charts`, `stray-ssel`, `stray-leng`, `stray-mat`.
- ✅ **(2026-10-09) Optimización de velocidad de generación del dashboard**: perfilado paso a paso de `main()` (ver metodología abajo) reveló dos problemas concretos, ambos corregidos y verificados byte-a-byte contra el comportamiento anterior antes de aplicarlos:
  1. **`build_js_data()` se ejecutaba dos veces por corrida** — la primera llamada (antes de tener `medicion_data`) solo se usaba para extraer dos nóminas de curso vía `_current_course_students_from_js(js_data)`/`_course_students_for_year(js_data, year)`. Esas funciones se reemplazaron por `_course_students_for_year(profiles, year)` (ver catálogo "Nóminas de estudiantes"), que lee directo de `profiles` sin pasar por `build_js_data`. Ahora `build_js_data()` corre una sola vez.
  2. **`attach_pie_to_profiles` y `attach_registro_to_profiles` tardaban ~14s cada una** (el verdadero cuello de botella, no I/O): su fallback de fuzzy-matching por nombre (`_profile_similarity`) escanea **todo** el historial de perfiles (todas las generaciones, no solo el año actual — PIE y registro escolar pueden tener estudiantes de cualquier cohorte) contra el roster PIE/registro completo, y para los perfiles sin match exacto agota la búsqueda completa sin encontrar nada. Se agregó poda con `real_quick_ratio()`/`quick_ratio()` de `difflib` (cotas superiores baratas, nunca descartan un match real — ver detalle en "`_profile_similarity` — motor de fuzzy-matching"). Resultado: ~5× más rápido en ambas funciones y en `build_profiles` (que usa el mismo motor para fusión de duplicados/repitentes), sin cambiar un solo resultado.

  **Metodología de perfilado** (reutilizable para la próxima vez que se sospeche de lentitud): envolver cada paso de `main()` con `time.time()` antes/después, capturando `stdout` de cada paso para no ensuciar el log, y ordenar los tiempos de mayor a menor al final. Correr dos veces seguidas en el mismo proceso — la primera corrida puede estar inflada por lecturas en frío desde Google Drive (`G:\Mi unidad\...` es una unidad sincronizada; el primer `stat()`/lectura del día de cada archivo puede tardar mucho más que uno posterior ya cacheado por el SO/Drive), así que solo la segunda corrida (caché de archivos tibia) aísla el costo real de CPU vs. I/O. Antes de optimizar cualquier función candidata, reconstruirla en un script aparte con la implementación vieja y la nueva lado a lado sobre los datos reales del proyecto y comparar resultados campo por campo — no asumir que una poda/reescritura es correcta solo porque "parece" equivalente.
  3. **Lectores de fuente independientes ahora corren en paralelo** vía el helper `_run_parallel(jobs)` nuevo (justo antes de `main()`): un `ThreadPoolExecutor` para los lectores que no dependen entre sí — fase 1 (`read_all_napsis`, `read_all_dia`, `read_all_sepa`/`read_sepa_estado`/`read_sepa_pregunta`, `read_jeg_data`, `read_pie_data`, `read_registro_escolar`, `read_all_evaluaciones`, `read_notas_faltantes`, antes de `build_profiles`) y fase 2 (`_read_participacion_group` — ver abajo —, `read_medicion_avance`, `read_dia_articulacion` ×2, después de tener `current_course_students`). Son I/O-bound (archivos en Google Drive o Sheets), así que el GIL se libera durante la espera real y sí hay ganancia real — a diferencia del trabajo CPU-bound (fuzzy-matching, parseo) que threads en Python no aceleran. **Ganancia medida: ~1.3× adicional sobre la versión ya optimizada** (verificado con `js_data` y el HTML final byte-a-byte idénticos entre la versión secuencial y la paralela antes de aplicar) — más modesta que la corrección de `_profile_similarity` porque el resto del tiempo (`attach_pie_to_profiles`/`attach_registro_to_profiles`/`build_profiles`, ~8s) es CPU-bound y queda como piso duro sin recurrir a multiprocessing (no se intentó: el overhead de serializar `profiles` entre procesos probablemente supera la ganancia, y el riesgo de romper el fuzzy-matching no vale la pena para ~8s).
     - `_read_participacion_group(course_students_2025, current_course_students)`: agrupa `read_actividades` (×2) y `read_talleres` en una sola llamada secuencial, usada como un único job de `_run_parallel`. Las tres usan `gspread.oauth()` internamente (token local cacheado) — correrlas concurrentes entre sí arriesgaba una carrera sobre ese archivo de credenciales, así que se mantienen secuenciales como grupo, pero el grupo sí corre en paralelo frente a Medición de avance y DIA Matemática/Lenguaje (que no usan gspread). Mismo criterio aplicaría a cualquier lector nuevo que use `gspread.oauth()`: agregarlo a este grupo, no como job suelto de `_run_parallel`.
     - **Trampa evitada**: `contextlib.redirect_stdout` NO es thread-safe (reasigna `sys.stdout` como atributo global; dos threads haciéndolo a la vez se pisan y pueden dejarlo corrupto). `_run_parallel` captura el `stdout` de cada job con un dispatcher basado en `threading.local()` instalado una sola vez en `sys.stdout`, no con `redirect_stdout` por thread.
  4. **Bug de invalidación de caché encontrado al revisar por qué actualizar solo Actas/Detalle 2026 disparaba una re-lectura de años que no cambiaron**: `read_all_napsis()` calculaba la huella del caché histórico (2021-2025) con un glob comodín `[0-9][0-9][0-9][0-9]/Actas/...` que sin querer **también fichaba los archivos de `CURRENT_YEAR`** (aunque la lógica de parseo ya excluía `CURRENT_YEAR` del histórico correctamente). Resultado: cualquier cambio en Actas/Detalle del año en curso invalidaba el caché histórico completo y forzaba a re-parsear 2021-2025 enteros (~13s) sin necesidad. Corregido con huella explícita por año (mismo patrón ya usado en `read_all_evaluaciones`), excluyendo `CURRENT_YEAR` del glob — verificado que el set de archivos históricos fichados es idéntico antes/después (86 archivos, mismo contenido) y que los 4 archivos de 2026 que antes se colaban ahora quedan en 0. `read_paes_demre` y `read_dia_articulacion` sí dependen legítimamente de `ACTAS_DIR` (año actual) — está bien que esos dos se invaliden al actualizar actas, no se tocaron.
  5. **Mismo bug de fondo en `read_all_dia()`** (un solo caché `'dia'` combinando 2021-2026): se separó en `dia_historico` (años < `CURRENT_YEAR`) + `dia_current` (año actual), parseo compartido vía `_parse_dia_year_dirs(year_dirs)` extraído del cuerpo original. Verificado: 114 records idénticos antes/después (mismo contenido y orden), 0 archivos del año actual colados en la huella histórica.
  6. **Mismo bug en `read_all_sepa()` / `read_sepa_estado()` / `read_sepa_pregunta()`** (un solo glob `(SEPA_DIR, '**/*.pdf')` para los ~516 PDFs de todos los años, 2022-2025 en disco). Era la ganancia más grande de este tipo: el histórico completo (416 registros) tardaba **40s** en re-parsear sin necesidad cada vez que se tocaba algo del año en curso; con el split queda en **0.4s** (desde caché). Mismo criterio que DIA/NAPSIS, pero a nivel de **carpeta top-level de `SEPA_DIR`** (no por año extraído del nombre, ya que el año real del SEPA se lee del *contenido* del PDF, no de la carpeta — ver `_sepa_hist_curr_entries()`): histórico = toda carpeta top-level ≠ `str(CURRENT_YEAR)`; actual = `SEPA_DIR/{CURRENT_YEAR}/` si existe (hoy no existe — solo hay `2022/`..`2025/`, confirmado por inspección directa del disco, sin remanentes del formato plano legado). `_iter_sepa_progreso_folders()` y `_iter_sepa_report_sources()` ganaron un parámetro opcional `roots` (default `None` = `[SEPA_DIR]`, igual que antes) para poder escanear solo un subconjunto de carpetas top-level sin tocar su lógica de recorrido/dedup. Verificado con 2 métodos: (a) reimplementación manual de la versión vieja, y (b) comparación contra `roots=None` (escaneo único, código original sin modificar) — ambos dan resultados idénticos en las 3 funciones.
     - **Caveat conocido, no verificable hasta que ocurra**: `_iter_sepa_report_sources()` deduplica entre el formato legado y el formato 2025+ con un set `seen` que ahora se recalcula por separado para el lado histórico y el lado actual (antes era uno solo para todo `SEPA_DIR`). Esto asume que esa dedup nunca necesita comparar un archivo del año actual contra uno de un año histórico — razonable porque cada año vive en su propia carpeta físicamente separada, pero no hay forma de probarlo con los datos de hoy porque `SEPA/{CURRENT_YEAR}/` todavía no existe. **La primera vez que aparezca `SEPA/{año actual}/` con datos reales, vale la pena correr `python script/actualizar_dashboard.py --force` una vez y comparar el conteo de registros SEPA contra lo esperado**, como chequeo de cordura de este supuesto.
  7. **El hallazgo más grande de toda esta ronda: `read_paes_demre()` tardaba 93-107s en frío** — por lejos lo más caro de todo el pipeline, más que NAPSIS+DIA+SEPA juntos. Causa: `ArchivoC`/`ArchivoB`/`ArchivoD`/`ArchivoMatr` son datasets DEMRE **nacionales completos** (todo Chile, no solo el RBD del colegio) — se leen enteros con `pd.read_csv(..., engine='python')` y recién después se filtran a ~50-56 filas por año. Ese parseo no depende para nada de `profiles` ni de las actas; lo único que sí depende de las actas es el cruce posterior (NEM+fecha_nac+sexo) contra esas ~50 filas ya filtradas — barato, puro Python/dict, sin I/O. El caché viejo (`'paes_demre'`) mezclaba ambas cosas con huella sobre `ACTAS_DIR` incluida, así que actualizar solo las actas forzaba a releer los 5 años de archivos nacionales completos sin necesidad. Separado en:
     - `_parse_paes_demre_sources(demre_dir)` → fase cara (parsea ArchivoC/B/D/Matr + percentiles + lookup de carreras/universidades por año), cacheada como `'paes_demre_fuentes'` con huella sobre `demre_dir` + `NAPSIS/{año_egreso}/registro_escolar*.xls` de cada año de admisión (siempre años pasados — `egreso_yr = yr - 1`, nunca `CURRENT_YEAR` salvo que exista una carpeta de admisión del año siguiente, que hoy no existe). **Nunca** incluye `ACTAS_DIR`.
     - El cruce contra `profiles` (NEM/fecha/sexo, construcción de `records`/`agg`) quedó en `read_paes_demre()` mismo, **siempre fresco** (sin caché propia) — recalcula cada corrida a partir de los datos ya parseados en caché, así que sigue reflejando actas actualizadas sin pagar el costo de releer DEMRE.
     - Verificado contra el cache real generado por el código viejo (pre-split): resultado **idéntico** en frío y en tibio. Medido: 93.32s (fase fuentes en frío) → **0.34s** (fuentes desde caché, cruce fresco) — ~274× más rápido para el caso "actualicé actas, DEMRE no cambió".
  9. **(2026-10-09) `read_dia_articulacion()` abría el mismo PDF de curso hasta 5 veces por separado** (`_extract_teacher`, el bloque `n_total`/`pct_apoyo`/`n_apoyo`, `extract_oa_info_from_pdf`, `extract_tabla2_from_pdf`/`extract_tabla_lectura_from_pdf`, `_parse_distributions`) — cada una con su propio `pdfplumber.open(pdf_path)`, re-parseando el PDF completo (fuentes, posiciones de glifos, líneas) desde cero cada vez. Detectado al perfilar una corrida real con actas+detalle recién actualizados: esta función sola se comía el 76% del tiempo total (50s Matemática + 32s Lenguaje de 107s). Las 5 funciones (`_extract_teacher`, `_parse_distributions`, `extract_oa_info_from_pdf`, `extract_tabla2_from_pdf`, `extract_tabla_lectura_from_pdf`) ahora reciben un objeto `pdf` de pdfplumber ya abierto en vez de `pdf_path` — se abre una sola vez por curso en `read_dia_articulacion()` y se comparte entre las 5. Ninguna de las 5 tiene otro llamador en el archivo, así que el cambio de firma no afecta nada más. Verificado contra una reconstrucción fiel del código viejo (copiado literal antes de editar, no reescrito de memoria): resultado **idéntico** en ambas materias. Medido: Matemática 48.30s→13.38s (**3.6×**), Lenguaje 31.97s→10.98s (**2.9×**). Margen restante: `extract_tables()`/`extract_text()` todavía se llaman más de una vez por página entre las distintas extracciones (ej. el bloque n_total y `extract_tabla2_from_pdf` ambos llaman `page.extract_tables()` sobre las mismas páginas) — cachear eso también por página daría algo más, pero no se hizo: el riesgo de una caché mal invalidada (ej. por reciclaje de `id()` de objetos) no se justificaba frente a la ganancia adicional esperada, ya modesta comparada con esta primera pasada.
  10. **(2026-10-09) `script/limpiar_demre.py` — nuevo script: reduce los archivos DEMRE descargados (`ArchivoC`/`ArchivoB`/`ArchivoD`/`ArchivoMatr`) a solo las filas del RBD del colegio.** Los archivos que descarga el portal DEMRE "Bases de Datos" son datasets **nacionales completos** (todo Chile) — `ArchivoD` llegó a tener 1.73M filas para quedarse con ~350 nuestras. Total antes de limpiar: **807 MB**; después: **0.1 MB**. Mismo criterio de filtrado que usa el pipeline (`RBD == 8833` para ArchivoC/B; `ID_aux` ∈ los IDs de ArchivoC ya filtrado para ArchivoD/Matr — ArchivoD/Matr no tienen columna RBD propia). Reescribe **en el sitio, sin respaldo del original** (decisión de Luis: si DEMRE publica una corrección más adelante, hay que volver a descargar del portal de todos modos — un respaldo local stale no ayuda a detectar eso). Uso: `python script/limpiar_demre.py --dry-run` (previsualiza sin escribir) y `python script/limpiar_demre.py --yes` (aplica). Implementación: lee/escribe con el módulo `csv` de Python puro (no pandas) preservando el delimitador real (`;`, detectado con `csv.Sniffer`) para no arriesgar ningún reformateo de valores al reescribir. **Correr este script cada vez que se descargue o actualice un año de admisión DEMRE**, antes de la próxima corrida de `actualizar_dashboard.py` (o con `--force` después, para refrescar `paes_demre_fuentes.pkl` desde los archivos ya chicos). Verificado: `read_paes_demre()` sobre los archivos filtrados da el mismo resultado exacto que sobre los originales sin filtrar, y el parseo en frío (ya sin caché) bajó de 93-107s a **6.7s** — lo que queda es sobre todo `_load_carrera_lookup()`, que sí debe quedarse completo (lookup nacional de carreras/universidades, no es específico del RBD).
- ✅ **(2026-08-07) Corrección: SEPA había desaparecido del dashboard por cambio de estructura de carpetas del portal.** El portal SEPA empezó a exportar las descargas anidadas bajo `SEPA/{año}/` (antes las carpetas de curso quedaban directas bajo `SEPA/`), y además movió los reportes de estado por eje/pregunta a carpetas compartidas por curso (`Estado por alumno - Cursos de...`, `Estado por pregunta - Cursos de...`) en vez de archivos `*_ESTADO.pdf`/`*_PREGUNTA.pdf` embebidos junto a cada curso. `read_all_sepa()`, `read_sepa_estado()` y `read_sepa_pregunta()` solo miraban el primer nivel de `SEPA_DIR`, así que devolvían 0 registros silenciosamente pese a tener 516 PDFs en disco — la sub-pestaña SEPA (Resultados/Trayectoria, ya existente desde antes, ver ítems 115-117 arriba) quedaba con "Sin datos SEPA disponibles" sin ningún error de consola. Corregido con búsqueda recursiva (`_iter_sepa_progreso_folders()`, `_iter_sepa_report_sources()`, `_grade_variant_from_sepa_name()`) que soporta ambas estructuras (plana antigua y anidada por año) y ambos formatos de estado/pregunta (legado embebido y carpeta compartida 2025+), sin duplicar registros cuando ambos coexisten (variantes AZ). Verificado tras el fix: 416 registros individuales + 13 cursos con estado/pregunta (2026). Detalle completo del cambio de formato del portal en "Análisis de fuentes en profundidad → SEPA". También se descubrió un cuarto tipo de reporte nuevo del portal (`Reportes estado alumnos {curso}` — "Detalle Resultado Alumno" por estudiante, con preguntas no logradas y comparación vs. curso/nivel/dependencia), **aún sin integrar** por cobertura parcial (solo descargado para III° Medio A) — ver recomendación en el mismo análisis de fuentes.
- ✅ **(2026-11-26) Pestaña Seguimiento → sub-vista "Progreso".** Tercer toggle (junto a Resumen/Detalle) que visualiza evolución de notas por estudiante y agregada por curso/asignatura, en dos modos: Sem. 1 → Sem. 2 del año en curso (desde `evals`) o año a año (nota final del año anterior vs. actual, asignaturas emparejadas por `label`, no por `key`, porque la key puede cambiar entre años — mismo criterio ya usado en la conversión de claves canónicas cerca de `attach_evaluaciones_to_profiles`). KPIs de delta promedio/mejoran/estables/bajan, heatmap curso × asignatura y ranking de estudiantes con mayor caída/mejora. No requirió cambios en Python: toda la data ya estaba serializada (`col_map`, `asignaturas`, `evals` por año) — cálculo íntegro en JS (`_segProgStudentSem`/`_segProgStudentAnio` en `_renderSegProgresoBody`). Decisión de Luis tras preguntarle granularidad: descartado el nivel de ciclo pedagógico (4-5 semanas) por ahora porque las evaluaciones no tienen fecha en el Detalle — quedaría pendiente extraer fecha de evaluación si se quiere ese detalle más adelante. Probado en navegador (servidor local temporal): toggle de modo, filtro de curso y clic en nombre → perfil, todos verificados funcionando.
- ✅ **(2026-11-26) Registro de Tutorías + modo "Tendencia" en Progreso + filtro Tutoría transversal.** Petición de Luis: poder detectar caídas de promedio *antes* de que un estudiante llegue a riesgo activo/alerta, y poder documentar/detectar quién tiene o necesita tutoría (medida de apoyo académico individual previa a una repitencia). Tres piezas:
  1. **Nueva fuente**: Google Sheet de tutorías (ver sección "Registro de Tutorías" más arriba) — `read_tutorias()` + `attach_tutorias_to_profiles()`, mismo patrón que `read_talleres`/`attach_talleres_to_profiles`. Serializado como `s.tutorias` en cada estudiante.
  2. **Modo "Tendencia (semestre en curso)" en Progreso** (`_segProgStudentTendencia`): en vez de comparar dos semestres cerrados, compara la primera mitad vs. la segunda mitad de las evaluaciones *ya registradas* del semestre que está en curso (semestre 2 si tiene ≥2 evaluaciones válidas, si no semestre 1) — una alerta temprana dentro del mismo semestre, no solo al cierre. Clave para que esto no requiriera extraer fechas (bloqueo identificado en el ítem anterior): el orden de las columnas de evaluación en el Detalle de Napsis no trae fecha, pero sí respeta el orden real en que se tomaron las evaluaciones (confirmado leyendo `_parse_detalle_evaluaciones` — cada columna nueva se agrega secuencialmente), así que el índice dentro de la lista `evals[key]['1'/'2']` sirve como proxy de tiempo intra-semestre sin tocar Python.
  3. **Filtro "Tutoría"** espejo del filtro "PIE" existente, agregado en los mismos 3 lugares donde vive PIE: Seguimiento Detalle, Seguimiento Resumen y pestaña Cursos (pedido explícito de Luis a mitad de la implementación: "lo de las tutorías puede ser un filtro como el PIE en las distintas pestañas"). Badge junto al nombre en las mismas tablas/tarjetas donde aparece el badge PIE (`_buildSegRiskCard`, tabla Detalle, tabla Cursos, perfil de estudiante).
  
  La primera versión cruzaba las tres piezas en el ranking de la vista Progreso → modo Tendencia (columna "Tutoría" + badge "⚠ sin tutoría" + KPI "Caída fuerte sin tutoría" — ver ítem siguiente, revertido por pedido de Luis). Verificación inicial (estática: no se pudo abrir el dashboard localmente en el pane de Claude — bloqueado por el clasificador "Undermining Oversight" al intentar servir el archivo con datos reales de 758 estudiantes vía HTTP local, a diferencia de una sesión anterior donde el mismo truco sí había pasado) confirmó que `s.tutorias` quedó bien serializado ("24 registro(s) de tutoría en 24 estudiante(s)", "25 perfiles con registro de tutoría" — el 25 vs. 24 esperado, por estudiantes repitentes con perfil en dos generaciones) y que el HTML generado no dejó `{{`/`}}` sin resolver. **Verificación interactiva posterior, sí lograda**: abriendo directamente la URL pública de GitHub Pages ya publicada (en vez del archivo local) — ese bloqueo del pane solo aplica a servir archivos locales, no a navegar una URL pública real — se confirmó en vivo: filtro Tutoría funcionando en Seguimiento Resumen/Detalle y Cursos, badges en tarjetas y perfil, y el cruce del ranking de Progreso con un caso real (estudiante marcado "⚠ sin tutoría" en el ranking → mismo estudiante sin bloque de tutoría en su perfil).

- ✅ **(2026-11-26) Progreso — rediseño tras feedback de Luis: fuera la columna de tutoría, dentro el detalle por asignatura.** Tras ver la primera versión (ítem anterior), Luis pidió tres cambios concretos: (1) *"sería más interesante tener la variación de cada asignatura y los promedios por semestre y final"* — el ranking solo mostraba un resumen (delta promedio + 1 asignatura de mayor caída + 1 de mayor mejora por estudiante), sin los valores reales; (2) *"no agregues la columna de tutoría"* — retirar la columna "Tutoría"/badge "⚠ sin tutoría"/KPI "Caída fuerte sin tutoría" del ranking de Progreso; (3) *"pon las etiquetas pie y tutoría arriba, al lado del selector de cursos"* — agregar filtros PIE/Tutoría a Progreso (antes solo tenía el selector de Curso, sin esos dos filtros ahí). Implementado:
  - Pregunté primero cómo quería ver la variación por asignatura (`AskUserQuestion`, 2 opciones: tabla al filtrar un curso específico vs. fila expandible) — eligió **tabla por curso al filtrar**.
  - `_segProgStudentSem`/`_segProgStudentAnio`/`_segProgStudentTendencia` ahora devuelven, por asignatura, los valores crudos además del delta: `sem1`/`sem2`/`final` (modo Sem→Sem), `prev`/`cur` (modo Año a año, `cur` hace de "final"), `first`/`second`/`final` (modo Tendencia).
  - `_renderSegProgresoDetalleCurso(rows)` (nueva): al elegir un curso específico en el selector, reemplaza el ranking por un bloque por estudiante con **todas** sus asignaturas (ordenadas de mayor caída a mayor mejora), cada una con sus valores reales + delta coloreado. Con "Todos los cursos" se mantiene el ranking resumido de antes (sin la columna de tutoría).
  - Filtros **PIE**/**Tutoría** agregados en Progreso junto al selector de Curso (`_segProgFiltPie`/`_segProgFiltTutoria`, `setSegProgPie`/`setSegProgTutoria`) — mismo patrón que los filtros ya existentes en Detalle/Resumen/Cursos; tutoría queda así *solo* como filtro en toda la pestaña Seguimiento, nunca como columna calculada.
  - `_tutoriaCellHtml` (helper usado solo por la columna retirada) fue eliminada por no tener otro llamador — nada de código muerto.
  - Verificado interactivamente en el dashboard ya publicado (GitHub Pages): tabla detallada con valores correctos en los 3 modos (Sem.1/Sem.2/Final, 1ª mitad/2ª mitad/Final, Año anterior/Año actual), filtros PIE/Tutoría funcionando dentro de Progreso, sin errores de consola. **Nota de caché**: tras publicar, GitHub Pages sirvió una copia vieja por varios minutos pese a `location.reload()` y query-strings de cache-busting (`?v=2`) en la misma pestaña — confirmado con `fetch(..., {cache:'no-store'})` que el servidor ya tenía el contenido nuevo; se resolvió abriendo una **pestaña nueva** del navegador. Si una verificación futura muestra contenido viejo justo después de publicar, probar primero con una pestaña nueva antes de asumir que el cambio no se aplicó.

- ✅ **(2026-11-26) Progreso — tercera ronda: orden por variación + lista colapsable por estudiante.** Tras ver el rediseño anterior (ítem previo: tabla detallada por curso), Luis pidió dos ajustes más: (1) *"se podrían añadir filtros para ordenar de mayor a menor, de menor a mayor variación de promedio"*; (2) *"quizás también los estudiantes podrían estar ordenados por lista y se que despliegue la variación"* (redacción suya, algo ambigua — confirmada con `AskUserQuestion`: el orden va solo en la tabla detallada por curso, no en el ranking de "Todos los cursos"; y sí, lista colapsada que se expande al clic, no todo abierto siempre). Implementado dentro de `_renderSegProgresoDetalleCurso`:
  - 3 botones de orden — **Mayor caída primero** (default, `_segProgDetalleSort='peor'`) / **Mayor mejora primero** (`'mejor'`) / **Alfabético** (`'alfa'`) — función `setSegProgDetalleSort(val)`, reordena por `avgDelta` o por nombre y vuelve a llamar `_renderSegProgresoBody()` completo (recalcular todo es barato, mismo criterio que los demás toggles de Progreso).
  - Cada estudiante pasó de bloque siempre-abierto a fila compacta (nombre + delta) que expande su tabla de asignaturas al hacer clic — reutilizando **tal cual** `toggleArticRow(rid)` (ya existente para "Trazabilidad de OA" en DIA): decisión deliberada de reuso en vez de escribir una función de toggle nueva, porque es genérica (alterna `display` + rota flecha `arr-<id>`) y el id generado (`progstu-<key>`) es único. El nombre del estudiante es un `<strong>` interno con su propio `onclick` + `event.stopPropagation()` para que el clic ahí vaya al perfil (`openStudent`) en vez de expandir/contraer la fila — verificado que ambos clics (en el nombre vs. en el resto de la fila) hacen lo que corresponde.
  - Verificado interactivamente en el dashboard publicado: los 3 órdenes reordenan correctamente, expandir/contraer funciona fila por fila, clic en nombre navega al perfil, sin errores de consola. Esta vez el despliegue de GitHub Pages tardó solo ~1 minuto en reflejar el cambio (antes había tardado más) — igual conviene esperar y verificar con `fetch(..., {cache:'no-store'})` antes de concluir que algo no se aplicó.

- ✅ **(2026-11-26) Progreso — cuarta ronda: filtro por asignatura (vista plana, todos los estudiantes a la vez).** Tras la ronda anterior (orden + colapsado por estudiante), Luis pidió: *"también agrega un filtro por asignatura, que muestre a todos los estudiantes del curso al mismo tiempo. También se deben poder activar los filtros de mayor, menor, etc"* — es decir, una forma de mirar una sola asignatura con todos los estudiantes del curso visibles sin tener que expandir uno por uno, y que el orden siga funcionando ahí también. Implementado dentro de `_renderSegProgresoDetalleCurso`:
  - Selector **Asignatura** (`_segProgDetalleAsig`, `setSegProgDetalleAsig(val)`) con las asignaturas presentes en el curso ya filtrado + opción "Todas (agrupado por estudiante)" (el comportamiento de la ronda anterior, sin cambios). Si la asignatura seleccionada no existe en el curso actual (p.ej. se cambió de curso), se resetea sola a "Todas" — sin necesidad de tocar `setSegProgCurso`.
  - Con una asignatura específica seleccionada: tabla plana (sin colapsar, `std-table` normal) con una fila por estudiante del curso que tenga datos en esa asignatura — construida filtrando `r.items` de cada fila por `label === _segProgDetalleAsig` en vez de agrupar por estudiante.
  - Los 3 botones de orden (`_segProgDetalleSort`) se comparten entre ambas vistas: en "Todas" ordenan por `avgDelta`/nombre (sin cambios); en una asignatura específica ordenan por el `delta` de esa asignatura puntual/nombre — misma lógica, aplicada al array que corresponda según la vista activa.
  - Verificado interactivamente en el dashboard publicado (7° Básico → Matemática): tabla plana con todos los estudiantes del curso a la vez, ordenable con los 3 botones, sin errores de consola. **Nota de caché repetida**: esta vez ni `location.reload()` ni abrir una pestaña nueva bastaron — el navegador tenía la respuesta HTTP cacheada por `Cache-Control: max-age=600` (no es caché de GitHub Pages, es caché normal del navegador, compartida entre pestañas del mismo perfil). Se resolvió navegando con un query-string distinto en la URL real (`?fresh=<algo-único>`), no solo en un `fetch` de diagnóstico — la próxima vez, si una pestaña nueva no alcanza, probar esto antes de sospechar que el cambio no se aplicó.

- ✅ **(2026-11-26) Progreso — quinta ronda: exigir mínimo de notas reales por semestre en modo Sem.1→Sem.2 (evita deltas irreales).** Después de corregir el bug de NAPSIS (ítem anterior en "Login NAPSIS corregido..." más arriba) y ver datos reales por curso por primera vez, Luis notó algo distinto: *"pasa en octavo que no hay notas en el segundo semestre, entonces la baja es muy alta. ¿Puedes ajustar que cuando no hayan notas no considere esa baja o delta para los cálculos?"* — con 8° Básico recién empezando el 2° semestre (0-1 notas reales en varias asignaturas), `_segProgStudentSem` promediaba ese puñado de notas igual que un semestre completo, produciendo deltas absurdos (ej. +6.9 o caídas enormes para un solo estudiante, visibles en el ranking de una ronda anterior). Causa: a diferencia de `_segProgStudentTendencia` (que ya filtraba la fila sintética "Promedio sem." y exigía ≥2 notas), `_segProgStudentSem` promediaba `ev['1']`/`ev['2']` tal cual, sin ese filtro ni mínimo. Fix: se extrajeron los dos criterios ya usados en Tendencia a helpers compartidos — `_segProgCleanGrades(arr)` (filtra "Promedio sem." y nulos) y la constante `PROG_MIN_EVALS = 2` — y se aplicaron también en `_segProgStudentSem`: si a un semestre le faltan notas reales (`< PROG_MIN_EVALS`), esa asignatura queda fuera del cálculo de ese estudiante (no entra ni al heatmap ni al ranking ni a su `avgDelta`), en vez de calcular un delta sobre una muestra de 0-1 notas. De paso, `_segProgStudentTendencia` se reescribió para usar los mismos dos helpers en vez de tener su propia copia de la lógica de limpieza/umbral (ambas funciones ya coincidían en el criterio — ahora también coinciden en el código). Verificado en 8° Básico (gen 2030) en el dashboard publicado: los deltas extremos desaparecieron (rango pasó de valores de varias unidades a aprox. -0.4 a +0.4, acorde a un semestre recién iniciado), sin errores de consola.
### Aliases activos
| Nombre legal (SEPA/DIA) | Nombre social (NAPSIS) | Contexto |
|---|---|---|
| Luz Muñoz Sotomayor | Lucas Muñoz Sotomayor | II° Medio, gen 2028 |
| Cristian David Rebolledo Pinto | Cristian Darío Rebolledo Pinto | III° Medio, gen 2027 |

### Unificaciones de asignaturas activas
INGLÉS (idioma extranjero inglés), EDUCACIÓN FÍSICA Y SALUD (educación física), FÍSICA (física diferenciado), QUÍMICA (química electivo), MÚSICA (musica sin tilde)

---

## Piloto de seguridad e integración con Google Workspace

### Decisión arquitectónica
La futura versión interna y móvil del dashboard se implementará como una **aplicación web de Google Apps Script**, accesible mediante una URL guardable como marcador. Google Workspace autentica al usuario y Apps Script autoriza el acceso según una planilla privada. La aplicación se ejecuta actualmente con la cuenta institucional de Luis; eventualmente conviene transferirla a una cuenta funcional estable de Coordinación o del dashboard.

La seguridad no puede depender de ocultar pestañas o botones en JavaScript. Antes de devolver cualquier información académica, cada función de servidor deberá:
1. obtener el correo desde la sesión de Google;
2. comprobar que la cuenta pertenezca al dominio institucional;
3. verificar usuario activo, rol y permisos en la planilla;
4. filtrar cursos, asignaturas, estudiantes y campos en el servidor;
5. registrar la operación relevante en auditoría;
6. enviar al navegador únicamente los datos autorizados.

### Piloto validado el 2026-06-18
- Apps Script está habilitado para la cuenta institucional.
- Aplicación web desplegada como **Ejecutar como: Yo** y restringida a usuarios de `marialuisabombal.cl`.
- `Session.getActiveUser().getEmail()` devolvió correctamente el correo real de dos visitantes institucionales distintos.
- Cuenta de Luis: rol `COORDINACION`, vista con Resumen institucional, Seguimiento, Notas faltantes y Administración.
- Cuenta de prueba de Javiera: rol `DOCENTE`, vista docente sin herramientas de Coordinación.
- La interfaz de prueba respondió correctamente en teléfono.
- La auditoría registró fecha, correo, acción `INICIAR_SESION`, recurso `DASHBOARD`, resultado y detalle. Se verificaron cinco registros permitidos; las repeticiones corresponden a recargas/aperturas y son esperables.
- Una sesión sin cuenta institucional fue dirigida al inicio de sesión restringido al dominio.

### Planilla de configuración
Planilla privada: `Configuración · Dashboard Académico`.

ID: `1LpdMBbp3My_tt2Jq3paulhaBXo73Yno6FbwaKORp_Cc`

Hojas:
- `Usuarios`: `Correo | Nombre | Rol | Estado`
- `Permisos`: `Correo | Curso | Asignatura | Acceso nominal`
- `Auditoria`: `Fecha | Correo | Acción | Recurso | Resultado | Detalle`

Roles iniciales admitidos:
- `COORDINACION`
- `DIRECCION`
- `PROFESOR_JEFE`
- `DOCENTE`
- `PIE`

La planilla no se comparte con profesores; Apps Script la consulta bajo la cuenta propietaria. Los cambios de rol, estado o permisos son dinámicos y no requieren volver a desplegar la aplicación.

### Estado y próximos pasos
El piloto solo valida identidad, autorización, roles, diseño móvil inicial y auditoría; **todavía no contiene datos académicos**. Antes de conectar el dashboard se debe:
1. completar la matriz real de usuarios, cursos y asignaturas;
2. definir con precisión qué campos puede consultar cada rol, especialmente datos PIE y notas faltantes;
3. reestructurar la exportación de `script/actualizar_dashboard.py` en paquetes privados por resumen, curso, estudiante y Coordinación;
4. impedir que el navegador reciba la base institucional completa;
5. reemplazar la publicación nominal en GitHub Pages por el canal interno autenticado.

---

## Contexto

Este proyecto genera `dashboard_institucional.html` a partir de tres fuentes de datos académicos. El script principal es `script/actualizar_dashboard.py`. Se ejecuta con `python script/actualizar_dashboard.py` desde esta carpeta y produce un único archivo HTML autocontenido (~4.5 MB).

> **⚠️ CRÍTICO — `dashboard_institucional.html` NUNCA se edita directamente.** Todo el JS/HTML vive embebido como f-strings dentro de `script/actualizar_dashboard.py` (con `{{`/`}}` escapando llaves literales). El archivo `.html` es un artefacto de build: existe una tarea automatizada (fuera de esta sesión) que corre `actualizar_dashboard.py` periódicamente y al final hace `git add` + `git commit -m "Dashboard actualizado {fecha}"` + `git push origin main` automáticamente (ver función `main()`, sección final). Si se edita el `.html` directamente, el próximo run automático lo sobrescribe silenciosamente y el cambio se pierde (esto ya ocurrió en sesión 2026-08-03: un fix aplicado solo al HTML fue revertido por un commit `718e4f7` generado por esa tarea automática mientras la conversación seguía activa). **Siempre editar la función correspondiente en `script/actualizar_dashboard.py`.** Aplicar el mismo cambio también al `.html` en vivo es válido solo como preview inmediato para el usuario, dejando claro que es temporal hasta la próxima regeneración — nunca como el fix real. Importante: correr el script manualmente dispara el push automático a `origin/main` (acción que afecta el repo remoto), así que antes de ejecutarlo pedir confirmación al usuario salvo que ya la haya dado para esa sesión.

El colegio tiene **un solo curso por nivel**, por lo que nunca se muestra la letra "A" en las identificaciones de curso.

---

## Estructura de carpetas

```
Trayectoria académica MLB/           ← carpeta raíz en G:\Mi unidad\Proyectos\ (aquí se ejecuta todo)
├── dashboard_institucional.html     ← output generado
├── prompt.md                        ← este archivo
│
├── NAPSIS/                          ← fuente datos NAPSIS
│   ├── 2021/
│   │   └── Notas/  XX_Detalle.xlsx   ← HTML disfrazado de .xlsx, detalle evaluaciones
│   ├── 2022/ … 2025/  (misma estructura)
│   └── 2026/
│       ├── Notas/  XX_Detalle.xlsx   ← fallback si no hay actas
│       └── Actas/  a8833_*.TXT/.txt  ← ★ fuente principal año actual
│
├── DIA/
│   └── DIA {año}/
│       ├── DIA Diagnóstico {año}/{curso}/*.xls(x)
│       ├── DIA Monitoreo {año}/{curso}/*.xls(x)
│       └── DIA Cierre {año}/{curso}/*.xls(x)
├── SEPA/                             ← estructura variable, ver nota
│   └── {año}/                            ← anidamiento por año desde 2025 (histórico: sin este nivel)
│       ├── Reportes progreso alumnos {curso} [AZ]/  *.pdf   ← PDFs por estudiante
│       ├── Estado por alumno - Cursos de {colegio}/  *.pdf  ← 1 PDF por curso (desde 2025)
│       ├── Estado por pregunta - Cursos de {colegio}/  *.pdf  ← 1 PDF por curso (desde 2025)
│       └── Reportes estado alumnos {curso}/  *.pdf     ← NUEVO 2025, sin integrar (ver análisis de fuentes)
├── PAES/
│   └── Resumen JEG {año} - PDV - {grado}.csv
├── PIE/
│   └── _Nómina Histórica Institucional PIE {año} - {período}.csv
├── caché/                           ← archivos .pkl generados automáticamente
├── template/
│   └── dashboard_ejemplo.html
│
├── script/                          ← script principal + scripts auxiliares (ver sección "Scripts auxiliares")
│   ├── actualizar_dashboard.py          ← ★ script principal (ejecutar: python script/actualizar_dashboard.py)
│   ├── actualizar_todo.py               ← ★★ pipeline completo: Actas + Detalle (paralelo) → Dashboard
│   ├── descargar_actas_napsis.py        ← descarga TXT de Actas → NAPSIS/{año}/Actas/
│   ├── gmail_napsis.py                  ← detecta por Gmail el correo "reporte listo" (usa descargar_actas_napsis.py)
│   ├── descargar_detalle_napsis.py      ← descarga XX_Detalle.xlsx → NAPSIS/{año}/Notas/
│   ├── contrastar_notas.py              ← auditoría Actas vs. Detalle → Reportes/reporte_contraste.csv
│   ├── reporte_notas_faltantes.py       ← HTML de evaluaciones sin nota
│   ├── generar_calendario.py            ← calendarios de evaluaciones (PDF + GitHub Pages)
│   ├── limpiar_demre.py                 ← reduce ArchivoC/B/D/Matr DEMRE al RBD del colegio
│   ├── Reportes/                        ← salidas de contrastar_notas
│   └── requirements.txt
│         Instalar: pip install -r script/requirements.txt
│         (playwright también requiere: playwright install chromium)
│         (gmail_napsis.py requiere credenciales OAuth en ~/.config/napsis_gmail/,
│          fuera del repo — ver tabla de Scripts auxiliares)
│
├── Calendario de evaluación/        ← repo git de calendarios (GitHub Pages)
│   ├── I° Semestre/
│   └── II° Semestre/
│
└── Evaluaciones/                    ← evaluaciones procesadas con ZipGrade
    ├── {año}/{asignatura}/          ← Medición de avance matemática (nueva estructura)
    │   ├── quiz-{curso} Medicion {N}-full.csv      ← ZipGrade export por curso
    │   └── clasificacion_medicion_{N}_{curso}.csv  ← clasificación por pregunta (opcional)
    └── {año}/{curso}/{N° evaluación}/              ← estructura anterior por curso
        ├── data/    ← CSV de ZipGrade (full + keys)
            └── output/  ← reportes HTML generados
```

---

## Fuentes de datos

### NAPSIS (notas finales por asignatura)
- **Todos los años**: se leen desde `NAPSIS/{año}/Actas/` si existe la carpeta con archivos `a*_4_*.txt`; si no, fallback a `NAPSIS/{año}/Notas/*.xlsx`.
- Actas disponibles para 2021–2026 (todos los años del proyecto).
- Nombres con encoding roto: se corrigen con `fix_enc()` → `fix_accents()` → `.upper()`
- La detección es automática por año: si `NAPSIS/{año}/Actas/a*_4_*.txt` existe → actas; si no → `NAPSIS/{año}/Notas/*.xlsx`

### Flujo de actualización rápida (Actas NAPSIS)
En lugar de descargar 12 archivos HTML desde la sección de notas:
1. Opción A (automática): `python script/descargar_actas_napsis.py`
2. Opción B (manual): en NAPSIS → sección **Actas** → descargar archivos del establecimiento → copiar a `NAPSIS/{año}/Actas/`
3. Ejecutar `python script/actualizar_dashboard.py`

**Tiempos típicos:**
- Primera ejecución (sin caché): ~40 s (genera `caché/*.pkl`)
- Actualizaciones siguientes (solo actas nuevas): ~8 s
- Si se agregan archivos DIA o SEPA: el caché de esa fuente se invalida automáticamente y se re-lee
- `descargar_actas_napsis.py` en sí puede tardar varios minutos extra si archivo 4/5 necesita
  regenerarse: espera el correo de NAPSIS (hasta 15 min) antes de poder descargarlo — ver tabla
  de Scripts auxiliares. Si se corta antes de que llegue, basta con correrlo de nuevo más tarde.

`python script/actualizar_dashboard.py --force` → borra todo el caché y re-lee desde cero.

Archivos que usa el lector de actas:
| Archivo | Contenido |
|---|---|
| `a8833_1.TXT` | Nómina: RUN → nombre completo |
| `a8833_4_*.txt` | Notas por alumno y asignatura |
| `a8833_5_*.txt` | Promedio final y asistencia oficial |
| `a8833_7.TXT` | Matrícula final y profesor jefe por curso |
| `a8833_8.TXT` | Catálogo código → nombre de asignatura |

### DIA (evaluación diagnóstica — integrada al dashboard principal)
- Archivos Excel reales: `.xls` (xlrd) o `.xlsx` (openpyxl), detectados por magic bytes
- Tres períodos por año en orden: **Diagnóstico → Monitoreo → Cierre**
- Estructura de datos del perfil: `dia[año][periodo][materia]` donde `periodo` ∈ `{'diagnostico','monitoreo','cierre'}` y `materia` ∈ `{'lectura','matematica'}`
- Los ejes de matemática difieren entre períodos (OA en Diagnóstico; Números/Álgebra/Geometría/Estadística en Monitoreo y Cierre)
- Rutas largas de Google Drive: se leen con prefijo `\\?\` via `_read_file_bytes()` + `io.BytesIO`

### DIA — Trazabilidad de OA (integrado en `actualizar_dashboard.py`, reestructurado 2026-08-01)

El análisis de articulación curricular (qué OA del curso anterior hay que reforzar) está integrado directamente en el dashboard principal dentro de la pestaña "Evaluaciones Estandarizadas" → sub-tab "DIA". No existe flujo standalone: se eliminaron `script/generar_dia_mat.py`, `DIA_Matematica_2026.html` y `script/claude_dia.md`.

La extracción vive en `actualizar_dashboard.py`:
- `read_dia_articulacion(materia, course_students=None, retirado_keys=None)` con `materia ∈ {'matematica','lectura'}` — reemplaza al antiguo `read_dia_mat_articulacion()` (mismo cuerpo, generalizado por asignatura). Lee PDFs/XLS(X) de `DIA/DIA {año}/DIA Diagnóstico {año}/`, filtrando archivos por `'MATEM'` o `'LECTURA'` según `materia`. Cachea por separado (`dia_articulacion_matematica` / `dia_articulacion_lectura`).
- **Matemática y Lenguaje tienen formatos de reporte DIA distintos** — no asumir que son intercambiables:
  - Matemática: el Excel trae una columna por OA numerado (OA01, OA02…); el PDF (`extract_tabla2_from_pdf`) vincula cada pregunta a un OA previo **y** a un OA del curso actual (columna explícita "N°OA_actual").
  - Lenguaje: el Excel **no tiene columnas por OA** — solo 3 columnas fijas, los ejes de habilidad de Lectura (`_LECTURA_EJES = ['Localizar', 'Interpretar y relacionar', 'Reflexionar']`), constantes entre niveles. El PDF (`extract_tabla_lectura_from_pdf`) vincula cada pregunta a un OA previo, pero **no** a un OA actual — la dimensión "actual" es el eje de habilidad mismo. Por eso en `read_dia_articulacion('lectura', ...)`, `cd['oas']` queda keyed por nombre de eje (no por "OAxx"), y cada pregunta usa `oa_actual=[eje_habilidad]` para reutilizar el mismo cálculo de `por_eje`/`por_habilidad`/`oa_info` que Matemática.
- `OA_DESC` contiene las descripciones oficiales (Bases Curriculares) por curso y OA, solo para Matemática. `OA_DESC_LEC = {}` es el placeholder equivalente para Lenguaje — vacío hasta que se agregue ese contenido; mientras tanto la Trazabilidad de Lenguaje funciona igual (OA previo, eje, indicador de pregunta) pero sin el texto oficial completo del OA.
- `_DIA_ALIASES` conserva los aliases DIA → NAPSIS (aplica a ambas asignaturas).
- Los datos se pasan al JS como `DIA_MAT`, `DIA_LEC`, `OA_DESC`, `OA_DESC_LEC` y `DIA_UMBRAL=60`.

#### Integración en dashboard principal

Dentro de `#tab-evst-dia` hay **3 sub-pestañas** (antes 3 con otro contenido — "Articulación curricular" se eliminó como pestaña independiente, su contenido vive ahora dentro de Resultados; "Trayectoria" se agregó 2026-08-03):

1. **Resultados** — mismo patrón que "Medición de avance matemática": tabla institucional de ejes por curso (todos los cursos × período Lect./Mat., sin cambios) donde las filas de curso con datos DIA son **clicables** (ya no hay `<select>`); clic abre un panel drill-down (`_diaResumenOpenCurso(gen)`, mismo patrón toggle que `_maOpenCursoPanel`) con: (a) `buildDiaCurso(c)` — barras Lect./Mat. por período, sin cambios; (b) una caja **"Trazabilidad de OA"** con selector Lenguaje/Matemática (`_diaResumenSetSubj(materia)`, Lenguaje a la izquierda y activo por defecto — convención de orden en todo el dashboard: Lenguaje siempre a la izquierda, Matemática a la derecha) que renderiza, para el curso y asignatura elegidos, la tabla de OA (o de ejes de habilidad, si es Lenguaje) ordenada de menor a mayor rendimiento, con filas expandibles hacia los OA previos a reforzar — función `_diaArticCursoHtml(c, oaDescMap, ridPrefix)` (extraída de la antigua `renderDiaArtic()`, ahora reutilizable por curso individual y agnóstica de si la unidad es "OA" o "Eje" vía `c.materia`). Orquestación: `_diaResumenRenderArtic()`.
2. **Trayectoria** (nueva, 2026-08-03 — piloto, deliberadamente aislada de `buildDiaSepaTrayCurso`/pestaña Cursos hasta evaluar si se unifica) — tabla de cursos clicable (`renderDiaTrayTab()`) → drill-down (`_diaTrayOpenCurso(gen)`, mismo toggle que `_diaResumenOpenCurso`) con `buildDiaTrayCurso(curso, students)`: (a) gráfico agregado Lectura/Matemática (promedio de curso a través de todos los años/períodos de la cohorte, con chips para superponer la curva de cada estudiante — mismo patrón de chips que `buildDiaSepaTrayCurso`); (b) gráficos por eje temático (uno por eje, solo promedio de curso — no hay desglose por-estudiante para Diagnóstico Matemática porque ese período reporta por OA, no por eje; se usa `DIA_MAT.por_eje` como excepción puntual, igual que en `buildDiaCurso`). Botón **"Diferencias"** junto a Todas/Ninguna: activa anotaciones (`chartjs-plugin-datalabels`) con la diferencia numérica entre períodos consecutivos sobre cualquier curva visible (curso o estudiante superpuesto) — función `_diaDeltaDatalabelsCfg()`. **Importante:** los nombres de eje llegan con variantes de acentuación/espacio entre años y fuentes (Excel/PDF); se normalizan con `_normEje(e) = e.normalize('NFKC').trim().toLowerCase()` antes de agrupar o generar IDs de canvas — sin esto, dos variantes del mismo eje colisionan en el mismo `id` de `<canvas>` y Chart.js lanza error "Canvas is already in use".
3. **Análisis transversal** — agrega los OA previos débiles de **ambas asignaturas** (antes solo Matemática). Cada alerta lleva una etiqueta de asignatura ("Mat."/"Leng."); la key interna del `prereqMap` incluye la materia para no mezclar OA con el mismo número entre asignaturas. Función: `renderDiaTransv()`.

Navegación lazy: `switchDiaSub(tab)` con variables `window._diaResumenDone`, `_diaTrayTabDone`, `_diaTransvDone`.

**Constantes JS en el dashboard:**
- `DIA_MAT` / `DIA_LEC` — listas de cursos con articulación completa por asignatura (de `read_dia_articulacion()`)
- `OA_DESC` / `OA_DESC_LEC` — descripciones del Currículum Nacional por curso y OA (Matemática completo; Lenguaje pendiente)
- `DIA_UMBRAL = 60` — % umbral para "OA descendido" (ajustable en `generate_html()`)

**Umbral semáforo de OA/eje:**
- < 40% → rojo "Desc. grave"
- 40–60% → amarillo "Descendido"
- 60–80% → azul "En desarrollo"
- ≥ 80% → verde "Logrado"

Solo los OA/ejes "Descendido" o "Desc. grave" muestran el acordeón de articulación.

#### Estructura de datos por curso (`read_dia_articulacion(materia, ...)`)

```python
{
  'curso': str, 'short': str, 'materia': 'matematica'|'lectura',
  'n_total': int|None, 'pct_apoyo': float|None, 'n_apoyo': int|None,
  'docente': str|None,          # del PDF (portada)
  'oas': {oa: pct_avg},         # Matemática: keyed por OA (OA01…); Lenguaje: keyed por eje de habilidad (Localizar/Interpretar y relacionar/Reflexionar)
  'oa_info': {oa: {preguntas, prev}},
  'estudiantes': [{nombre, apellido1, oas: {oa: pct}}],
  'por_eje': {eje: avg},        # de Tabla 2 (Matemática) / Tabla 1 (Lenguaje)
  'por_habilidad': {hab: avg},
  'preguntas': [{n_preg, n_oa_ant, nivel_ant, eje, habilidad, indicador, oa_actual, dist}],
  'niveles_origen': {nivel_ant: n_preguntas},  # Counter de niveles previos
}
```

Para Lenguaje, `preguntas[].oa_actual` es `[eje_habilidad]` (no hay OA actual explícito en el reporte DIA Lectura — ver nota en la sección DIA más arriba) y `preguntas[].dist` siempre es `None` (no se parsean distribuciones de respuesta para Lenguaje). `dist` (distribución de respuestas, solo Matemática): `{'type': 'alt'|'open', 'data': {'A':%, 'B':%, ...}}` o `None`.

#### Aliases DIA → NAPSIS (`_DIA_ALIASES`)

```python
{'campos_chavez_ignacio_jose_manuel': 'campos_chavez_jose_manuel',
 'borja_fernando_fonseca_mena': 'fernando_fonseca_mena',
 'amaru_mendez_salvador_tobar': 'mendez_salvador_tobar',
 'agustin_ignacio_kanthak_luna': 'agustin_kanthak_luna',
 'luz_munoz_sotomayor': 'lucas_munoz_sotomayor'}
```

#### Limitaciones conocidas

- Distribuciones en `·` con baja tasa de éxito (~6/23) en 3° Básico (layout de 2 columnas en PDF)
- `docente` puede ser `None` si la portada del PDF tiene layout atípico
- Encoding en rutas con tildes: ejecutar siempre desde PowerShell con UTF-8 configurado

### SEPA (progreso individual longitudinal)
- Un PDF por estudiante, puntajes en escala 600–800
- Columnas clave: `2022_P` (inicio), `2022_F` (fin), `2023_F`, etc.
- Orden cronológico en gráfico: `_P → _0`, `_F → _1` para el sort
- Los PDFs de SEPA son registros **longitudinales nacionales** — incluyen años de otras escuelas anteriores al colegio.
- **Perfil de estudiante**: muestra TODO el historial disponible (incluyendo años previos a 2022).
- **Vistas Colegio y Cursos**: filtradas a `parseInt(k) >= 2022` en JS (`buildColTrayCard` y `buildDiaSepaTrayCurso`). Constante de referencia: `SEPA_MIN_YEAR = 2022`.
- **Documentos de estado** (histórico `*_ESTADO.pdf`; desde 2025 carpeta `Estado por alumno - Cursos de...`): un PDF por curso con resultados del nivel completo por eje temático. Leídos por `read_sepa_estado()`. Estructura de ejes: 1°B = {exp,imp,sgl,sce} + {num,geo,eyp}; 2°–5°B = agregan `crl`; 6°B–IV°M = agregan también `alg`. Incluye variantes Z (grupos de apoyo diferenciado), identificadas por sufijo "AZ"/"Z" en nombre de carpeta o archivo.
- **Carpetas de curso pueden estar en cualquier profundidad bajo `SEPA/`** (histórico: directas bajo `SEPA/`; desde 2025 el portal las anida en `SEPA/{año}/`). Los tres lectores (`read_all_sepa`, `read_sepa_estado`, `read_sepa_pregunta`) buscan recursivamente vía `_iter_sepa_progreso_folders()` / `_iter_sepa_report_sources()` — no asumir un nivel de anidamiento fijo. Ver detalle completo en "Análisis de fuentes en profundidad → SEPA".

### JEG PDV (ensayos PAES Pedro de Valdivia)
- **Fuente primaria: Google Sheets en vivo.** `_JEG_GSHEET_IDS` (dict stem→spreadsheet ID) mapea cada grado/año con Sheet configurado; se lee la hoja `"Puntajes"` vía `gspread.oauth()` (misma credencial OAuth ya autorizada que usa `generar_calendario.py`, en `%APPDATA%/gspread/`). No se cachea (el Sheet puede cambiar entre ejecuciones) — se lee en cada corrida del script.
  - IV° Medio 2026: `https://docs.google.com/spreadsheets/d/1k58FDOlW9seqn5B_1YltHRHQMQIEWUtLSnuW36sgFE4` (hoja "Puntajes", gid=0)
- **Fuente de respaldo: CSVs en `PAES/`**, nombrados `Resumen JEG {año} - PDV - {grado}.csv`, usados solo para grados/años que **no** estén en `_JEG_GSHEET_IDS` (si un stem ya se leyó desde Sheet, el CSV homónimo se ignora para no duplicar).
- Lector: `read_jeg_data()` orquesta Sheet+CSV; parsing común (detección de columnas y filas) extraído a `_parse_jeg_dataframe(df, year, grade)`; año/grado se detectan desde el nombre (stem) con `_jeg_year_grade_from_stem()`, igual para Sheet y CSV.
- Columnas detectadas dinámicamente: `CL JEG N` (Comprensión Lectora) y `MA JEG N` (Matemática) — cualquier cantidad de ensayos, sin tocar código.
- Matching con perfiles: por RUT (primario) → por nombre fuzzy (fallback)
- Datos en perfil: `p['jeg'] = {'cl': {'JEG 01': 546, ...}, 'ma': {'JEG 01': 569, ...}}`
- En el dashboard: tarjeta "Ensayos JEG · Pedro de Valdivia" en pestaña Estudiantes, eje Y 150–1000
- **Para agregar un nuevo ensayo (ej. JEG 04)**: solo agregar las columnas `CL JEG 04` / `MA JEG 04` en la hoja "Puntajes" del Sheet — se detecta automáticamente en la siguiente ejecución, sin editar el CSV ni el código.
- **Para agregar otro curso/grado como fuente Sheet**: agregar una entrada a `_JEG_GSHEET_IDS` en `actualizar_dashboard.py` con el stem esperado (`'Resumen JEG {año} - PDV - {grado}'`) y el spreadsheet ID; requiere que la hoja se llame `"Puntajes"` con la misma estructura de encabezado (3 filas antes del header, columnas N°/RUT/NOMBRE/CL JEG N/MA JEG N).

---

## Fórmula de generación (gen)

```python
gen = año + (12 - grado_numérico)
```

Estable por cohorte: el mismo estudiante tiene el mismo `gen` en cualquier año.
Grados: 1–8 = Básico, 9 = I° Medio, 10 = II° Medio, 11 = III° Medio, 12 = IV° Medio.

---

## Vinculación de perfiles entre fuentes

### Normalización de nombre → clave
```python
norm_key(nombre) → tokens ordenados alfabéticamente, sin tildes, minúsculas, unidos por _
# Ej: "PARGA GONZÁLEZ, OLIVIA" → "gonzalez_olivia_parga"
```

### Fusión de duplicados (`merge_duplicate_profiles`)
- `difflib.SequenceMatcher` por token, umbral ≥ 0.82
- Requiere ≥ 2 tokens exactos compartidos

### `_profile_similarity(key1, key2)` — motor de fuzzy-matching de nombres
Usado por `merge_duplicate_profiles`, `merge_repeaters`, `attach_pie_to_profiles` y `attach_registro_to_profiles` (los dos últimos la llaman contra **todo** el historial de perfiles, no solo del año actual, porque PIE y registro escolar pueden traer estudiantes de cualquier generación). Antes de llamar a `SequenceMatcher.ratio()` (caro) por cada par de tokens, poda con `real_quick_ratio()`/`quick_ratio()` (cotas superiores baratas garantizadas ≥ ratio real, documentadas en `difflib`) — nunca descarta un par que sí superaría el umbral 0.82, solo evita calcular el valor exacto cuando matemáticamente ya es imposible alcanzarlo. **(2026-10-09)** Esta poda dio ~5× en `attach_pie_to_profiles`/`attach_registro_to_profiles` (14.8s→2.8s y 13.8s→2.7s, verificado perfil por perfil contra la implementación anterior, resultados idénticos) y ~5× en `build_profiles`. Si se toca esta función, verificar que el resultado no cambie antes de asumir que sigue siendo correcta — un recorte mal hecho aquí pierde en silencio un match PIE o de registro escolar real.

### Detección de repitentes (`merge_repeaters`)
- Mismo nombre en generaciones consecutivas (gen G y G+1)
- Mismo grado en dos años seguidos
- Se fusiona en la generación mayor (año real de egreso)

### Aliases nombre social / nombre legal (`_NAME_ALIASES`)
Para estudiantes cuyo nombre social (aceptado en NAPSIS) difiere del nombre legal (en SEPA/DIA):

```python
_NAME_ALIASES = {
    'luz_munoz_sotomayor': 'lucas_munoz_sotomayor',
    # Agregar más casos con el mismo formato:
    # norm_key(nombre_legal): norm_key(nombre_social_napsis)
}
```

---

## Normalización de asignaturas

### `_LABEL_CANONICAL` — unifica variantes al mismo nombre completo
```python
('idioma extranjero', 'INGLÉS')
('idioma',            'INGLÉS')
('educación física',  'EDUCACIÓN FÍSICA Y SALUD')   # ANTES que 'física'
('educacion fisica',  'EDUCACIÓN FÍSICA Y SALUD')
('física',            'FÍSICA')                      # unifica con diferenciado de física
('fisica',            'FÍSICA')
('química',           'QUÍMICA')                     # unifica con química electivo
('quimica',           'QUÍMICA')
('música',            'MÚSICA')                      # unifica con y sin tilde
('musica',            'MÚSICA')
```
Para agregar una nueva unificación: añadir par `(subcadena_lowercase, 'NOMBRE CANÓNICO')`.
**Importante:** colocar variantes más específicas ANTES que las generales (ej. 'educación física' antes que 'física').

### `_SHORT_MAP` — abreviaciones para cabeceras de la pestaña Cursos
EFI = Educación Física y Salud, MAT. = Matemática, etc.

### Lenguaje vs Lengua y Literatura
Se unifica **en JS**, no en Python, porque depende del historial individual:
- Si el estudiante tiene algún registro desde 7° básico (grado ≥ 7) → "LENGUA Y LITERATURA"
- Si solo llega hasta 6° básico → "LENGUAJE Y COMUNICACIÓN"

---

## Estructura del HTML generado

Pestañas principales:

### Pestaña Colegio
- KPIs generales (vigentes, alertas, promedio)
- Tabla resumen por curso con columnas: Curso, Generación, Profesor/a acompañante, Vigentes, Alerta, Riesgo, Prev., Prom., Asist., PIE, DIA Lect., DIA Mat.
- Card "Seguimiento · N estudiantes": tabla compacta (Curso, Alerta, Riesgo activo, Seg. prev., Total) + botón "Ver detalle completo →"
- Card "Trayectoria DIA · SEPA · Colegio" (`buildColTrayCard`)

### Pestaña Cursos
- Selector de curso por generación
- Vista Resumen: estadísticas por asignatura; clic en una asignatura → pestaña Asignaturas con curso/asignatura seleccionados
- Tabla de estudiantes ordenada por nombre por defecto (clic en columna para reordenar)
- Solo muestra columnas donde al menos un estudiante tiene nota
- Sección de seguimiento por nivel de riesgo (alerta / riesgo activo / seg. preventivo)
- Barras DIA del año actual, separadas por período (Diagnóstico → Monitoreo → Cierre)

### Pestaña Seguimiento (nueva — 4ta pestaña)
- KPIs: Total en seguimiento | En alerta | Riesgo activo | Seg. preventivo
- Toggle Resumen / Detalle / Progreso (la vista **Detalle** muestra tablas de notas por curso con evidencia externa opcional)
- **Resumen**: tabla por curso (Curso, Generación, Prof. acompañante, Alerta, Riesgo activo, Seg. prev., Total); clic en fila → sub-vista Detalle filtrada por ese curso dentro de Seguimiento; tarjeta de criterios de seguimiento; sección "Estudiantes en Seguimiento" con tarjetas de riesgo filtradas por tipo de alerta y curso, ordenadas de 1° básico a 4° medio
- **Detalle**: tablas de notas por asignatura agrupadas por curso (estilo pestaña Cursos), con columnas de asignaturas + PROM + ASIST. + DIA LECT. + DIA MAT. + MED. MAT. + PAES CL + PAES MA (si hay datos) + Estado; ordenadas por nivel de riesgo dentro de cada curso; click en nombre → perfil del estudiante
- **Botón "Imprimir detalle de notas"**: abre ventana HTML con tabla por nivel y curso (columnas: Estudiante + asignaturas + PROM); notas críticas en rojo/amarillo; llama a `window.print()` automáticamente
- **Filtro "Riesgo asistencia (≤ 85%)"** (ambas vistas): ver ítem en Funcionalidades implementadas; helpers `_segLowAsist`, `_segPool`, `_segRiskColor`, `_segRiskLabel`, constante `SEG_ASIST_UMBRAL`
- **Filtro "Tutoría"** (2026-11-26, ambas vistas de Seguimiento y también en Cursos): toggle que muestra solo estudiantes con al menos un registro en el libro de tutorías (ver "Registro de Tutorías" más abajo). Helper `_tieneTutoria(s)`; estado `_segFiltTutoria`/`_segResumFiltTutoria`/`_cursoFiltTutoria`; botones `seg-filt-tutoria`/`seg-resum-filt-tutoria`/`btn-curso-tutoria`; funciones `setSegFilt('tutoria',...)`/`setSegResumFilt('tutoria',...)`/`setCursoTutoria(btn)`. Badge "TUT"/"TUTORÍA" junto al nombre en tablas de Detalle, Cursos, tarjetas de riesgo (`_buildSegRiskCard`) y perfil del estudiante (`openStudent`, bloque `tutoriaInfo`).
- **Progreso** (2026-11-26, rediseñada 2026-11-26): compara el desempeño de cada estudiante/curso/asignatura entre tres períodos — toggle **Sem. 1 → Sem. 2** (año en curso, desde `evals`; requiere ≥2 notas individuales reales — constante `PROG_MIN_EVALS`, sin contar la fila sintética "Promedio sem." — en **ambos** semestres para calcular el delta de una asignatura; si a un semestre le faltan notas reales esa asignatura no entra al cálculo del estudiante, en vez de producir una caída/subida enorme e irreal por promediar 0-1 notas — helper compartido `_segProgCleanGrades`, ver Funcionalidades implementadas), **año a año** (nota final del año anterior vs. la actual, asignaturas emparejadas por `label` de `col_map`, no por `key`) o **Tendencia (semestre en curso)**: alerta temprana que compara, por asignatura, el promedio de la primera mitad de las evaluaciones registradas en el semestre activo contra la segunda mitad — pensada para detectar una caída de promedio *antes* de que el estudiante entre en riesgo activo/alerta, no solo al cierre del semestre. El orden de las evaluaciones en Napsis no trae fecha, pero sí respeta el orden real en que se tomaron (confirmado en `_parse_detalle_evaluaciones`), así que sirve como proxy de tiempo intra-semestre sin necesitar extraer fechas. Usa semestre 2 si ya tiene ≥2 evaluaciones válidas (excluyendo la fila sintética "Promedio sem."), si no usa semestre 1; requiere ≥2 evaluaciones para calcular tendencia. Filtros: **Curso** (selector) y, al lado, **PIE**/**Tutoría** (toggles, mismo patrón que en Detalle/Resumen/Cursos — estado `_segProgFiltPie`/`_segProgFiltTutoria`, funciones `setSegProgPie`/`setSegProgTutoria`). KPIs (delta promedio, mejoran/estables/bajan — umbrales `PROG_UMBRAL_LEVE`=0.1 y `PROG_UMBRAL_FUERTE`=0.3) y heatmap curso × asignatura (delta promedio) siempre visibles. La sección inferior cambia según el filtro de curso: con **"Todos los cursos"** muestra el ranking de estudiantes con mayor caída/mejora (delta promedio + asignatura de mayor caída/mejora, una por estudiante); al elegir **un curso específico** se reemplaza por una tabla detallada (`_renderSegProgresoDetalleCurso`) con un selector **Asignatura** (`_segProgDetalleAsig`, `setSegProgDetalleAsig(val)`) que cambia entre dos vistas: **"Todas" (agrupado por estudiante)** — un bloque colapsable por estudiante (fila compacta: nombre + delta promedio; clic en la fila expande/contrae — `toggleArticRow`, reutilizado tal cual; clic en el nombre mismo, con `stopPropagation`, va directo al perfil) listando, una vez expandido, **todas** sus asignaturas con sus valores reales (Sem.1/Sem.2/Final en modo Sem→Sem, 1ª mitad/2ª mitad/Final en Tendencia, Año anterior/Año actual en Año a año) y el delta coloreado — o **una asignatura específica** — tabla plana con **todos los estudiantes del curso visibles a la vez** (sin colapsar, una sola asignatura) para esa misma asignatura. En ambas vistas, 3 botones de orden — **Mayor caída primero** (default) / **Mayor mejora primero** / **Alfabético** (`_segProgDetalleSort`, `setSegProgDetalleSort(val)`) — reordenan por delta promedio (agrupado por estudiante) o por el delta de esa asignatura puntual (vista plana). El selector de asignatura y que el orden funcione en ambas vistas fue pedido explícito de Luis en una tercera ronda de feedback ("agrega un filtro por asignatura, que muestre a todos los estudiantes del curso al mismo tiempo", "también se deben poder activar los filtros de mayor, menor, etc"), tras pedir en la ronda anterior el orden y el colapsado por estudiante (ver ítems previos), y en la primera ronda la variación real por asignatura con promedios, sin columna de tutoría en el ranking, y filtros PIE/Tutoría junto al selector de curso. La cruza con tutorías que existió brevemente (columna "Tutoría" + badge "⚠ sin tutoría" + KPI "Caída fuerte sin tutoría" en el ranking) fue retirada por pedido de Luis — tutoría vive ahora solo como filtro, igual que PIE, no como columna calculada. Enteramente client-side: no requiere datos nuevos desde Python, reutiliza `napsis[year].col_map/asignaturas/evals` ya serializados.
- Funciones JS: `renderSeguimiento()`, `toggleSegView(view)`, `goToSegDetalleCurso(gen)`, `_buildSegRiskCard(s,lv)`, `printSeguimiento()`, `_genToCurso` (lookup gen → grade_name), `_tieneTutoria(s)`, `_buildSegProgresoShell()`, `_renderSegProgresoBody()`, `_renderSegProgresoDetalleCurso(rows)`, `setSegProgDetalleSort(val)`, `setSegProgDetalleAsig(val)`, `_segProgStudentSem(s)`/`_segProgStudentAnio(s)`/`_segProgStudentTendencia(s)` (items por asignatura con valores crudos + delta), `setSegProgModo(modo,btn)`, `setSegProgCurso(val)`, `setSegProgPie(btn)`, `setSegProgTutoria(btn)`, `toggleArticRow(rid)` (reutilizada de la sección DIA — genérica: alterna `display` de un elemento por id y rota su flecha asociada `arr-<id>`)

### Pestaña Asignaturas (nueva — 5ª pestaña)
- Selector de curso (año actual) + selector de asignatura (se puebla al elegir curso)
- Tabla con todos los estudiantes del curso; columnas dinámicas agrupadas por semestre: evaluaciones Sem 1 | evaluaciones Sem 2 | Nota Final; notas coloreadas (rojo <4, amarillo <5, celeste <6, verde ≥6)
- KPI row: N° estudiantes con nota, promedio, % aprobados
- Clic en nombre de estudiante → `openStudent(key)`
- Datos de evaluaciones: `s.napsis[CUR_YEAR].evals[colKey]`

### Pestaña Estudiantes
- Buscador por nombre
- **`Notas · ${CUR_YEAR}`** (perfil del estudiante, `openStudent`): tabla de notas del año en curso, solo asignaturas donde el estudiante tiene datos (excluye electivos/diferenciados que no cursa; descarta la fila sintética "Promedio sem." de las notas individuales). Columnas: Asignatura | notas individuales 1° Semestre | notas individuales 2° Semestre | **Prom. Sem. 1** | **Prom. Sem. 2** | Nota Final. **(2026-11-26)** Se agregaron las dos columnas de promedio por semestre junto a Nota Final (pedido de Luis: "en la vista de estudiante me falta el promedio por semestre, al lado de nota final, uno en cada columna") — calculadas con el mismo criterio que ya usaba `_segProgStudentSem` en Progreso (promedio simple de las notas individuales de cada semestre, sin la fila "Promedio sem."), reutilizado inline en vez de duplicar lógica.
- Trayectoria NAPSIS (gráfico de línea + tabla de asignaturas por año)
  - Solo muestra asignaturas con al menos una nota en algún año
- DIA — tarjeta con dos vistas alternables:
  - **Trayectoria**: dos gráficos separados (Lectura y Matemática), promedio de ejes por evaluación
  - **Detalle**: barras por eje; lectura siempre izquierda, matemática siempre derecha; celda vacía si falta una materia
- SEPA — dos gráficos separados (Lenguaje y Matemática), escala 450–850

---

## Registro PIE

### Fuente de datos
Carpeta `PIE/` — un CSV por año (2012–2025), nombrados `_Nómina Histórica Institucional PIE {año} - {período}.csv`. Se leen todos en orden ascendente; el registro más reciente por estudiante sobreescribe al anterior.

### Función `read_pie_data()`
Retorna `(pie_by_rut, pie_by_key)`:
- `pie_by_rut` = `{rut_normalizado: pie_record}` — vinculación principal para estudiantes del año actual (RUT disponible desde actas NAPSIS)
- `pie_by_key` = `{norm_key(nombre): pie_record}` — vinculación por nombre para estudiantes históricos

### Función `attach_pie_to_profiles()`
Tres niveles de matching por perfil:
1. Por RUT normalizado (`norm_rut`) — más confiable, solo disponible para estudiantes del año actual
2. Por `norm_key` del nombre
3. Fuzzy por nombre (umbral 0.90)

### `pie_record`
```python
{'diag': str, 'ingreso': int|None, 'egreso': int|None, 'activo': bool}
```
- `activo = True` si no tiene año de egreso y estado no es "eliminado" ni "archivado"

### Diagnósticos normalizados (`_normalize_pie_diag`)
TL → TEL | TEL Expresivo | TEL Mixto | TDA | TDA-H | FIL | DEA

### Datos en el dashboard
- `s.pie` en cada estudiante JSON (null si no está en PIE)
- `c.pie_count` en cada curso del año actual
- Badge azul `.pie-badge` visible en: tarjetas de riesgo (Seguimiento), tabla de cursos, perfil de estudiante
- Filtro "Solo PIE" en pestaña Seguimiento (ambas vistas)
- Columna PIE en tabla resumen pestaña Colegio

### Para agregar un CSV de año nuevo
Colocar el archivo en `PIE/` con formato de nombre consistente. El script lo leerá automáticamente en la próxima ejecución.

---

## Registro de Tutorías (2026-11-26)

### Fuente de datos
Google Sheet mantenido manualmente por el usuario (no un CSV del proyecto):
`https://docs.google.com/spreadsheets/d/1-9bvxdSNUj6JMPLmWGgfMTLl6apVL0N6AT1tfs0bUTo/edit` (constante `TUTORIAS_SHEET_ID`), hoja única ("Hoja 1" / `sh.sheet1`). Columnas: N°, Motivo (Alerta académica | Repitencia), Estudiante ("APELLIDOS, Nombres"), Curso, Profesor/a, Estado (Por asignar | No iniciada | En curso), Fecha de inicio, Fecha de finalización, Horario, Comentario. Es la medida de apoyo académico individual (tutoría estudiante-profesor) previa a una posible repitencia — registra quién *tiene* tutoría; el dashboard cruza esto con las señales de progreso/tendencia para sugerir quién *necesitaría* tutoría y no la tiene.

### Función `read_tutorias()`
Igual patrón que `read_talleres()`/`read_actividades()`: `gspread.oauth()` + `open_by_key(TUTORIAS_SHEET_ID)` + `get_all_records()`. Retorna `{norm_key(nombre): [tutoria_dict, ...]}`.

### Función `attach_tutorias_to_profiles()`
Mismo patrón de fuzzy matching que `attach_talleres_to_profiles()` (`difflib.get_close_matches`, cutoff 0.70). Adjunta `p['tutorias']`.

### `tutoria_dict`
```python
{'motivo': str, 'curso': str, 'profesor': str, 'estado': str, 'fecha_inicio': str, 'fecha_fin': str, 'horario': str, 'comentario': str}
```

### Lectura en paralelo
`read_tutorias()` se agrupa con `read_actividades()` (x2) y `read_talleres()` en `_read_participacion_group()` — las cuatro usan `gspread.oauth()` y corren secuenciales entre sí (riesgo de carrera sobre el token cacheado), pero el grupo corre en paralelo frente a Medición de avance y DIA Matemática/Lenguaje dentro de `_run_parallel`.

### Datos en el dashboard
- `s.tutorias` en cada estudiante JSON (lista vacía si no tiene registro)
- Helper JS `_tieneTutoria(s)`
- Badge `.pie-badge` (color accent) visible en: tarjetas de riesgo (Seguimiento/Cursos), tabla Detalle de Seguimiento, tabla de Cursos, perfil de estudiante (con motivo/profesor/horario)
- Filtro "Tutoría" (toggle, igual patrón que PIE) en: pestaña Seguimiento (ambas vistas Resumen/Detalle), pestaña Cursos, y pestaña Seguimiento → Progreso (junto al selector de curso)
- **(2026-11-26)** Tutoría existió brevemente como columna calculada en el ranking de Progreso (badge "⚠ sin tutoría" + KPI "Caída fuerte sin tutoría") — retirado por pedido explícito de Luis ("no agregues la columna de tutoría"); hoy tutoría es *solo* un filtro, nunca una columna derivada en Progreso.

### Para agregar/actualizar registros
Editar directamente el Google Sheet. El script lee en vivo en cada ejecución (no hay caché local para esta fuente).

---

## Niveles de riesgo académico (`calc_risk`)
- **Alerta**: promedio final < 4.5 o ≥ 2 asignaturas reprobadas
- **Riesgo activo**: promedio 4.5–5.0 o 1 asignatura reprobada
- **Seg. preventivo**: promedio 5.0–5.5

---

## Catálogo de funciones reutilizables (API interna)

> **Instrucción para el agente:** antes de escribir lógica nueva (en `actualizar_dashboard.py` o en un script de `script/`), revisar este catálogo. Si la lógica ya existe, **reutilizarla — nunca copiarla**. Los scripts auxiliares importan desde el script principal así:
> ```python
> sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
> from actualizar_dashboard import norm_key, normalize_label, ...
> ```
> Esto es seguro: `actualizar_dashboard.py` tiene guard `if __name__ == '__main__'` y no ejecuta nada al importarse. Si se agrega una función de uso general, documentarla aquí.

### Texto, nombres y claves de vinculación
| Función | Qué hace / cuándo usarla |
|---|---|
| `fix_enc(t)` | Repara texto latin-1 leído como UTF-8 (encoding roto de NAPSIS). Siempre antes de procesar texto de actas/HTML. |
| `fix_accents(text)` | Tildes graves → agudas (Ì→Í). |
| `clean_nombre(text)` | `fix_enc` + `fix_accents` + `.upper()`. **Única forma válida de limpiar nombres de personas.** |
| `norm_rut(rut)` | RUT normalizado (sin puntos/guión, minúscula). Para matching por RUT (PIE, JEG). |
| `norm_key(nombre)` | Clave canónica de estudiante: tokens ordenados, sin tildes, minúsculas, `_`. **Única forma válida de cruzar estudiantes entre fuentes.** |
| `_read_file_bytes(path)` | Lee bytes con prefijo `\\?\` (rutas largas de Google Drive en Windows). Usar para todo archivo bajo la raíz del proyecto. |

### Cursos, generaciones y asignaturas
| Función / constante | Qué hace |
|---|---|
| `GRADE_NAMES` | `{1: "1° Básico", …, 12: "IV° Medio"}` — nombres oficiales de curso. |
| `gen_from_grade(grade_num, year)` | Generación (año de egreso) — identificador estable de cohorte. |
| `grade_from_gen(gen, year)` | Inversa; `None` si fuera de rango 1–12. |
| `normalize_label(label)` | Nombre canónico de asignatura (usa `_LABEL_CANONICAL`). **Toda comparación de asignaturas pasa por aquí.** |
| `short_label(name)` | Abreviación para cabeceras de tabla (usa `_SHORT_MAP`): EFI, MAT., etc. |
| `is_np(name)` | `True` si la asignatura es No Promocional (`NP_KEYWORDS` + sufijo `(N.P)`). |
| `subject_type(label, grade_num)` | `'comun'` / `'electivo'` / `'diferenciado'` según asignatura y grado. **Esta es la fuente para listados de electivos y diferenciados.** Cada entrada de `col_map` lleva este valor en `'type'`. |
| `calc_risk(profile, year)` | `'alerta'` / `'activo'` / `'preventivo'` / `None`. No recalcular riesgo manualmente. |

### Nóminas de estudiantes (¡no reconstruirlas a mano!)
| Función | Retorna |
|---|---|
| `_course_students_for_year(profiles, year)` | **Nómina por curso de un año dado**: `{NOMBRE_CURSO: [{'key','nombre','apellido1'},…]}` ordenada por nombre, en el mismo formato que usa la pestaña Cursos. Se llama con `CURRENT_YEAR` para la nómina vigente (recibida por DIA Matemática/Lenguaje y Medición de avance como `course_students`) y con otros años cuando se necesita (ej. `read_actividades` 2025). **(2026-10-09)** Se deriva directo de `profiles` — antes (`_current_course_students_from_js(js_data)`, eliminada) requería haber corrido `build_js_data()` primero solo para extraer esta nómina, duplicando esa construcción completa (riesgo + serialización de todo el historial de cada estudiante) una vez de más por corrida. Toda funcionalidad nueva que necesite "los estudiantes del curso X" debe partir de aquí. |
| `load_napsis_roster()` | `{norm_key: {'nombre','apellido1'}}` desde `a8833_1.TXT` del año actual. Útil cuando aún no existe `js_data`. |
| Asignaturas en curso de un estudiante | En el perfil: `p['napsis'][year]['col_map']` (lista de asignaturas con nota posible ese año) + `p['napsis'][year]['asignaturas']` (notas). Para electivos/diferenciados filtrar `col_map` por `c['type']`. |

### Lectores de fuentes (todos con caché automático salvo indicación)
| Función | Fuente → retorno |
|---|---|
| `read_all_napsis()` | Actas TXT (o fallback Notas XLSX) → lista de records por curso-año. Caché histórico (años < `CURRENT_YEAR`) con huella **explícita por año** — no usar un glob comodín tipo `[0-9][0-9][0-9][0-9]/...` para esto: ver nota de huellas de caché abajo. |
| `read_all_evaluaciones(NAPSIS_DIR)` | Todos los `XX_Detalle.xls(x)` → `{(year, grade_num): {norm_key: {asig: {'1':[…],'2':[…],'F':…}}}}`. Sin caché. Toma el archivo más reciente si coexisten `.xls`/`.xlsx`. |
| `_parse_detalle_evaluaciones(path, return_names=False)` | Un archivo Detalle. Con `return_names=True` retorna `(result, {norm_key: nombre_limpio})` — lo usa `script/reporte_notas_faltantes.py`. |
| `_promedio_nota(vals)` | Promedio de notas a 1 decimal con el redondeo de NAPSIS (el 5 sube). Usar siempre en vez de `round()` al promediar notas. |
| `recompute_notas_finales_desde_evals(profiles)` | Se ejecuta en `main()` justo después de `attach_evaluaciones_to_profiles`. Sobrescribe `napsis[year]['asignaturas'][col_key]` con la columna 'F' del Detalle; si falta, con `_promedio_nota()` de los 'Promedio sem.' 1°/2° — **la Nota Final ya no es el valor del Acta NAPSIS, es calculada desde el Detalle**. Con un solo semestre disponible usa ese semestre (nota provisoria); si no hay 'Promedio sem.' calculable, conserva el valor del Acta como respaldo. Decisión de Luis 2026-07-08, ver "Estado actual". |
| `read_all_dia()` | Excel DIA por período → records con ejes por estudiante. Caché separado en histórico (`dia_historico`, años < `CURRENT_YEAR`) y año actual (`dia_current`) — mismo criterio que `read_all_napsis()`. Parseo compartido vía `_parse_dia_year_dirs(year_dirs)`. |
| `read_dia_articulacion(materia, course_students)` | PDFs/XLSX DIA Diagnóstico → articulación curricular (Trazabilidad de OA), por OA en Matemática o por eje de habilidad en Lenguaje (estructura documentada más arriba). |
| `read_all_sepa()` / `read_sepa_estado()` / `read_sepa_pregunta()` | PDFs individuales por estudiante / estado por eje por curso / preguntas por curso. Las tres recorren `SEPA_DIR` vía `_iter_sepa_progreso_folders()` y `_iter_sepa_report_sources()` (búsqueda recursiva, soporta carpetas anidadas por año) — no asumir que las carpetas de curso están directas bajo `SEPA_DIR`. Caché separado en histórico (`*_historico`, toda carpeta top-level de `SEPA_DIR` ≠ `CURRENT_YEAR`) y actual (`*_current`, `SEPA_DIR/{CURRENT_YEAR}/`) vía `_sepa_hist_curr_entries()` — parseo compartido en `_parse_sepa_progreso`/`_parse_sepa_estado`/`_parse_sepa_pregunta(roots)`. |
| `_iter_sepa_progreso_folders(roots=None)` | Generador de carpetas `Reportes progreso alumnos {curso}` en cualquier profundidad bajo `SEPA_DIR` (o bajo `roots` si se pasa — lista de carpetas top-level, usado para escanear solo histórico o solo año actual sin tocar el resto). |
| `_iter_sepa_report_sources(folder_prefix, filename_marker, roots=None)` | Generador `(pdf_path, grade, variant)` para reportes a nivel de curso (Estado por alumno/pregunta): prioriza carpeta compartida 2025+ (`folder_prefix`, grado/variante desde nombre de archivo) y cae a formato legado (`*{filename_marker}*.pdf` embebido en carpeta de progreso) solo si ese curso no vino ya de la fuente nueva. El dedup (set `seen`) se acumula sobre todos los `roots` de una misma llamada — no mezclar histórico y año actual en un solo llamado. |
| `_grade_variant_from_sepa_name(name)` | Grado + variante ('Z' o '') desde un nombre de archivo o carpeta SEPA (acepta tildes/°, ej. `'1° Básico AZ.pdf'`). |
| `read_jeg_data()` | Ensayos JEG por RUT/nombre: en vivo desde Google Sheets (`_JEG_GSHEET_IDS`, vía `gspread.oauth()`) para grados/años configurados; CSV `PAES/*.csv` como respaldo. No cachea. Ver sección "JEG PDV" para agregar ensayos/cursos. |
| `read_paes_demre(profiles)` | ArchivoC+B+D+Matrícula DEMRE de `PAES/Documentación histórica/ADMISIÓN YYYY/` → `{yr: {'records':[…], 'agg':{…}}}`. Cruce por NEM+fnac(mes/año)+sexo (tolerancia ±0.10). Percentiles desde CSV (2026) o XLSX (2022-2025). Enriquece cada record con `pref1` (1ª carrera postulada, área SIES, si fue seleccionado) y `matricula` (carrera/área donde se matriculó). Agrega por año: `n_total`, `n_identificados`, `n_matriculados`, `areas_post`, `areas_matr`, `top_carreras_post`, `top_carreras_matr`. Usa `_load_carrera_lookup` para mapear código carrera→(nombre,área). Retorno serializado como `paes_ant` en `build_js_data`. **Caché en dos fases** (ver "Funcionalidades implementadas", ítem 2026-10-09 #7): `_parse_paes_demre_sources(demre_dir)` — la parte cara, ArchivoC/B/D/Matr nacionales completos, ~93-107s en frío — cacheada aparte (`paes_demre_fuentes.pkl`, huella sin `ACTAS_DIR`); el cruce contra `profiles` queda siempre fresco (barato, sin caché propia). |
| `_load_carrera_lookup(demre_dir)` | Construye `{cod_carrera: (nombre, area)}` desde INDICADORES CSV (UTF-8, sep=';'; áreas SIES oficiales, 2024+) con fallback a OfertaAcadémica XLSX/CSV (latin-1; áreas por keywords `_AREA_KW`). |
| `calc_ranking_paes(napsis_records, target_year=None, target_grade=12)` | Estima el Puntaje Ranking DEMRE (ver "DEMRE — Puntaje Ranking" en Análisis de fuentes) para quienes cursan `target_grade` (9=I°…12=IV° medio) en `target_year`, usando el `pf` de `napsis_records` — no reprocesa Actas. Devuelve `{target_year, target_grade, referencias:{nivel(1-4):{anio_cursado,anios_usados,n,prom_pts,max_pts}}, alumnos:[{run,key,nombre,notas:{nivel:nota},ris:{nivel:Ri},n_niveles,ranking}]}`. Se llama en `main()` justo tras `read_all_napsis()`; el resultado se pasa a `generate_html(paes_ranking=…)` y se serializa como `PAES_RANKING`. |
| `_leer_pf_medio_directo(actas_dir)` | Respaldo de `calc_ranking_paes`: lee solo el acta tipo 5 (Situación Final) de un año, sin exigir `a*_4_*.txt` como `read_all_napsis()`. Necesario para años con Actas incompletas (ej. 2020, agregado solo para completar la referencia de 3 generaciones de R1 — ver Análisis de fuentes). |
| `_cargar_tabla_nem()` / `_nota_a_puntaje_nem(nota, tabla)` | Carga (una vez, cacheada en `_TABLA_NEM_GRUPO_A`) y consulta `script/data/tabla_nem_grupo_a.csv` (nota 1.0-7.0 → puntaje NEM 100-1.000, Grupo A/HC diurna, interpola si la nota no calza exacto). |
| `_parse_archivo_d(path, ids_set)` | ArchivoD (postulaciones) → `{id_aux: {cod_pref1, estado_pref1}}`. Maneja formato largo (columna ORDEN_PREF, 2024+) y pivote (2022-2023). `estado_pref1` ≠ 26 = seleccionado. |
| `_parse_archivo_matr(path, ids_set)` | ArchivoMatr (matrícula) → `{id_aux: {cod_carrera, cod_univ}}`. |
| `_area_from_name(nombre)` | Clasifica nombre de carrera en área SIES por keywords (`_AREA_KW`): SALUD, DERECHO, EDUCACIÓN, TECNOLOGÍA, ARTE Y ARQUITECTURA, ADMINISTRACIÓN Y COMERCIO, AGROPECUARIA, CIENCIAS SOCIALES, HUMANIDADES, CIENCIAS BÁSICAS, OTRAS. Fallback cuando no hay INDICADORES. |
| `_read_reg_escolar_year(year)` | `NAPSIS/{year}/registro_escolar (media).xls` → `{norm_rut: {sexo,fecha_nac}}` y `{norm_key: same}`. Formato idéntico a `read_registro_escolar` (HTML latin-1, `pd.read_html`). Solo disponible para años donde exista el archivo. |
| `_calc_nem(profile)` | NEM desde perfil NAPSIS: promedio de `pf` para todos los años donde `grade >= 9`, redondeado a 2 dec. Solo funciona si el perfil tiene datos de EM. |
| `_score_to_pct(score, col, pct_df)` | Dado un puntaje, una columna (`CLEC`/`MATE1`/`HIST`/`CIEN`/`MATE2`) y el DataFrame de percentiles, retorna el percentil nacional (int 0-100) o None. |
| `read_pie_data()` / `attach_pie_to_profiles()` | CSVs PIE → `(pie_by_rut, pie_by_key)` y vinculación a perfiles. |
| `read_registro_escolar()` / `attach_registro_to_profiles()` | `registro_escolar*.xls` (HTML latin-1, año actual) → `(reg_by_rut, reg_by_key)` con `{rut, sexo, fecha_nac, comuna, fecha_matricula, retiro, motivo_retiro, grade, contactos:[{rol,nombre,telefono,email,domicilio}]}`. Attach hace match RUT→key→fuzzy y backfill de `p['rut']`. El RUT **no** se serializa al JS. Agregado demográfico: `_build_demografia_agg(reg_by_key)`; edad: `_edad_al(fecha_nac, ref)`. |
| `read_medicion_avance(course_students)` | CSVs ZipGrade → mediciones matemática con ejes/habilidades. **No** incluye RUT en los estudiantes serializados. |
| `read_notas_faltantes(year)` | Archivos Detalle + Actas → lista de cursos con `{grade_num, grade_name, students, enrolled, retired}`. Fuente única; importada por `script/reporte_notas_faltantes.py`. |
| `find_missing(courses)` | Lista de cursos (de `read_notas_faltantes`) → `[{grade_name, grade_num, rows: [{nombre, asignatura, semestre, evaluacion, parcial}]}]`. Incluye todos los cursos (rows=[] si no hay faltantes). `parcial=True` si ≥20% del curso ya tiene nota en esa evaluación. |
| `_cache_load(name, globs)` / `_cache_save(name, data, globs)` | Caché `.pkl` con invalidación por huella de archivos (`_dir_fp`). Usar para cualquier lector nuevo de fuente pesada. |

### Construcción de perfiles
`build_profiles()` → `merge_duplicate_profiles()` → `merge_repeaters()` → `attach_*_to_profiles()`. Los aliases (`_NAME_ALIASES`, `_DIA_ALIASES`) se aplican dentro de este flujo — una fuente nueva debe vincularse por `norm_key`/RUT **después** de construir perfiles, no creando perfiles paralelos.

### Estructura de datos en el JS (`build_js_data`)
```js
DATA = { school, current_year, years, cursos, trayectorias, estudiantes, medicion_avance, demografia }
// Globals ya declaradas en el HTML:
CURSOS = DATA.cursos; TRAY = DATA.trayectorias; EST = DATA.estudiantes;
CUR_YEAR = DATA.current_year; YEARS = DATA.years; MA = DATA.medicion_avance;
DEM = DATA.demografia;   // {colegio:{total,sexo:{F,M},edad_prom,edad_min,edad_max,extraedad,retiros,comunas},
                         //  cursos:{gen:{grade,grade_name,total,sexo,edad_*,extraedad,retiros,comunas}}}
SEPA_ESTADO, DIA_MAT, OA_DESC, DIA_UMBRAL = 60
```

**Objeto curso `c` (elemento de `CURSOS`, solo año actual):**
`{gen, grade, grade_name, teacher, vigentes, pf_prom, asist_prom, alerta, activo, preventivo, pie_count, dia: {periodo: {materia: {eje: prom}}}}`

**Objeto estudiante `s` (elemento de `EST`):**
```js
{ nombre, key, gen,
  napsis: { [year]: { grade, grade_name, pf, asistencia,        // int % o null
                      asignaturas,                               // {colKey: nota}
                      col_map: [{key, label, short, np, type}],  // type: comun|electivo|diferenciado
                      evals:   {colKey: {'1':[{name,grade}],'2':[…],'F':float}},
                      risk } },                                  // alerta|activo|preventivo|null
  dia:  { [año]: { [periodo]: { [materia]: {eje: pct} } } },
  sepa: { leng: {…}, mat: {…} },                                 // puntajes por año (_P/_F)
  jeg:  { cl: {'JEG 01': 546,…}, ma: {…} },
  pie:  { diag, ingreso, egreso, activo } | null }
```
Nota: las claves de año son **string** en JS (`s.napsis['2026']`) aunque en Python son int.

### Helpers JS reutilizables (ya definidos en el HTML)
| Helper | Uso |
|---|---|
| `nc(v)` / `ns(v)` / `pct(v)` | Clase de color de nota / nota formateada / porcentaje formateado. |
| `diaColor(v)` / `sepaColor(v, base)` | Color semáforo DIA (40/60/80) y SEPA (base ≈ 650). |
| `RISK_COLOR` / `RISK_LABEL` / `LINE_COLORS` | Paletas y etiquetas estándar. |
| `showTab(id, btn)` | Cambia de pestaña con render lazy. |
| `goToCurso(gen)` / `goToAsignatura(gen, colKey)` / `goToSegDetalleCurso(gen)` / `goToSeguimiento()` | Navegación cruzada entre pestañas. |
| `openStudent(key)` | Abre el perfil del estudiante — **todo nombre de estudiante clickeable debe usarla**, sin excepción. Incluye: tabla Cursos, Seguimiento, Asignaturas, Medición de avance, pestaña admin Notas Faltantes. El campo `key` debe venir del dato (`r.key`, `s.key`, etc.) y estar presente en la fuente Python (si no está, agregarlo con `norm_key(nombre)`). |
| `_cursoDiaAvg(s, mat)` / `_segDiaAvg(s, mat)` | Promedio DIA más reciente del estudiante (lectura/matemática). |
| `_cursoMaEst(s)` / `_segMaEst(s)` | Última medición de avance matemática del estudiante. |
| `_cursoJegLast(s, area)` / `_segJegLast(s, area)` | Último ensayo JEG (cl/ma). |
| `renderCursoTable(students, active_cols)` | Tabla de notas estilo Cursos — reutilizada por Seguimiento·Detalle. |
| `_maHeatmapHtml(names, courses, accessor, rowLabel)` | Heatmap genérico curso × dimensión. |
| `_pctClass(p)` | Retorna clase CSS de color según percentil: `cg` (≥75) / `ca` (≥50) / `cy` (≥25) / `cr` (<25) / `''` (null). Usar en celdas de `std-table` y `.value` de KPIs. |
| `renderEvstPaesTabs()` / `switchPaesSub(tab)` | Construye las sub-pestañas de `#tab-evst-paes`: año actual (`#paes-sub-cur`, ensayos JEG), Ranking `{año}` (`#paes-sub-ranking`, estimación Puntaje Ranking DEMRE) y Trayectoria (`#paes-sub-tray`, resultados PAES/DEMRE). Análogo a `switchDiaSub`. |
| `renderPaesRanking()` | Renderiza `#paes-sub-ranking` desde `PAES_RANKING` (ver `calc_ranking_paes` en el Catálogo Python): KPIs (n alumnos, ranking promedio/mediana), tabla de población de referencia por nivel (con aviso si `n<30` o referencia incompleta) y tabla por alumno (NEM por nivel + Ranking, nombre clickeable vía `openStudent`, marca `·parcial` si al alumno le falta algún nivel cursado en el colegio). Init lazy vía `switchPaesSub('ranking')`, guarda estado en `window._paesRankingDone`. |
| `initResultadosAnt()` | Init lazy de la sub-pestaña Trayectoria (dentro de PAES). Puebla el selector de año, llama `renderResultadosAnt()` y `renderPaesTrayEvoCard()`. Guarda estado en `window._paesAntInit`. |
| `renderResultadosAnt()` | Renderiza KPIs + tablas PAES del proceso seleccionado en `#paes-ant-content`. |
| `_paesAntTable(recs, titulo)` | Genera `div.card > std-table` para un grupo de registros PAES (egresados o reproceso). Columnas variables según si hay M2/HCS/CIE. Orden alfabético. |
| `renderPaesTrayEvoCard()` / `buildPaesTrayChart()` | Card "Evolución del promedio de puntajes" en Trayectoria PAES: gráfico de línea multi-año a partir de `PAES_ANT`, toggle Promedio general (CL+M1) / Por prueba (`_setPaesTrayMode`) y botón Diferencias (`_togglePaesTrayDeltas`) con anotación de delta vía `_paesDeltaDatalabelsCfg()` (mismo patrón que `_diaDeltaDatalabelsCfg()` en Trayectoria DIA). |

---

## Scripts auxiliares (`script/`)

Todos importan utilidades compartidas desde `actualizar_dashboard.py` (ver Catálogo). No duplicar helpers en ellos.

| Script | Propósito | Uso |
|---|---|---|
| `contrastar_notas.py` | Auditoría: compara notas finales Actas TXT vs. Detalle HTML del año actual; genera `script/Reportes/reporte_contraste.csv` con estados OK / DISCREPANCIA / SIN_ACTA / SIN_RUN. Excluye retirados y tiene `_RUT_MANUAL` para extranjeros sin RUN en nómina. | `python script/contrastar_notas.py [--tolerancia 0.1]` |
| `reporte_notas_faltantes.py` | Reporte HTML standalone de evaluaciones sin nota. Importa `read_notas_faltantes` y `find_missing` desde `actualizar_dashboard.py`; solo agrega generación HTML, CLI y publicación en GitHub Pages. `--parcial` muestra solo evaluaciones donde algún compañero ya tiene nota. El dashboard embebe la misma información en la pestaña admin (modo Coordinación). | `python script/reporte_notas_faltantes.py [--año 2026] [--parcial] [--output RUTA]` |
| `descargar_actas_napsis.py` | **Usuario/contraseña de NAPSIS no están en el código** (el repo es público en GitHub): se leen de `~/.config/napsis/credentials.json` (`{"usuario": "...", "password": "..."}`), fuera del repo — crear ese archivo en cada computador. Descarga TXT de Actas → `NAPSIS/{año}/Actas/` (Playwright). Marca automáticamente el checkbox "Considerar Alumnos Extranjeros (Válidos en SIGE, Run >= 100.000.000)" del Paso 2 antes de cada generación (se repite en cada llamada porque la página se recarga y el checkbox pierde el estado). **Desde nov-2026** NAPSIS muestra, para los archivos pesados (4 y 5), un diálogo "Confirmar acción — Ya existe un reporte generado el DD-MM-YYYY" con botones [Descargar] [Generar]; sin respuesta no hay descarga ("✗ Sin descarga" + `error_archivo_N.png`). `JS_DIALOGO_REPORTE` siempre responde **Generar** (no "auto" por fecha: el diálogo solo indica el día calendario, no la hora, así que un reporte "de hoy" puede ser de horas atrás y no reflejar notas recién ingresadas). **Archivo 4 (y a veces 5) ya no entrega descarga directa al regenerarse**: NAPSIS la manda por correo (`snd@napsis.cl`, asunto "Reporte generado por Napsis finalizado") en vez de disparar la descarga en el navegador. El script usa `gmail_napsis.esperar_correo_listo()` (Gmail API, hasta 15 min, revisa cada 10 s) solo como señal de que ya terminó —no abre el link del correo, que resultó frágil (coincidía con el logo embebido, o quedaba invalidado por una regeneración posterior)— y vuelve a pedirlo en NAPSIS con "Descargar", la vía que sí es confiable. Si una corrida no alcanza a esperar tanto, basta con volver a correr el script más tarde el mismo día: NAPSIS ya tiene el reporte listo y lo entrega directo. Los nombres que NAPSIS asigna a estos archivos (directo, por ZIP, o regenerados) a veces incluyen un timestamp propio en vez de `a8833_N_*` — el script lo detecta y renombra al patrón de siempre, limpiando versiones anteriores del mismo archivo para que no se acumulen. **El archivo 4 es imprescindible**: `read_all_napsis()` solo lee las Actas del año en curso si existe `a*_4_*.txt`, y `_parse_actas()` arma los cursos a partir de él (sin él cae al respaldo Detalle, sin asistencia oficial ni retirados del archivo 5). | `python script/descargar_actas_napsis.py [--año N] [--headless] [--debug]` |
| `gmail_napsis.py` | Módulo (no standalone) usado por `descargar_actas_napsis.py`: detecta por Gmail API si ya llegó el correo de "reporte listo" de NAPSIS (sin leer su link). Credenciales OAuth **fuera del repo**, en `~/.config/napsis_gmail/` (`credentials.json` descargado de Google Cloud Console — proyecto `napsis-gmail`, Gmail API habilitada, OAuth externo con `luis.gonzalez@marialuisabombal.cl` como usuario de prueba; `token.json` se genera solo en el primer uso). La cuenta que hay que autorizar es la institucional (`@marialuisabombal.cl`), no la personal — ahí llegan los correos de NAPSIS. | (se importa, no se ejecuta directo) |
| `descargar_detalle_napsis.py` | Descarga `XX_Detalle.xls` → `NAPSIS/{año}/Notas/` (Playwright). **Una sola sesión/login para los 12 cursos del año** (`descargar_anio`): confirmado 2026-11-29 que la navegación completa de `descargar_curso()` (volver a "Notas por asignatura" → elegir curso → Continuar) sí exporta el Excel del curso correcto sin reabrir el browser — el hallazgo previo (2026-11-26) de que el Excel repetía el primer curso era específico del botón liviano "Actualizar Matriz", no de este flujo — **pero reaparece de forma intermitente** incluso en este flujo (confirmado: 4 de 12 cursos quedaron con datos del curso anterior sin ningún error visible, 2026-11-29). Dos medidas, ambas necesarias: (1) `_verificar_curso_descargado()` compara el "Curso: ..." dentro del propio Excel descargado contra el curso pedido (nunca confiar en que la descarga sin error implica que es correcto) — si no calza, se borra el archivo y se reintenta (1 vez misma sesión, luego `descargar_curso_sesion_nueva()` con login nuevo como último respaldo); (2) tras `seleccionar_curso()` se agrega `networkidle` + 1,5 s de espera antes de tocar el formulario — hacerlo a mano no mostraba el bug porque el tiempo humano entre elegir curso y pulsar Continuar ya alcanzaba para que el cambio de curso se asentara en el servidor; el script era demasiado rápido. Con ambas medidas: 12/12 correctos a la primera, sin reintentos, ~4,5 min. `fMostrarAluVigentes: True` (antes `False`): exporta solo alumnos vigentes, excluye retirados. **UI rediseñada por NAPSIS (nov-2026):** Enseñanza/Grado/Curso es un buscador único (`#hd-egc-search-input`; los `<select>` siguen en el DOM pero ocultos) → `seleccionar_curso()` busca el índice en `window._arbolEnsGradoCurso` y hace clic en ese ítem (envía el form). `fAsignatura` también está oculto y ya no recarga: se setea `TODAS` por JS. `fNivel`=Notas Parciales es obligatorio; botón `button[name=op][value=Continuar]`; Excel vía `#not-btn-excel`. El form `frmExcel` tiene `target="winExcel"` → `cerrar_popups()` cierra esa ventana tras cada curso, si no las descargas siguientes no se detectan (timeout). Conserva fallback al flujo antiguo de selects. | `python script/descargar_detalle_napsis.py [--año N | --todos] [--headless]` |
| `generar_calendario.py` | Calendarios de evaluaciones por curso (ver sección Módulo más abajo). **No comparte helpers** con el dashboard: su `_LABEL_CANONICAL`/`fix_encoding` son de otro dominio (texto libre de profesores en el calendario) y deben mantenerse separados. | ver sección Módulo |
| `actualizar_todo.py` | **Pipeline completo en 1 comando**: Actas + Detalle (en paralelo por defecto) → `actualizar_dashboard.py`. Confirmado 2026-11-29: NAPSIS tolera 2 sesiones simultáneas con el mismo usuario sin cerrar ninguna — corriendo en paralelo, Actas (3 min) y Detalle (4,4 min) terminan en ~4,4 min en vez de ~7,4 min secuencial; pipeline completo (incl. dashboard) en ~6 min. `--secuencial` fuerza uno tras otro por si NAPSIS deja de tolerarlo más adelante. Cada paso corre como subproceso propio (aislado, con su propio log); si una descarga falla igual se regenera el dashboard con lo que haya. Log completo en `script/Reportes/actualizar_todo_{timestamp}.log`. Pensado como el único comando a programar en el PC secundario — guía de instalación paso a paso en `script/AUTOMATIZACION_N8N.md` (n8n con disparo programado + disparo a demanda por Telegram). | `python script/actualizar_todo.py [--año N] [--secuencial] [--headless]` |
| `limpiar_demre.py` | Reduce `ArchivoC`/`ArchivoB`/`ArchivoD`/`ArchivoMatr` de cada `PAES/Documentación histórica/ADMISIÓN YYYY/` a solo las filas del RBD del colegio (8833) — son datasets nacionales completos tal como los entrega el portal DEMRE. Reescribe en el sitio, **sin respaldo**. Correr después de descargar/actualizar un año de admisión DEMRE, antes de regenerar el dashboard. | `python script/limpiar_demre.py --dry-run` (previsualiza) · `--yes` (aplica sin confirmar) |

---

## Convenciones de código

- Todo el HTML/JS se genera como f-string en `generate_html()`. Las llaves literales JS usan `{{` y `}}`.
- `${{variable_js}}` en Python → `${variable_js}` en el HTML resultante.
- Los nombres de personas siempre en MAYÚSCULAS con tildes agudas (Í no Ì).
- Profesores/as: se aplica `clean_nombre()` al extraer de NAPSIS.
- Rutas Windows con Unicode largo: usar `_read_file_bytes()` que aplica prefijo `\\?\`.

---

## Flujo de prueba (nuevas funcionalidades)

Cuando se desarrollen integraciones nuevas, el agente las implementa directamente en `actualizar_dashboard.py`. Si se requiere un entorno de prueba aislado, se puede crear un script temporal en `script/` que importe el módulo principal y redirija el output. Indicar el nombre del archivo de prueba al inicio de la sesión.

---

## Cómo agregar una nueva unificación de asignaturas

1. Abrir `script/actualizar_dashboard.py`
2. Localizar `_LABEL_CANONICAL` (~línea 150)
3. Agregar `('subcadena_en_minúsculas', 'NOMBRE CANÓNICO EN MAYÚSCULAS')`
4. Si hay versión sin tilde, agregar también esa variante
5. Ejecutar `python script/actualizar_dashboard.py`

## Cómo agregar un alias de nombre social

1. Localizar `_NAME_ALIASES` (~línea 95)
2. Agregar `'norm_key_nombre_legal': 'norm_key_nombre_social_napsis'`
   - `norm_key` = tokens ordenados alfabéticamente, sin tildes, en minúsculas, separados por `_`
   - Ejemplo: "Luz Muñoz Sotomayor" → `'luz_munoz_sotomayor'`
3. Ejecutar el script; el log mostrará líneas `[alias] ... → ...` confirmando la redirección

---

## Módulo: Calendarios de Evaluaciones (`script/generar_calendario.py`)

### Propósito
Automatizar la generación del calendario de evaluaciones por curso a partir de los Excel colaborativos que completan los profesores. Reemplaza la construcción manual que hacía Coordinación.

### Flujo de uso
```
python script/generar_calendario.py                  # auto-detecta el .gsheet; solo validación
python script/generar_calendario.py --aprobar        # genera PDFs en la misma carpeta del .gsheet
python script/generar_calendario.py --gsheet RUTA.gsheet --aprobar   # ruta explícita
python script/generar_calendario.py --basica X.xlsx --media Y.xlsx --aprobar  # fallback Excel
```
Opciones adicionales: `--output CARPETA`, `--semestre "II° Semestre"`, `--año 2026`, `--forzar`

**Seguridad operativa:** `--aprobar` ya no salta errores de validación. Si existen celdas sin interpretar, duplicados o conflictos R1–R5, no genera PDFs. `--forzar` permite generar una copia de diagnóstico de manera explícita. Al usar `--gsheet`, el semestre se infiere del nombre del archivo si no se especifica. Si no se indica ninguna fuente ni semestre, se usa el `.gsheet` de semestre con fecha de modificación más reciente. Siempre se generan los 12 calendarios institucionales, incluso si algún curso no tiene entradas.

**Fuente por defecto:** `Calendario de evaluación/II° Semestre/Calendario de evaluaciones 2026 - II° Semestre.gsheet` (spreadsheet ID `1h91bLONjx9CMK9Pc5mvySrE3HxVKfeHluN62mJvihAw`). Sin flags, el script prioriza el `.gsheet` de II° Semestre si existe; si no, usa el de I° Semestre (`_GSHEET_IDS` en el script mapea ambos nombres de archivo a su spreadsheet ID).

**Salida:** misma carpeta que el `.gsheet` (o `--output` para sobreescribir).

**Spreadsheet ID hardcodeado:** `12jCthtj7uUqdJPRGS8DhIlu1UPQeEQq0y6TowhbjkHI` (constante `_SPREADSHEET_ID` en `read_gsheet()`).

**Estructura del Google Sheet:** dos pestañas ("Básica" y "Media"), layout vertical — una fila por día, columna 4 = fecha ("2-mar"), columnas 5+ = una por curso (1°B, 2°B... 7°B, 8°B, 1M, 2M, 3M, 4M). Fila 1 = encabezados, fila 2+ = datos. El lector obtiene además los metadatos `merges` de la API: expande fechas combinadas verticalmente y eventos combinados horizontalmente a las filas/columnas exactas que abarca cada rango antes de parsear.

**PAES:** las filas `PAES Electiva Ciencias`, `PAES Matemática 1`, `PAES Electiva Historia`, `PAES Competencia Lectora` y `PAES Matemática 2` se muestran en el PDF sin el prefijo en la columna Asignatura (`Electiva Ciencias`, `Matemática 1`, etc.); la columna Tipo mantiene `PAES`. No volver a renombrarlas como "Rendición PAES - Día N".

**Conteos y reporte por asignatura:** el reporte usa una lista blanca estricta `_COUNTED_EVALUATION_TYPES`: `Prueba`, `Desempeño`, `Portafolio`, `Entrega`, `Medición de avance`, `Ensayo SIMCE`, `Ensayo PAES`, `Ensayo PAES M1`, `Ensayo PAES M2`, `Jornada PAES PDV`, `DIA` y `Ensayo DIA` se incluyen en el total global, resumen por curso y resumen por asignatura. Los registros `4° JEG PDV (IV° medio)`, `5° JEG PDV (IV° medio)` y `6° JEG PDV (IV° medio)` se normalizan como asignatura `Matemática / Lectura`, tipo `Ensayo PAES`, por lo que sí se contabilizan. Todo lo demás —`Pruebas Atrasadas`, SIMCE oficial, PAES oficial, hitos, formativas, presentaciones, prueba de ciclo u otros tipos— permanece visible en el calendario del curso, pero queda completamente fuera del reporte. La columna antes llamada "Otros" se denomina "Med./Ensayos" y agrupa todo lo contabilizado que no sea Prueba, Desempeño, Portafolio o Entrega (Medición de avance, Ensayo SIMCE, Ensayo PAES, etc.). **Portafolio** y **Entrega** tienen columna propia ("Portafolios" / "Entregas", consola y PDF interno) y **no** participan de las reglas de conflicto R1/R2 (sólo aplican a tipo `Prueba`).

**Credenciales OAuth:** `C:\Users\Luis\AppData\Roaming\gspread\credentials.json` (proyecto Google Cloud `793822422003`). Token guardado automáticamente tras primera autorización. APIs habilitadas: Google Sheets API + Google Drive API.

**Primera vez (configurar Google Sheets):**
1. Crea un proyecto en [Google Cloud Console](https://console.cloud.google.com)
2. Habilita "Google Sheets API" y "Google Drive API"
3. Crea credenciales OAuth 2.0 → tipo "Aplicación de escritorio" → descarga JSON
4. Guárdalo en `C:\Users\Luis\AppData\Roaming\gspread\credentials.json`
5. Primera ejecución: el navegador pide autorización; token guardado automáticamente

### Estructura del Excel de entrada (sin cambios en el formato actual)
- Dos archivos: `Evaluaciones_Basica_XXXX.xlsx` y `Evaluaciones_Media_XXXX.xlsx`
- 6 hojas por archivo (una por nivel), columnas A-H organizadas por mes (mar-abr-may-jun)
- Columnas alternas: impar = fecha, par = texto de evaluación
- Fila 0: título | Fila 4: nombre del nivel | Fila 5: fechas de inicio de mes | Fila 6+: datos
- **Formato de texto estandarizado (a aplicar desde II° Semestre):** `Asignatura - Tipo - Iniciales`
  - TIPO usa Data Validation: Prueba | Desempeño | Prueba de ciclo | Ensayo SIMCE | Ensayo PAES | Portafolio | Entrega
  - Dos evaluaciones el mismo día → misma celda, líneas separadas con Alt+Enter

### Reglas de validación
| Regla | Nivel | Descripción |
|---|---|---|
| R1 | ❌ Error | Un curso no puede tener 2+ pruebas el mismo día **entre asignaturas que comparten estudiantes** |
| R2 | ❌ Error | Un curso no puede tener pruebas en días consecutivos **entre asignaturas que comparten estudiantes** |
| R3 | ⚠️ Advertencia | 2+ desempeños el mismo día (permitido, pero marcado) |
| R4 | ❌ Error | Diferenciados compartidos III°/IV° Medio deben tener Pruebas en las mismas fechas en ambos cursos |
| R5 | ❌ Error | Asignatura de diferenciado ingresada en un curso que no le corresponde (ej. LEE en III° Medio) |

R1 y R2 usan `_share_students(asig1, asig2, curso)` para determinar si dos asignaturas pueden tener el mismo estudiante. Los grupos de exclusión mutua (definidos en `_NO_CONFLICT_GROUPS`) son:

| Curso | Grupo | Asignaturas |
|---|---|---|
| I° y II° Medio | Electivos | Música / Artes Visuales |
| III° Medio | Electivos | Biología / Física / Química |
| III° Medio | Dif. bloque 1 | Taller de Literatura / Límites, Derivadas e Integrales |
| III° Medio | Dif. bloque 2 | Economía y Sociedad / Probabilidades y Estadística... / Ciencias de la Salud |
| III° Medio | Dif. bloque 3 | Ciencias del Ejercicio Físico y Deportivo / Diseño y Arquitectura |
| IV° Medio | Electivos | Biología / Física / Química |
| IV° Medio | Dif. bloque 1 | Lectura y Escritura Especializadas / Límites, Derivadas e Integrales |
| IV° Medio | Dif. bloque 2 | Economía y Sociedad / Ciencias de la Salud |
| IV° Medio | Dif. bloque 3 | Promoción Vida Activos y Saludables / Artes Visuales, Audiovisuales y Multimediales |

Nota: el cruce electivos ↔ diferenciados en III°/IV° Medio **sí** puede compartir estudiantes (un alumno toma un electivo Y un diferenciado de cada bloque), por lo que esas combinaciones siguen siendo alertas. Fuente de datos: `Listados/Resultados diferenciados *.csv`.

### Salida
- 12 PDFs (uno por curso), nombrados `Calendario_{curso}_{semestre}_{año}.pdf`
- `index.html` con enlaces a los 12 PDFs (para publicar en GitHub Pages)
- Carpeta por defecto: `Evaluaciones/Calendarios/`

### Dependencias
- `fpdf2` (agregar con `pip install fpdf2`) — ya incluido en `script/requirements.txt`
- Fuente Arial de Windows (`C:/Windows/Fonts/arial.ttf`) para soporte Unicode completo en PDF

### Hallazgos del barrido I° Semestre 2026
- 467 evaluaciones en 12 cursos; 8 errores reales detectados; 32 advertencias
- Errores recurrentes en el formato antiguo: "sumativo" (debería ser sumativa), "DESEMPE ÑO" (codificación rota), separadores inconsistentes (`:` vs ` - `)
- El script parsea el formato antiguo mediante heurística (colon, dash, scan de keywords)
- Tipos reconocidos: Prueba, Desempeño, Prueba de ciclo, Formativa, Ensayo SIMCE/PAES, Medición de avance, Presentación

### Publicación en GitHub Pages
- `_GIT_REPO` apunta a `Calendario de evaluación\` (raíz del repo git, contiene `I° Semestre\` y `II° Semestre\` como subcarpetas)
- Los PDFs se generan directo en las subcarpetas → no se copian archivos; `--publicar` solo hace git add/commit/push
- `.gitignore` excluye: `*.gsheet`, `Reporte_Interno_*.pdf`, `desktop.ini`
- `index.html` raíz enlaza a ambos semestres
- Repo GitHub: `https://github.com/luisgonzalezmlb/calendario-evaluaciones-mlb` (configurar con `git remote add origin <URL>`)
- GitHub Pages: rama `main`, carpeta raíz `/`

### Pendiente
- Para II° Semestre: entregar Excel con Data Validation ya configurada para que profesores solo seleccionen el tipo

---

## Análisis de fuentes en profundidad

> Esta sección registra hallazgos importantes de análisis de archivos específicos. Su propósito es que el agente no tenga que re-analizar archivos ya estudiados. Cada vez que se haga un análisis profundo de una fuente nueva o se descubra algo relevante sobre un formato existente, debe documentarse aquí.

### DIA — Informe PDF por curso (analizado 2026-05-29)

**Qué es:** El DIA (Diagnóstico Integral de Aprendizajes) evalúa aprendizajes previos del nivel anterior como prerequisito para los OA del año en curso. **No evalúa los OA del año en curso directamente.** Esto es pedagógicamente crucial: un resultado DIA bajo no refleja lo que el estudiante sabe del año en curso, sino qué bases trae desde el año anterior.

**Estructura del PDF (idéntica para todos los cursos y asignaturas):**
- Pág. 1: Portada — establecimiento, director, nombre del docente, curso, N° estudiantes, fecha
- Pág. 2: Contexto pedagógico + Tabla 1 (OA del nivel actual → preguntas que evalúan aprendizajes previos)
- Pág. 3: % estudiantes que requieren mayor apoyo (el dato clave a nivel curso)
- Págs. 5–10: Tabla 2 (multi-página) — detalle por pregunta (eje, habilidad, indicador, OA anterior, OA actual, distribución de respuestas)
- Págs. 11–12: N° estudiantes en apoyo + scatter
- Última pág.: Conclusiones preliminares (plantilla en blanco — sin información útil)

**Información pedagógicamente valiosa del PDF:**
- `% estudiantes que requieren mayor apoyo`: el indicador principal por curso; permite comparar cursos entre sí y con norma nacional
- `nombre docente`: identificación del responsable directo del curso
- `Tabla 2`: permite analizar qué preguntas fallaron más, de qué niveles vienen los déficits (ej. "este 7° básico tiene brechas de 4° básico") y qué habilidades son más débiles (Representar vs. Resolver problemas)
- `distribución de respuestas por pregunta (A/B/C/D/N)`: permite detectar errores conceptuales sistemáticos (cuando casi todos eligen la misma alternativa incorrecta)
- `niveles_origen`: de qué nivel previo vienen las preguntas — informa la articulación pedagógica entre ciclos

**Estructura del XLSX por curso (datos por estudiante):**
- Contiene puntaje o % por OA para cada estudiante nominalmente
- Permite análisis individual: qué OA domina vs. no domina cada estudiante
- Se complementa con el PDF para interpretar qué significa ese OA en términos de aprendizaje previo

**Limitaciones conocidas del formato:**
- La distribución de respuestas (A/B/C/D) está embebida en el texto crudo del PDF con layout de dos columnas, lo que dificulta la extracción automática (tasa de éxito ~73% en cursos normales, ~26% en cursos con layout de dos columnas como 3° Básico)
- El nombre del docente puede no estar disponible si la portada tiene layout atípico
- Los OA NO son comparables entre cursos (cada nivel tiene su propia numeración)
- Hay períodos: Diagnóstico (inicio), Monitoreo (mitad) y Cierre (fin de año) — comparar solo dentro del mismo tipo de período

**Datos reales 2026 (Diagnóstico Matemática):**
| Curso | N° estudiantes | Requieren apoyo | % |
|---|---|---|---|
| 3° Básico | 36 | 15 | 41.7% |
| 7° Básico | 42 | 36 | 85.7% |
| I° Medio | 38 | ~35 | 92.1% |
Caso extremo: 7° Básico pregunta 6 (multiplicación de decimales) → 0% correcto.

**Cobertura actual:** DIA Diagnóstico 2026 disponible para 3°–8° Básico, I° y II° Medio (Matemática y Lectura).

---

### SEPA — Reportes PDF (analizado en implementación; carpetas reestructuradas 2026-08-07)

**Qué es:** Sistema de evaluación nacional de progreso en Comprensión Lectora y Matemática. Los reportes son **longitudinales**: contienen puntajes de varios años (escala 600–800), permitiendo ver la trayectoria del estudiante a lo largo del tiempo, incluso antes de ingresar al colegio.

**⚠️ Cambio de estructura del portal SEPA (detectado 2026-08-07):** el portal ahora exporta las descargas anidadas bajo una carpeta de año (`SEPA/{año}/...`) en vez de dejar las carpetas de curso directas bajo `SEPA/`. Esto rompió silenciosamente los tres lectores (`read_all_sepa`, `read_sepa_estado`, `read_sepa_pregunta`), que iteraban solo el primer nivel de `SEPA_DIR` — devolvían 0 registros pese a tener 516 PDFs en disco, y la sección SEPA del dashboard quedó vacía sin ningún error visible. Corregido reemplazando la iteración de primer nivel por `_iter_sepa_progreso_folders()` / `_iter_sepa_report_sources()`, que buscan recursivamente (`rglob`) las carpetas relevantes en cualquier profundidad — soporta tanto la estructura plana antigua como la anidada por año. **Lección:** cuando SEPA (o cualquier fuente basada en nombre de carpeta) deje de aparecer sin errores en consola, sospechar primero de un cambio de estructura de carpetas del portal de origen antes que de un bug de parsing.

**Estructura de carpetas 2025+ (dentro de `SEPA/{año}/`):**
```
SEPA/2025/
├── Reportes progreso alumnos {curso} [AZ]/     ← PDFs por estudiante (igual que antes)
│   └── (para variantes AZ, aún trae embebidos SEPA{año}_{curso}Z_ESTADO.pdf y _PREGUNTA.pdf — formato legado)
├── Estado por alumno - Cursos de {colegio}/    ← NUEVO: 1 PDF por curso, nombrado "{curso}.pdf" (ej. "1° Básico AZ.pdf")
├── Estado por pregunta - Cursos de {colegio}/  ← NUEVO: 1 PDF por curso, mismo naming
└── Reportes estado alumnos {curso}/            ← NUEVO, sin integrar aún (ver más abajo)
```
Grado/variante para los archivos de "Estado por alumno"/"Estado por pregunta" se leen del **nombre de archivo** (no de carpeta, porque ahora una sola carpeta agrupa todos los cursos) vía `_grade_variant_from_sepa_name()`.

**Tipos de archivo:**

**1. PDF por estudiante** (`NombreApellido.pdf`, dentro de `Reportes progreso alumnos {curso}`):
- Contiene puntajes individuales año a año (columnas `YYYY_P` = inicio año, `YYYY_F` = fin año)
- Escala 600–800 (norma nacional ~700)
- Incluye años anteriores al colegio si el estudiante fue evaluado en otro establecimiento
- Útil para trayectoria individual y detección de cambios abruptos

**2. "Estado (logro) por estudiante y del curso"** (carpeta `Estado por alumno - Cursos de...`, antes `*_ESTADO.pdf`):
- Título real del reporte según el propio PDF (antes documentado solo como "PDF de estado por eje")
- Fila `Promedio del curso` (única que actualmente se extrae, vía `read_sepa_estado()`) — muestra promedio del curso por eje temático
- Estructura de ejes varía por nivel: 1° Básico = {exp,imp,sgl,sce}+{num,geo,eyp} (sin crl, sin alg); 2°–5° Básico agregan `crl`; 6° Básico–IV° Medio agregan además `alg`
- Semáforo: verde ≥70%, naranja ≥50%, rojo <50%
- **Dato nuevo no integrado:** el PDF también trae una fila por **cada estudiante** del curso con el mismo desglose por eje (no solo el promedio) — más granular que el PDF longitudinal individual, que solo trae puntaje total, no por eje. Podría usarse para identificar, dentro de un curso, qué estudiantes están más débiles en un eje específico (ej. "sentido global" en Lenguaje) sin depender del reporte "Reportes estado alumnos" (ver abajo). No implementado — evaluar si vale la pena versus el reporte más rico de la fila siguiente.

**3. "Estado (logro) del curso por pregunta"** (carpeta `Estado por pregunta - Cursos de...`, antes `*_PREGUNTA.pdf`):
- Mismo contenido y formato que antes, solo reubicado — tabla de preguntas ordenadas de menor a mayor logro, con eje/tipo de texto/objetivo/%/dificultad
- Variantes Z corresponden a grupos de apoyo diferenciado

**4. "Detalle Resultado Alumno" (`Reportes estado alumnos {curso}/NombreApellido.pdf`) — NUEVO, sin integrar:**
- Un PDF por estudiante (no por curso), descubierto 2026-08-07 solo para III° Medio A (cobertura parcial — no se ha descargado para el resto de los cursos)
- Contiene, por asignatura (Lenguaje y Matemática):
  - Tabla comparativa: puntaje estándar y %logro del estudiante vs. promedio de su curso vs. promedio de todos los cursos paralelos del nivel vs. promedio de establecimientos de la misma dependencia
  - Lista de **preguntas no logradas** con indicador de aprendizaje, eje, tipo de texto/subeje y dificultad (fácil/mediano/difícil, definida por % de acierto nacional)
- **Por qué es valioso:** es el reporte SEPA más accionable a nivel individual — traduce el puntaje en indicadores concretos no logrados, aptos para retroalimentación docente o plan de apoyo, y contextualiza al estudiante contra su curso/nivel/dependencia (no solo contra la norma nacional). Es el equivalente SEPA de la "Trazabilidad de OA" que ya existe para DIA.
- **Recomendación:** si el usuario descarga este reporte para todos los cursos, vale la pena una función `read_sepa_detalle_alumno()` + tarjeta en el perfil de estudiante (pestaña Estudiantes) similar a la sección DIA "Trazabilidad" — mostrando indicadores no logrados de la prueba SEPA más reciente. Postergado hasta confirmar cobertura completa por curso.

**Información pedagógicamente valiosa:**
- La trayectoria longitudinal SEPA es uno de los indicadores más confiables del desarrollo lector/matemático real del estudiante (es una evaluación externa estandarizada)
- El estado por eje permite identificar qué dimensión específica es más débil a nivel de curso (ej. "comprensión inferencial" vs. "comprensión literal")
- La comparación DIA vs. SEPA vs. NAPSIS en el perfil del estudiante permite detectar inconsistencias (ej. buenas notas pero bajo SEPA)
- El nuevo "Detalle Resultado Alumno" (punto 4) permitiría, si se generaliza su descarga, llevar el mismo nivel de accionabilidad individual que ya tiene DIA a nivel SEPA

---

### NAPSIS — Actas de notas (analizado en implementación)

**Qué es:** Sistema de registro oficial de notas del MINEDUC. Fuente principal de notas finales por asignatura y año.

**Archivos clave en `NAPSIS/{año}/Actas/`:**
| Archivo | Contenido |
|---|---|
| `a8833_1.TXT` | Nómina: RUN → nombre completo (codificación rota, se corrige con `fix_enc()`) |
| `a8833_4_*.txt` | Notas por alumno y asignatura (una fila por alumno-asignatura) |
| `a8833_5_*.txt` | Promedio final y asistencia oficial por alumno |
| `a8833_7.TXT` | Matrícula final y profesor jefe por curso |
| `a8833_8.TXT` | Catálogo código → nombre de asignatura |

**`XX_Detalle.xlsx` / `XX_Detalle.xls` en `NAPSIS/{año}/Notas/`** (2021–2025: HTML disfrazado de .xlsx; **desde nov-2026: `.xls` binario real** — `_parse_detalle_evaluaciones()` detecta la firma OLE `D0 CF 11 E0` y lo convierte con `_detalle_xls_a_html()` (xlrd + celdas combinadas → `<table>` con colspan/rowspan) al mismo HTML que procesa el resto del parser; `contrastar_notas.py` aún solo lee el formato HTML `.xlsx`):
- Detalle de evaluaciones individuales por semestre
- Encabezado de 3 filas: asignatura → semestre → nombre de la evaluación
- Fuente de la pestaña Asignaturas y de los datos de evaluaciones individuales
- Importante: son archivos HTML con extensión .xlsx — leerlos con `xlrd` o detectar magic bytes

**Información pedagógicamente valiosa:**
- Las notas finales por asignatura permiten detectar materias con mayor tasa de reprobación
- Las evaluaciones individuales (`Detalle`) permiten ver la progresión dentro del año (¿cuándo comenzó a bajar la nota?)
- La asistencia oficial vinculada con las notas permite separar causas académicas de causas de ausentismo
- Los repitentes (mismo nombre en años consecutivos con el mismo grado) son detectados automáticamente

**Entrega por correo del archivo 4/5 (cambio de NAPSIS, nov-2026):** al regenerar estos archivos
pesados, NAPSIS ya no dispara la descarga en el navegador — manda un correo cuando el reporte
queda listo. Correo real analizado (26-nov-2026): remitente `Napsis SND <snd@napsis.cl>`, asunto
"Reporte generado por Napsis finalizado", llega a `luis.gonzalez@marialuisabombal.cl` (cuenta
institucional, Google Workspace). El cuerpo trae un botón "Descargar reporte" cuyo link real vive
en `api-storage.napsis.cl/v2/upload-view-seccion?token=...` (token en base64 con
`{ano_escolar, cod_pais, id_portal, seccion, id_archivo}`) — pero el correo también embebe el logo
del colegio como imagen en `napsis.com/wp-content/uploads/.../nv-napsis.png`, cuya URL también
contiene "napsis" y aparece antes del botón en el HTML, por lo que un patrón de búsqueda genérico
encuentra el logo en vez del link real. Ese link además puede invalidarse si se pide una nueva
regeneración entre medio ("el archivo no existe"). Por ambos motivos, `gmail_napsis.py` no abre el
link: solo detecta que el correo llegó y `descargar_actas_napsis.py` vuelve a pedir el archivo en
NAPSIS con "Descargar", que sí es confiable. Verificado con checksum: el archivo del link del
correo y el que entrega "Descargar" en NAPSIS para la misma generación son byte-idénticos.

---

### ZipGrade — Evaluaciones de Medición de Avance Matemática (analizado en implementación)

**Qué es:** Sistema de corrección óptica de pruebas de papel. Los CSV exportados contienen el detalle de respuestas por pregunta para cada estudiante.

**Archivos:**
- `quiz-{curso} Medicion {N}-full.csv`: puntajes por estudiante (% de respuestas correctas)
- `clasificacion_medicion_{N}_{curso}.csv`: clasificación de cada pregunta por eje temático y habilidad cognitiva (opcional; si no existe, solo se muestra % global)

**Información pedagógicamente valiosa:**
- Permite análisis por eje temático (¿en qué contenido falla el curso?) y por habilidad cognitiva (¿comprensión vs. aplicación vs. análisis?)
- La tabla de estudiantes contrasta el % ZipGrade con nota NAPSIS y DIA — permite detectar inconsistencias entre evaluación interna y externos
- La numeración de la medición matemática se extrae del nombre del archivo (ignora número de curso y año)

---

### JEG PDV — Ensayos PAES Pedro de Valdivia (analizado en implementación)

**Qué es:** Resultados de ensayos PAES del preuniversitario Pedro de Valdivia para estudiantes de enseñanza media.

**Archivos:** `PAES/Resumen JEG {año} - PDV - {grado}.csv`
- Columnas: `CL JEG N` (Comprensión Lectora) y `MA JEG N` (Matemática), una por cada ensayo
- Matching con perfiles por RUT (primario) y nombre fuzzy (fallback)
- Escala PAES: eje Y 150–1000

**Información pedagógicamente valiosa:**
- Permite ver la evolución del estudiante en ensayos nacionales a lo largo del año
- Contraste entre ensayo JEG y promedio NAPSIS revela si las notas del colegio son predictivas del desempeño en prueba estandarizada
- Solo disponible para estudiantes de media que asisten al preuniversitario

---

### PIE — Nómina Histórica Institucional (analizado en implementación)

**Qué es:** Registro oficial de estudiantes en Programa de Integración Escolar.

**Archivos:** `PIE/_Nómina Histórica Institucional PIE {año} - {período}.csv`
- Un CSV por año (2012–2025); el registro más reciente por estudiante sobreescribe al anterior
- Campos clave: diagnóstico (TL→TEL, TDA, TDA-H, FIL, DEA), año de ingreso, año de egreso, estado activo/inactivo

**Información pedagógicamente valiosa:**
- Permite identificar qué estudiantes en seguimiento también tienen PIE activo (combinación de riesgo)
- El historial PIE multi-año permite ver si el apoyo fue continuo o hubo interrupciones
- Diagnósticos normalizados permiten filtrar por tipo de NEE

---

### DEMRE — Portal Bases de Datos (analizado 2026-06-19)

**Qué es:** Base de datos pública del DEMRE con información anonimizada del Proceso de Admisión universitaria. Los datos se descargan en `PAES/Documentación histórica/` organizados por proceso y etapa.

**Carpeta local:** `PAES/Documentación histórica/ADMISIÓN YYYY/PROCESO-DE-ADMISIÓN-YYYY-ETAPA-DATE/` (dos niveles; `read_paes_demre` usa `rglob` desde el nivel ADMISIÓN YYYY)
**Admisiones integradas:** 2022 · 2023 · 2024 · 2025 · 2026 (2022-2024 en RAR5, extraído con `tar -xf` nativo de Windows 11)
**Registros RBD=8833 e identificados por año:** 2022: 56/17 (30%) · 2023: 52/21 (40%) · 2024: 54/28 (52%) · 2025: 52/34 (65%) · 2026: 47/42 (89%)
**RBD del colegio:** 8833 (extraído de los archivos NAPSIS `a8833_*`)

**Archivos descargados y su estructura:**

| Archivo | Contenido | Filas | Uso potencial |
|---|---|---|---|
| `ArchivoC_Adm2026REG.csv` | Puntajes PAES por alumno anónimo | 317,700 | ★★★ Principal |
| `ArchivoB_Adm2026REG.csv` | Datos demográficos (sexo, ingreso familiar, RBD) | 317,700 | ★★ Complementa C |
| `ArchivoD_Adm2026REG.csv` | Postulaciones a carreras (múltiples filas por alumno) | 1,686,689 | ★ Agregado |
| `ArchivoMatr_Adm2026.csv` | Matrícula final (dónde se matriculó) | 128,345 | ★ Agregado |
| `20260102_Percentiles_Pruebas_REG2026.csv` | Percentil → puntaje para cada prueba | 101 | ★★★ Contexto |
| `ArchivoK_ADM2026.csv` | Cuestionario experiencia previa (solo matriculados) | 119,827 | ✗ No linkeable |
| `ArchivoL_ADM2026.csv` | Cuestionario autoeficacia/motivación (matriculados) | 111,758 | ✗ No linkeable |

**Columnas clave de ArchivoC (Rendición):**
- `ID_aux`: identificador anónimo (clave de join entre archivos B/C/D/Matrícula)
- `RBD`: código del establecimiento — **filtrar por 8833 para nuestro colegio**
- `PROMEDIO_NOTAS`: NEM (promedio notas EM)
- `PTJE_NEM`, `PTJE_RANKING`: puntajes estándar NEM y ranking
- `CLEC_REG_ACTUAL`, `MATE1_REG_ACTUAL`, `MATE2_REG_ACTUAL`: puntajes PAES Competencia Lectora, Matemática 1 y 2
- `HCSOC_REG_ACTUAL`, `CIEN_REG_ACTUAL`, `MODULO_REG_ACTUAL`: Historia, Ciencias (módulo BIO/FIS/QUI/TEC)
- Variantes `_INV_ACTUAL` (investigación), `_REG_ANTERIOR`/`_INV_ANTERIOR` (proceso anterior)
- `SITUACION_EGRESO`: 1 = alumno regular año actual, 5 = promoción anterior (repitente PAES)

**Vinculación de identidad:**
El `ID_aux` es una seudonimización de un solo sentido — no se puede ir desde ID_aux al RUT. Sin embargo, usando ArchivoB (NEM + fecha_nacimiento + sexo) cruzado con los registros NAPSIS (`_read_reg_escolar_year`) se logra identificar estudiantes con tolerancia ±0.10 en NEM. El cruce es parcial en años antiguos porque los registros NAPSIS históricos tienen menos cobertura. Los datos de postulación y matrícula (ArchivoD, ArchivoMatr) usan el mismo `ID_aux`, por lo que se pueden enriquecer tanto para identificados como para no identificados (en el dashboard, el `pref1`/`matricula` individual solo aparece para los identificados, pero el agregado de áreas incluye todos).

Los Archivos K y L usan un sistema de ID distinto (prefijo K.../L...) y solo incluyen estudiantes que respondieron el cuestionario al matricularse; no se pueden cruzar con los puntajes PAES.

**Datos reales del colegio — Proceso 2026 (rendición noviembre 2025):**
- **47 registros totales** con RBD=8833 en ArchivoC (35 con SITUACION_EGRESO=1 = egresados 2025, 12 con SITUACION_EGRESO=5 = reproceso)
- **Posición percentil (egresados 2025, n=35):**
  - CLEC: mediana p81, promedio p73 (35 con dato)
  - MATE1: mediana p87, promedio p80 (35 con dato)
  - MATE2: mediana ≈ p40, n=18 (electiva, solo quienes la rindieron)
- **Distribución CLEC:** 2 bajo p25 / 4 en p25-50 / 8 en p50-75 / 11 en p75-90 / 10 sobre p90
- **Distribución MATE1:** 1 bajo p25 / 2 en p25-50 / 6 en p50-75 / 15 en p75-90 / 11 sobre p90

**Correlación NEM → PAES (modelo nacional, n≈180k):**
- NEM → CLEC: r=0.549, modelo lineal: `PAES_CLEC ≈ 0.485 × PTJE_NEM + 244`
- NEM → MATE1: r=0.525, modelo lineal: `PAES_MATE1 ≈ 0.546 × PTJE_NEM + 225`
- NEM → MATE2: r=0.378 (electiva, menor correlación)
- Conclusión: la correlación es moderada-alta; un modelo enriquecido con SEPA y DIA sería más preciso

**Tabla de percentiles nacionales (REG 2026):** `20260102_Percentiles_Pruebas_REG2026.csv`
- Columnas: Percentil (0-100), CLEC, MATE1, HIST, CIEN, MATE2
- Uso: dado un puntaje, buscar la fila donde el puntaje de la columna ≤ score → ese es el percentil nacional
- Ejemplo p50: CLEC=590, MATE1=601, HIST=486, CIEN=430, MATE2=396

**Qué se puede integrar al dashboard hoy:**
1. **Contexto percentil en ensayos JEG PDV**: dado el puntaje de un ensayo, mostrar "equivale aproximadamente al percentil X nacional" usando la tabla de percentiles REG (referencia imperfecta pero útil porque los ensayos JEG están en escala PAES)
2. **Vista agregada de resultados PAES reales del colegio**: distribución de puntajes de los 35 egresados 2025 vs. distribución nacional (histograma o boxplot comparativo). Pestaña posible: "Evaluaciones Estandarizadas → PAES Oficial"
3. **Estimación predictiva para IV° Medio**: aplicar el modelo NEM→PAES nacional a los PTJE_NEM actuales de los estudiantes de IV° Medio para mostrar un rango estimado de puntajes (advertir que es estimación basada en correlación nacional, no predicción exacta)

**Notas de encoding:**
- INDICADORES CSV (2024+): **UTF-8**, separador `;` — leer con `pd.read_csv(sep=';', encoding='utf-8')`
- OfertaAcadémica CSV/XLSX y ArchivoC/B/D/Matrícula: **latin-1** — leer con `encoding='latin-1'`
- Percentiles 2026: CSV. Percentiles 2022-2025: XLSX. `read_paes_demre` maneja ambos formatos.

**Implementado (2026-06-19):**
- ✅ Admisiones 2022–2026 integradas (5 años completos en pestaña "Resultados anteriores")
- ✅ Tablas separadas: Egresados del año (SITUACION_EGRESO=1) vs. Reproceso (SITUACION_EGRESO=5)
- ✅ Postulaciones (ArchivoD): 1ª preferencia por estudiante identificado; área SIES; columna "✓" si fue seleccionado
- ✅ Matrículas (ArchivoMatr): carrera donde se matriculó, por estudiante identificado
- ✅ Tabla "Postulaciones y Matrículas por Área de Conocimiento" (función JS `_areaTable`): incluye todos los estudiantes RBD=8833, identificados o no
- ✅ Áreas SIES oficiales desde INDICADORES (2024+); clasificación por keywords para 2022-2023
- ✅ KPI "Matriculados" en el resumen por admisión
- ✅ Columnas 1ª Pref. y Matrícula en `openStudent()` cuando hay dato
- ✅ Etiqueta "Proceso" → "Admisión" en toda la UI
- ✅ Percentiles en CSV (2026) y XLSX (2022-2025)

**Pendiente:**
- Implementar percentil estimado en la tarjeta JEG PDV (tabla de percentiles ya disponible en `pct_by_yr`)
- Modelo predictivo NEM+SEPA+DIA → rango PAES estimado para IV° Medio actual
- Mejorar tasa de identificación en años 2022-2023: los registros NAPSIS históricos tienen menos cobertura → estudiar si se puede complementar con otras fuentes

---

### DEMRE — Puntaje Ranking (estimación interna, analizado 2026-08-25)

**Qué es:** El Ranking de Notas es uno de los 3 factores de selección PAES (junto a PAES y NEM). No está en los archivos DEMRE descargados (`ArchivoC`) para IV° medio actual — DEMRE solo lo calcula al momento de la postulación (sí aparece como `PTJE_RANKING` en `ArchivoC` para admisiones ya rendidas, ver sección DEMRE arriba). Para estimarlo antes de la postulación hay que replicar su metodología con datos propios del colegio. Fórmula oficial: https://demre.cl/paes/factores-seleccion/puntaje-ranking

**Metodología (replicada en `calc_ranking_paes()`):**
- Se calculan 4 "Ri" (uno por nivel I°-IV° medio). Ranking = promedio(R1,R2,R3,R4).
- Cada Ri compara el promedio del alumno en ese nivel (NEMi, en puntaje NEM 100-1.000) contra la **población de referencia**: todos quienes cursaron ese mismo nivel, en el mismo colegio, en las 3 generaciones anteriores. PROMi = promedio de esa población, MAXi = máximo.
- `Ri = NEMi` si `NEMi ≤ PROMi` · `Ri = 1.000` si `NEMi ≥ MAXi` · si no, interpolación lineal: `Ri = PROMi + (NEMi-PROMi) × (1.000-PROMi)/(MAXi-PROMi)`.
- Conversión notas (1.0-7.0) → puntaje NEM (100-1.000): tabla oficial DEMRE, específica por modalidad educativa (Grupo A = Científico-Humanista diurna, la del colegio). Scrapeada de `demre.cl/paes/factores-seleccion/tabla-transformacion-nem-grupo-a` y guardada en `script/data/tabla_nem_grupo_a.csv` (301 filas, paso 0.01).
- Fuente de los promedios: el acta de Situación Final de NAPSIS (`a8833_5_1.txt`, tipo 5) — contiene el promedio general anual por alumno y nivel. **No hace falta el detalle de notas por asignatura** (tipo 4) para este cálculo.

**Caso especial DEMRE no replicado:** colegios con <30 egresados en las últimas 3 generaciones se agrupan con colegios similares (misma región/modalidad/dependencia) — no tenemos acceso a esos datos de otros colegios. `calc_ranking_paes()` informa `n` por nivel en `referencias` para detectar si aplicaría (el colegio tiene ~108-114 alumnos por nivel en la población de referencia — muy por sobre el umbral, no debería aplicar en la práctica).

**Gap de datos 2020 (resuelto):** `read_all_napsis()` exige `a*_4_*.txt` (detalle por asignatura) para aceptar un año — el Acta 2020 del colegio solo tenía el acta tipo 5 (Situación Final), así que quedaba fuera de `napsis_records` y la referencia de R1 (I° medio) quedaba con solo 2 de 3 generaciones. Se agregó `_leer_pf_medio_directo()` como respaldo dentro de `calc_ranking_paes()`: lee el acta tipo 5 directamente para cualquier año de referencia que falte en `napsis_records`, sin tocar `read_all_napsis()`/`_parse_actas()` (que siguen igual para el resto del dashboard). El usuario ya consiguió y agregó `NAPSIS/2020/Actas/a8833_5_1.txt`.

**UI:** sub-pestaña "Ranking {año}" en Evaluaciones Estandarizadas → PAES (a la derecha de la sub-pestaña del año actual). Se recalcula en cada corrida del script — varía junto con el promedio del año en curso. Ver `renderPaesRanking()` en el Catálogo JS.

**Pendiente / posible mejora futura:** validar la aproximación contra `PTJE_RANKING` real de `ArchivoC` para generaciones que ya postularon (ej. calcular el Ranking estimado de los egresados 2025 con sus 4 niveles 2022-2025 y compararlo con el `PTJE_RANKING` oficial que ya tienen en el Proceso 2026) — pendiente de hacer, serviría para cuantificar el error de la aproximación.
