# Evidencia del laboratorio

## Alcance y fuentes

Este documento vincula los requisitos con los cuatro escenarios automatizados y las comprobaciones realizadas hasta el cierre de fase 8. El [README](../README.md) reúne las instrucciones de ejecución y generación de nuevas evidencias.

| Fuente | Qué acredita |
|---|---|
| Repositorio inspeccionado | Requisitos, datos, node IDs, contratos, aserciones, fixtures y contenido de los commits. |
| Artefactos locales inspeccionados | Conteos de archivos, IDs y estados Allure en los JSON originales, y coincidencia de los inventarios de integridad disponibles. |
| Decisiones del coordinador e informes previos | Aprobaciones de matrices y contratos, modalidad de cada corrida, causa TLS, salidas de Pytest y controles sin artefacto Allure. |

Una expectativa de la matriz se contrasta con el resultado de una corrida identificada. Los datos faltantes se dejan explícitos. El estado de un escenario en Allure, el estado que imprime Pytest, el código de salida y el estado HTTP corresponden a planos distintos de evidencia.

## Matrices aprobadas y trazabilidad

La siguiente tabla es una **consolidación documental**, no una copia literal de las matrices originales. El coordinador confirmó que la matriz inicial se aprobó al cerrar 6.2 y la del reto al cerrar 8.2. Los requisitos y las decisiones históricas aprobadas se contrastaron con los datos y suites vigentes. Las precondiciones y riesgos se expresan en términos operativos. [Reglas de negocio](../context/business-rules.md) · [Estándares de pruebas API](../context/api-standards.md)

| ID del escenario | Requisito asociado | Nombre del escenario | Endpoint y método HTTP | Tipo de prueba | Precondiciones | Datos de entrada | Resultado esperado | Validaciones | Prioridad | Riesgo | Estado de definición |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `API-USR-001` | RF-01 a RF-03 | Consultar el usuario 1 | `GET /users/1` | Positiva, contrato | Configuración y fixture de cliente disponibles. En HTTP externo, servicio accesible con TLS válido. | `users.json`, registro `API-USR-001`, ID `1` | HTTP 200 y usuario solicitado | Estado exacto, `application/json`, JSON válido, `User` e ID `1` | Alta | Disponibilidad, TLS, contrato o desalineación de los datos | Aprobada en 6.2 |
| `API-USR-002` | RF-01 a RF-03 | Consultar un usuario ausente | `GET /users/999` | Negativa, funcional | Configuración y fixture de cliente disponibles. En HTTP externo, servicio accesible con TLS válido. | `users.json`, registro `API-USR-002`, ID de entrada `999` | HTTP 404 y objeto JSON válido | Estado exacto, `application/json`, JSON válido y raíz objeto según CT-008. CT-009 excluye un modelo de error. | Alta | Confundir un fallo de transporte con el 404 esperado | Aprobada en 6.2 |
| `API-PST-001` | RF-01 a RF-03 | Consultar la publicación 1 | `GET /posts/1` | Positiva, contrato | Configuración y fixture de cliente disponibles. En HTTP externo, servicio accesible con TLS válido. | `posts.json`, registro `API-PST-001`, ID `1` | HTTP 200 y publicación solicitada | Estado exacto, `application/json`, JSON válido, `Post` e ID `1` | Alta | Disponibilidad, TLS, contrato o desalineación de los datos | Aprobada en 6.2 |
| `API-PST-002` | RF-01 a RF-04 | Consultar la publicación 2 | `GET /posts/2` | Positiva, contrato | Configuración y fixture de cliente disponibles. En HTTP externo, servicio accesible con TLS válido. | `posts.json`, registro `API-PST-002`, ID `2` | HTTP 200 y publicación solicitada | Estado exacto, `application/json`, JSON válido, `Post` e ID `2` | Alta | Disponibilidad, TLS, contrato o desalineación de los datos | Aprobada en 8.2 |

La fixture `scenario_data` carga cada registro por ID y la fixture `api_client` abre y cierra un cliente por caso. El reto se selecciona por su node ID. [Fixtures](../tests/conftest.py)

| Escenario | Datos | Node ID de Pytest | Evidencia de ejecución |
|---|---|---|---|
| `API-USR-001` | [users.json](../tests/data/users.json) | `tests/users/test_users.py::test_get_existing_user[API-USR-001]` | Simulación conforme y fallo intencional. Pasó en recuperación externa y regresión final. |
| `API-USR-002` | [users.json](../tests/data/users.json) | `tests/users/test_users.py::test_get_nonexistent_user[API-USR-002]` | Simulación conforme. Pasó en recuperación externa y regresión final con HTTP 404. |
| `API-PST-001` | [posts.json](../tests/data/posts.json) | `tests/posts/test_posts.py::test_get_existing_post[API-PST-001]` | Simulación conforme y fallo intencional. Pasó en recuperación externa y regresión final. |
| `API-PST-002` | [posts.json](../tests/data/posts.json) | `tests/posts/test_posts.py::test_get_existing_post[API-PST-002]` | Pasó en simulación, corrida externa individual y regresión externa final. |

## Decisiones de contrato

Los identificadores CT y su aprobación proceden del coordinador. Las implementaciones de referencia se pueden consultar en el [modelo de usuario](../framework/models/user.py), el [modelo de publicación](../framework/models/post.py), las [aserciones](../framework/assertions.py) y las suites de [usuarios](../tests/users/test_users.py) y [publicaciones](../tests/posts/test_posts.py).

| ID | Decisión aprobada |
|---|---|
| CT-001 | Tipos estrictos. |
| CT-002 | Campos definidos obligatorios, incluidos los anidados. |
| CT-003 | Campos definidos no nulos. |
| CT-004 | `extra="ignore"` en todos los modelos. |
| CT-005 | `User`, `Address`, `Geo` y `Company` en `user.py`. `Post` en `post.py`. |
| CT-006 | Cadenas estrictas. Los formatos, rangos y patrones requieren respaldo en el contrato. |
| CT-007 | Comparación escalar del ID solicitado en el escenario positivo. |
| CT-008 | HTTP 404 exacto, media type `application/json`, JSON válido y raíz objeto. Se admite un objeto no vacío y no se fija su estructura exacta. |
| CT-009 | El caso 404 se comprueba con aserciones de respuesta, sin modelo Pydantic de error. |
| CT-010 | Atributos en `snake_case`. Aliases JSON `userId` → `user_id` y `catchPhrase` → `catch_phrase`. |
| CT-011 | Media type `application/json`, sin exigir un charset fijo. |
| CT-012 | Los valores observados se fijan únicamente cuando existe un requisito que los respalda. |

## Catálogo de corridas Allure

Cada nombre identifica una carpeta bajo `allure-results/` y otra bajo `allure-report/`. Los conteos y estados Allure se contrastaron con los artefactos locales. La modalidad, la causa TLS y las salidas de consola se atribuyen a los registros anteriores y al coordinador.

| Actividad y carpeta | Modalidad | Resultados originales / reporte | Estado Allure | Resultado Pytest |
|---|---|---:|---|---|
| 6.9.2 · `diagnostic-checks/conforming` | `MockTransport` | 19 / 154 | 3 `passed` | 3 `passed`. Duración y código sin confirmar aquí. |
| 6.9.2 · `diagnostic-checks/intentional-id-failures` | `MockTransport`, ID de respuesta alterado deliberadamente | 13 / 149 | 2 `failed` | 2 fallos intencionales. Duración y código sin confirmar aquí. |
| 6.9.3 · `initial-real` | HTTP externo, bloqueo TLS | 13 / 148 | 3 `broken` | `3 failed in 2.80s`, código `1`. |
| 6.9.3 · `initial-real-tls-recovery` | HTTP externo, recuperación con confianza TLS del sistema | 13 / 148 | 3 `passed` | `3 passed in 3.22s`, código `0`. |
| 8.4.2 · `challenge-real` | HTTP externo | 5 / 142 | 1 `passed` | `1 passed in 0.59s`, código `0`. |
| 8.4.2 · `final-regression-real` | HTTP externo | 17 / 151 | 4 `passed` | `4 passed in 1.40s`, código `0`. |
| **Total** | | **80 / 892** | | **972 artefactos** |

Los dos fallos diagnósticos indujeron discrepancias de ID para `API-USR-001` y `API-PST-001`. Demuestran que la comprobación escalar detecta la discrepancia. El intento externo inicial falló por transporte antes de obtener una respuesta HTTP útil. El `broken` de Allure y el `failed` de Pytest describen el mismo intento desde capas diferentes.

La recuperación autorizada usó `API_TLS_TRUST=system` de forma temporal, con verificación de certificado y hostname. En 8.4.2.A se cerró `BLQ-801` al localizar y verificar Allure CLI `3.33.0` ya instalado fuera del repositorio. En 8.4.2 se volvió a usar la confianza del sistema y se restauró el estado previo de la variable. El reto individual registró `GET /posts/2` con HTTP 200. La regresión registró HTTP 200 para `/posts/1`, `/posts/2` y `/users/1`, y 404 para `/users/999`.

Por ejemplo, el log del reto individual registra **325,271 ms** para la solicitud HTTP. Los **0,59 s** de Pytest corresponden a la corrida, incluidas las comprobaciones de la prueba. La generación HTML se midió por separado y terminó con código `0` para ambos reportes de 8.4.2.

El informe histórico de 8.4.2 registró estos resultados individuales de la regresión externa. Las duraciones HTTP son diagnósticas y no acreditan rendimiento ni cumplimiento de un SLA.

| Escenario | HTTP esperado | HTTP obtenido | Duración HTTP | Resultado |
|---|---:|---:|---:|---|
| API-PST-001 | 200 | 200 | 266.429 ms | Passed |
| API-PST-002 | 200 | 200 | 243.091 ms | Passed |
| API-USR-001 | 200 | 200 | 240.661 ms | Passed |
| API-USR-002 | 404 | 404 | 276.338 ms | Passed |

### Evidencias adicionales sin reporte Allure nuevo

| Actividad | Modalidad | Resultado histórico aprobado |
|---|---|---|
| 7.3 | HTTP local real, `ThreadingHTTPServer` | `DYN-731` a `DYN-736`: persistencia y aislamiento de cookies, conexiones TCP `1, 1, 2`, `ReadTimeout` con 120 ms ante una demora de 450 ms y cierre de clientes y recursos. Son controles técnicos. |
| 7.5.3 | Pytest con `MockTransport` y bloqueo de red | Tres escenarios iniciales, `3 passed in 0.20s`, código `0`. |
| 8.4.1 | Pytest con `MockTransport` y bloqueo de red, dos procesos | Reto `1 passed in 0.21s` y suite `4 passed in 0.19s`. Ambos códigos `0`. |

## Integridad y acceso

- **6.9.4.** El registro histórico acredita la verificación de **525 hashes** en el alcance de esa actividad. No está disponible aquí el manifiesto histórico completo. Se conserva el resultado reportado sin reconstruirlo.
- **Desde 7.5.1.** Los manifiestos prospectivos registran los SHA-256 sobre bytes del directorio de trabajo. Las correcciones de 7.5.2 y la incorporación del reto en 8.3 actualizaron únicamente los hashes aprobados de los archivos afectados. En 9.3 se verificaron los 30 hashes vigentes y el hash aprobado del README.
- **Evidencias de corrida.** Los inventarios disponibles cubren **657 artefactos anteriores** (58 resultados y 599 archivos de reportes) y **315 nuevos de fase 8** (22 resultados y 293 archivos de reportes). En 9.3 se compararon los conteos y los SHA-256 de los inventarios de rutas relativas y hashes individuales de las doce carpetas. Los **972 archivos** coincidieron con las referencias disponibles.
- **Revisiones.** La corrida de 7.5.3 se hizo con el árbol de correcciones aprobado de 7.5.2. Las corridas de 8.4 usaron el árbol de 8.3, con HEAD `979f4133228f09d1a5825ba2d614afaad9817725` y dos archivos del reto modificados con hashes aprobados. El commit `b56b297280291b69be5704145f92a71978c75fe8` incorporó esos cambios conservando los hashes. Las demás corridas se identifican por actividad y artefacto cuando falta una revisión exacta comprobable.

Los siguientes SHA-256 corresponden a los **inventarios de archivos** reportados en 8.4.2 para cada ruta.

| Ruta | Archivos | SHA-256 del inventario |
|---|---:|---|
| `allure-results/challenge-real` | 5 | `e39d751098bbfb44fac2161ebb7a1e21df0320621682b6a73ec5cd3a51ad6644` |
| `allure-report/challenge-real` | 142 | `46e13346a8cffc1736aafa5c44dc9c889f04e906a0b09ee1eb43733769b1d504` |
| `allure-results/final-regression-real` | 17 | `03cb26bc7f19f0f06459d11ec5d96636549ca87e3cc5b6c812c09422fc76cb77` |
| `allure-report/final-regression-real` | 151 | `4ab41cbd83dac997b4c2c08890e398240da0f306a4717a818307f0dd7e7512dc` |

Los resultados y reportes quedan locales y excluidos por [.gitignore](../.gitignore). Las rutas del catálogo sirven en el entorno que conserva los artefactos. Para compartir evidencia, revisa por separado adjuntos, logs y metadatos. La inspección focalizada de fase 8 cubrió los canales y patrones registrados. La sanitización en otros canales quedó fuera de ese alcance.

Según el coordinador, se revisaron visualmente los reportes de simulación conforme, fallos intencionales y recuperación TLS. Por decisión del coordinador, se omitió la inspección visual adicional de los reportes de fase 8 prevista en 8.4.3. Se conserva `AUD-805-01` como limitación informativa no bloqueante.

**Información histórica faltante.** No se dispone de las matrices originales completas de 6.2 y 8.2 ni del manifiesto histórico completo de 6.9.4. Algunos comandos y datos de consola de las corridas tempranas, y su correspondencia exacta con una revisión Git, tampoco están acreditados en las fuentes disponibles. Los conteos y estados guardados permiten documentar esas corridas dentro de esos límites.

`AUD-903-01` conserva la ausencia de las matrices y el manifiesto originales como limitación histórica aceptada, informativa y no bloqueante.
