# Adaptación del laboratorio a Codex

## 1. Propósito y alcance de la adaptación

Este documento consolida la investigación de la actividad 5.1 y las decisiones aprobadas para trasladar a Codex el trabajo asistido originalmente planteado para Claude Code. El runtime del framework utilizará Python, pytest, HTTPX, Pydantic y Allure desde una terminal estándar. Codex y las integraciones de IA apoyan el desarrollo y la revisión.

La documentación oficial describe las capacidades del producto. La inspección local acredita versiones, archivos o interfaces presentes. Un comportamiento observado requiere una ejecución con evidencia. Las inferencias y propuestas quedan sujetas a validación. La clasificación «No verificada» expresa un límite de evidencia y deja abierta la compatibilidad.

## 2. Entorno tecnológico y versiones

La actividad 5.1 registró Windows 25H2, compilación 26200.9974, Windows PowerShell 5.1.26100.9818, Python 3.14.8 y Git 2.55.0.windows.4. La extensión `openai.chatgpt` de VS Code era 26.1120.50957 y su binario reportó `codex-cli 0.171.0-alpha.13.2`. En la Fase 3, el handshake por stdio identificó el servidor local como `codex_vscode/0.171.0-alpha.13.2`. En 5.1 el binario conservaba esa versión y `app-server --version` rechazó la opción. La versión del proceso servidor activo de 5.1 quedó sin verificar directamente.

## 3. Tabla de equivalencias entre Claude Code y Codex

| Funcionalidad de origen | Adaptación | Evidencia local y estado | Adopción |
|---|---|---|---|
| Instrucciones y contexto | `AGENTS.md` y `context/` | Verificada su consulta en las fases anteriores. | Mantener. |
| Skills | `.agents/skills/*/SKILL.md` | Parcialmente verificada. Catálogo local y recepción de selecciones explícitas. | Mantener. |
| Agentes personalizados | Perfiles TOML y delegación adaptada | Verificadas la sintaxis y la delegación adaptada. Selección nativa no verificada. | Mantener ambos artefactos y usar la delegación adaptada. |
| Comandos reutilizables | Procedimientos Markdown solicitados a Codex | Verificada la interpretación documental. | Mantener. |
| Hook posterior a la edición | Candidato `PostToolUse` de proyecto | Parcialmente verificada la compatibilidad por inspección. Ejecución en VS Code no verificada. | Aplazar. |
| Permisos y aprobaciones | Sandbox y política de la sesión padre | Parcialmente verificada mediante el perfil de sesión visible y escalaciones históricas. | Mantener las restricciones vigentes. |
| MCP | STDIO y Streamable HTTP | Verificada la interfaz CLI. Inventario efectivo no verificado. | No requerido para el laboratorio. |

## 4. Contexto y Skills

[AGENTS.md](../AGENTS.md) gobierna el alcance y las aprobaciones. Las [reglas de negocio](business-rules.md), los [estándares API](api-standards.md) y la [arquitectura](architecture.md) conservan los requisitos y decisiones.

Se mantienen [api-requirements-analyzer](../.agents/skills/api-requirements-analyzer/SKILL.md), [api-test-designer](../.agents/skills/api-test-designer/SKILL.md) y [pytest-framework-builder](../.agents/skills/pytest-framework-builder/SKILL.md). La Fase 2 observó las tres Skills habilitadas con alcance de repositorio mediante `skills/list` del servidor local por stdio. El turno de validación recibió tres bloques de selección explícita con sus instrucciones. Véase LIM-001.

## 5. Agentes especializados y delegación adaptada

Se mantienen [qa-architect](../.codex/agents/qa-architect.toml), [api-test-engineer](../.codex/agents/api-test-engineer.toml) y [qa-reviewer](../.codex/agents/qa-reviewer.toml). Sus TOML se validaron estructuralmente.

La delegación adaptada usa `spawn_agent` para crear un subagente real y le transfiere las instrucciones completas del rol como parte del encargo. `task_name` identifica la tarea. El coordinador conserva la respuesta original y la evidencia de creación y finalización. El texto transferido tiene la jerarquía del encargo. La selección nativa del TOML y la aplicación automática de `features` quedan sin verificar.

## 6. Workflows reutilizables

[analyze-api](../workflows/analyze-api.md) produce una especificación y una matriz trazables. [generate-tests](../workflows/generate-tests.md) requiere una matriz aprobada, autorización explícita de implementación y los contratos aplicables. Ambos son procedimientos declarativos Markdown que se consultan mediante una solicitud a Codex. La definición de la matriz y la autorización para implementar son decisiones independientes.

## 7. Hooks y propuesta de validación futura

El binario instalado contenía los identificadores `PostToolUse`, `PreToolUse`, `SessionStart`, `hooks.json`, `hook/started` y `hook/completed`. El paquete de la extensión contenía los dos identificadores de notificación. La inspección acredita su presencia. La ejecución real del hook en VS Code sigue pendiente. No se encontraron archivos `hooks.json` en las rutas de proyecto, usuario y sistema inspeccionadas en 5.1.

Si se autoriza un piloto cuando existan archivos Python, el candidato es un único `PostToolUse` de proyecto, con un matcher acotado como `^apply_patch$`. Debe comprobarse el nombre efectivo de la herramienta y el disparo real. El matcher filtra herramientas. El diagnóstico debe identificar por separado los archivos existentes `.py` modificados dentro de `framework/` o `tests/`.

El piloto requiere confianza del proyecto, revisión del hook y autorización específica para escribir en `.codex`. Debe comprobar en Windows el shell real, las rutas con espacios o acentos, el timeout acotado y la propagación del resultado y del error. Registra inicio, finalización, archivo objetivo y resultado real. Usa un caso positivo con sintaxis válida, uno negativo con error de compilación y un control que no coincida con el matcher. `PostToolUse` ocurre después de la edición y no la revierte automáticamente.

| Alternativa | Alcance y efecto |
|---|---|
| `python -m compileall -q framework tests` | Recorre los directorios y puede generar `.pyc` bajo `__pycache__`. En CPython 3.14.8, si un directorio falta puede aparecer `Can't list` y aun así obtenerse un código exitoso si no hubo otros errores. |
| `compile()` en memoria | Permite compilar únicamente los archivos aplicables sin importarlos ni generar bytecode en disco. Requiere identificar los archivos y comunicar diagnósticos y conteos. |

Para la Fase 6 se aprueba inicialmente una comprobación explícita en memoria sobre los archivos modificados aplicables. Debe diferenciar **sin archivos aplicables**, **compilación satisfactoria** y **error de compilación**. Esta comprobación no sustituye pytest ni valida la resolución de imports. Su implementación y el piloto permanecen pendientes.

## 8. Permisos, sandbox y políticas de aprobación

En 5.1, la sesión mostraba `workspace-write`, red restringida, rutas protegidas `.git`, `.agents`, `.codex` y `.aws`, y `auto_review` para revisar escalaciones. El revisor y el valor exacto de `approval_policy` son parámetros distintos. Las escrituras protegidas y accesos de red que requirieron escalación en fases anteriores recibieron autorización específica.

Las instrucciones de arquitecto y revisor limitan su actuación a lectura, análisis y auditoría. Sus perfiles solicitan `apps = false`, `plugins = false` y `request_permissions_tool = false`. Según la documentación, el sandbox y las aprobaciones se heredan de la sesión padre. Los perfiles no crean un sandbox individual. La delegación adaptada acredita el comportamiento observado y deja pendientes los permisos efectivos por subagente. Si una auditoría exige solo lectura técnica, evaluar una sesión padre con permisos compatibles bajo autorización separada.

## 9. MCP y decisión de adopción

La ayuda local de `codex mcp` mostró `list`, `get`, `add`, `remove`, `login` y `logout`. La ayuda de `add` mostró los modos de comando STDIO y URL Streamable HTTP. La inspección de 5.1 encontró que `.codex/config.toml` estaba ausente y que el archivo de usuario no contenía tablas MCP explícitas en el formato buscado. Las capas de plugins o de política administrada siguen fuera de esa inspección. Véase LIM-004.

La documentación admite configuración de usuario y de proyecto de confianza, controles por herramienta y referencias a OAuth o variables de entorno para credenciales. El laboratorio dispone de fuentes públicas, contexto local y HTTPX para cubrir sus objetivos. Se aprueba prescindir de servidores MCP.

## 10. Evidencias y resultados históricos

| Validación | Resultado preservado |
|---|---|
| Contexto | 10 de 10 respuestas satisfactorias, según la revisión aprobada. |
| Skills | SK-TC-001 a SK-TC-004 aprobadas. La comprobación de implementación confirmó el bloqueo esperado. |
| Agentes, selección nativa | AG-TC-001 a AG-TC-004 bloqueadas. AG-TC-005 aprobada por integridad. |
| Agentes, adaptación | Cinco de cinco comprobaciones AG-ALT-TC satisfactorias. Las tres llamadas a `spawn_agent` devolvieron identificadores de tarea y respuestas finales originales. |
| Workflows | WF-TC-001 a WF-TC-007 aprobadas en el alcance documental. WF-TC-006 acreditó delegación adaptada con respuesta final. |
| Actividad 5.1 | Investigación aprobada con las limitaciones identificadas. |

La matriz API-USR-001 sigue pendiente de aprobación para implementación. La generación real de código, la ejecución de pytest y la ejecución efectiva de hooks desde VS Code siguen sin evidencia de validación en estas fases.

## 11. Riesgos, limitaciones y oportunidades de mejora

| ID | Descripción y evidencia | Impacto | Estado y tratamiento |
|---|---|---|---|
| LIM-001 | Descubrimiento por `skills/list` y bloques de selección observados. Falta evidencia independiente de activación nativa de Skills. | La selección observada deja pendiente una comprobación independiente del cliente. | Abierta. Registrar evidencia de activación cuando el cliente la exponga. |
| LIM-002 | TOML válidos y delegación adaptada observada. La interfaz de `spawn_agent` carecía de un selector de perfiles y `config/read` no los enumeró. | Quedan sin acreditar la selección nativa y la aplicación de `features`. | Abierta. Mantener la adaptación y verificar la ruta nativa si llega a estar disponible. |
| LIM-003 | Se encontraron identificadores del protocolo en el binario y el paquete de VS Code. Falta una ejecución observada. | Cobertura y diagnóstico en la extensión inciertos. | Abierta. Realizar el piloto autorizado de la sección 7. |
| LIM-004 | `codex mcp list --json` falló al resolver `CODEX_HOME`. | El inventario efectivo de servidores queda sin confirmar. | Abierta. Consultar solo metadatos si surge una necesidad autorizada. |
| LIM-005 | Perfil de sesión visible y revisor `auto_review`. Sin lectura del valor exacto de `approval_policy` del servidor. | La configuración completa de aprobación queda parcialmente identificada. | Abierta. Verificar el valor con un mecanismo de solo lectura cuando esté disponible. |
| R-001 | Las instrucciones de los perfiles y Workflows limitan el encargo. El éxito de la delegación adaptada acredita el comportamiento observado. | Los límites declarativos no garantizan aislamiento técnico por subagente. | Abierto. Verificar los permisos efectivos en una futura auditoría autorizada y considerar una sesión padre de solo lectura si se requiere. |
| R-002 | El código de CPython 3.14.8 permite que `compileall` omita un directorio ausente sin marcar fallo por ese motivo. | Un resultado exitoso podría cubrir cero archivos. | Abierto. Resolver y contar archivos aplicables antes de compilar e informar los tres resultados de la sección 7. |

| Registro | Hallazgo o mejora | Estado |
|---|---|---|
| REV-001 | Riesgo alto de contrato de usuario incompleto. Faltan campos, tipos, nulabilidad, anidamiento y política de campos adicionales. | Pendiente de definición antes de la implementación afectada. |
| REV-002 | Mejora de trazabilidad de Allure mediante separación de corridas y vínculo entre corrida e ID del escenario. | Pendiente de Fase 6 y de evidencia en la auditoría posterior. |
| REV-003 | Independencia, sanitización y reporte requerían evidencia de un framework ejecutable. | No verificable en el diseño. Pendiente de ejecución autorizada. |
| OM-001 | Convenciones profesionales de código Python, con type hints, PEP 8, docstrings cuando aporten claridad y nombres descriptivos. | Incorporada documentalmente en la Skill de construcción. Verificación pendiente en Fase 6. |
| OM-002 | Priorización de escenarios según riesgo e impacto. | Incorporada documentalmente en la Skill de diseño. |
| OM-003 | Definición detallada de contratos de respuesta. | Pendiente de tratamiento en Fase 6. |
| OM-004 | Estandarización del formato de salida del análisis de requisitos. | Mejora futura. |
| OM-005 | Escala común de prioridad y riesgo. | Mejora futura. |
| OM-006 | Checklist de verificaciones técnicas del framework. | Pendiente de tratamiento en Fase 6. |
| OM-007 | Registro de decisiones arquitectónicas mediante ADR. | Mejora futura. |
| OM-008 | Seguimiento y revalidación de hallazgos de auditoría. | Pendiente de tratamiento en Fase 7. |
| OM-009 | Versionado e identificación de aprobaciones de matrices mediante versión, fecha y procedencia de la aprobación. | Mejora futura. |
| OM-010 | Clasificación de comprobaciones no verificables. Proviene de la auditoría documental de `generate-tests.md` en Fase 4. | Formalizada documentalmente. Pendiente de comprobar su aplicación en la auditoría de Fase 7. |
| OM-011 | Utilizar referencias reproducibles mediante versiones o commits específicos al consultar código fuente externo. Origen en la auditoría documental de la actividad 5.4. | Mejora futura. |
| OM-012 | Consolidar las evidencias históricas y su trazabilidad con casos de prueba, commits e informes de ejecución. Origen en la auditoría documental de la actividad 5.4. | Tratamiento previsto en Fase 9. |
| H-003 | Defecto documental de severidad baja por la pérdida de trazabilidad de las oportunidades agrupadas. Se recuperó el registro individual a partir de la información histórica autorizada. | Cerrado. Corrección y regresión documental aprobadas mediante revisión humana asistida e inspección independiente de ambas versiones y sus hashes SHA-256. |

### Estados de evaluación para OM-010

| Estado | Criterio |
|---|---|
| Aprobada | La comprobación se realizó y la evidencia satisface el criterio esperado. |
| Fallida | La comprobación se realizó y la evidencia contradice el criterio esperado. |
| Bloqueada | Una dependencia, permiso o entrada faltante impide completar la comprobación. |
| No ejecutada | La comprobación es aplicable y no se realizó en el alcance evaluado. |
| No verificable | Los mecanismos o las evidencias disponibles son insuficientes para confirmar el resultado o la capacidad. |
| No aplica | La comprobación queda fuera de la condición o del objeto evaluado, con justificación explícita. |

Estos estados son dictámenes de auditoría. Si se ejecuta pytest, conserva por separado su salida, código de retorno y resultados nativos, incluidos `passed`, `failed`, `skipped` o `error` cuando aparezcan. Fundamenta cualquier dictamen con la evidencia. Un caso omitido por pytest requiere revisar el motivo antes de asignar un estado de auditoría.

## 12. Decisiones técnicas aprobadas

| Área | Decisión |
|---|---|
| Contexto e instrucciones | Mantener AGENTS.md y los documentos de contexto. |
| Skills y agentes | Mantener las tres Skills, los tres perfiles TOML y la delegación adaptada con `spawn_agent`. |
| Workflows | Mantener los dos procedimientos Markdown e invocarlos mediante solicitudes que indiquen el archivo y sus entradas. |
| Hooks | Aplazar la configuración efectiva hasta disponer de archivos Python y autorización de una prueba controlada. La compatibilidad de ejecución queda abierta. |
| Configuración y seguridad | Mantener las restricciones vigentes. Prescindir de `.codex/config.toml` y aplazar `.codex/hooks.json`. |
| MCP y ejecución | Prescindir de servidores MCP para el laboratorio. Mantener la ejecución y el reporting independientes de Codex y la IA. |

## 13. Referencias oficiales

Fuentes consultadas en la actividad 5.1 el **27 de noviembre de 2026** (America/Bogota). Las referencias de producto describen la capacidad publicada. La compatibilidad de la versión instalada se evalúa con las evidencias locales de este documento.

| Fuente | Afirmaciones respaldadas |
|---|---|
| [Hooks en Codex](https://learn.chatgpt.com/docs/hooks) | Eventos, matchers, cobertura, formatos, confianza, comando de Windows y comportamiento de `PostToolUse`. |
| [Configuración de Codex](https://learn.chatgpt.com/docs/config-file/config-basic) | Capas de configuración, precedencia y configuración de proyectos confiables. |
| [Aprobaciones y seguridad de agentes](https://learn.chatgpt.com/docs/agent-approvals-security) | Sandbox, rutas protegidas y mecanismos de aprobación. |
| [Subagentes de Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Perfiles TOML, funcionalidades admitidas y herencia de permisos. |
| [MCP en Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) | Administración, transportes, credenciales y controles por herramienta. |
| [Ejecutor de hooks de Codex](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/engine/command_runner.rs) | Shell, entrada, captura de salida y códigos. La rama pública consultada no acredita el comportamiento de la compilación instalada. |
| [Documentación de compileall](https://docs.python.org/3.14/library/compileall.html) y [fuente de CPython 3.14.8](https://raw.githubusercontent.com/python/cpython/v3.14.8/Lib/compileall.py) | Generación de bytecode, recorrido y tratamiento de directorios ausentes. |
| [Función compile()](https://docs.python.org/3.14/builtins/functions.html#compile) | Compilación de código fuente en memoria y diagnóstico de errores. |

## 14. Adenda de fase 9.5 · Estado tras el cierre de fase 8

Esta adenda registra lo observado desde la construcción de fase 6 hasta el cierre de fase 8 y su consolidación documental en fase 9. Las secciones 1 a 13 conservan las decisiones y el estado de la investigación al cierre de fase 5. Las aprobaciones históricas se atribuyen al coordinador. Los resultados y riesgos se detallan en el [catálogo de evidencias](../docs/evidence.md) y la [auditoría de calidad](../docs/quality-audit.md).

### 14.1 Capacidades adaptadas en uso

| Capacidad | Aplicación observada y alcance |
|---|---|
| Instrucciones y contexto | [AGENTS.md](../AGENTS.md) y los documentos de contexto guiaron la definición del alcance, los contratos, la arquitectura y la aprobación por actividad. |
| Skills | Se seleccionaron explícitamente `api-requirements-analyzer`, `api-test-designer` y `pytest-framework-builder` para especificar, diseñar e implementar. La activación nativa independiente quedó sin acreditar. |
| Perfiles y agentes | Las instrucciones de los perfiles `qa-architect`, `api-test-engineer` y `qa-reviewer` se incorporaron a encargos de subagentes reales mediante delegación adaptada. Arquitectura y revisión trabajaron con encargos de solo lectura, e implementación con rutas autorizadas. La selección nativa del TOML, sus `features` y el aislamiento técnico por agente siguen sin verificarse. |
| Workflows | [analyze-api](../workflows/analyze-api.md) condujo la especificación y la matriz. [generate-tests](../workflows/generate-tests.md) partió de la matriz aprobada y condujo implementación, comprobaciones autorizadas y revisión independiente. |
| Hooks y validación | El piloto produjo evidencia parcial de configuración y confianza. La comprobación de sintaxis se conserva como invocación manual. |
| MCP y permisos | MCP quedó fuera del runtime del laboratorio. El inventario efectivo de servidores y el valor exacto de `approval_policy` siguen sin confirmarse. |

En fase 6 el ecosistema apoyó las matrices y contratos, la construcción de la suite inicial y la revisión de sus controles técnicos. En fase 8 se aplicó al reto de `RF-04`: análisis y matriz, aprobación humana, implementación parametrizada de `API-PST-002` en dos rutas y revisión del reto y su regresión. El detalle de aprobación de las matrices y de las corridas simuladas y externas queda en el [catálogo de evidencias](../docs/evidence.md).

### 14.2 Piloto de Hooks y validador manual

En 7.4 la TUI del CLI reconoció `.codex/hooks.json` con el evento `PostToolUse`, matcher `^apply_patch$` y un comando síncrono con timeout de 10 segundos. El coordinador concedió confianza individual a la entrada. Las ediciones sintéticas en VS Code y en el intento desde CLI carecieron de disparo automático acreditado y no entregaron el marcador `hook-contract-probe-741` a las sesiones. El resultado conserva evidencia parcial y no establece una incompatibilidad.

El coordinador confirmó la deshabilitación individual en la TUI. La configuración y los archivos temporales del piloto se retiraron. La interfaz observada ofrecía habilitar y deshabilitar. La confianza individual quedó sin revocar. `PROBE-748` se aprobó con la salvedad de que el manifiesto histórico completo no estaba disponible. `7.4.C.2` quedó sin ejecutar.

El [validador manual de sintaxis](../.codex/check_python_syntax.py) recibe por stdin un objeto JSON con `paths`, una lista de rutas candidatas. Selecciona archivos Python regulares dentro de `framework/` o `tests/`, comprueba la ruta resuelta, deduplica y compila en memoria sin importar los módulos ni generar bytecode. Devuelve JSON con estado, conteos y diagnósticos acotados.

| Resultado | Estado y código |
|---|---|
| Candidatos compilados sin error | `ok`, `0`. |
| Sin candidatos aplicables | `not_applicable`, `0`. El estado y el conteo distinguen esta salida de una compilación satisfactoria. |
| Errores de inspección, lectura o sintaxis | `errors`, `1`. |
| Entrada incompleta o inválida | `incomplete_input` o `invalid_input`, `2`. |

En `IMP-805` se invocó manualmente con la suite de publicaciones. Compiló un archivo, devolvió `ok` y código `0`, con cero errores. Este mecanismo mitiga `R-002`. Su alcance es la sintaxis de los candidatos explícitos. La importación, las fixtures y el comportamiento HTTP se verifican por separado.

### 14.3 Limitaciones y riesgos vigentes

| ID | Estado actualizado |
|---|---|
| LIM-001 | Abierta. Descubrimiento y selección explícita de Skills observados. Activación nativa independiente sin acreditar. |
| LIM-002 | Abierta. Perfiles TOML y delegación adaptada observados. Selección nativa y aplicación efectiva de `features` sin acreditar. |
| LIM-003 | Parcial aceptada. Reconocimiento y confianza en CLI observados. Disparo automático sin acreditar y piloto deshabilitado y retirado. |
| LIM-004 | Abierta. Interfaz MCP identificada. Inventario efectivo sin confirmar. |
| LIM-005 | Abierta. Sandbox y revisión automática observados. Valor exacto de `approval_policy` sin confirmar. |
| R-001 | Abierto. Los límites de cada encargo son declarativos. El aislamiento técnico por agente y sus permisos efectivos siguen sin verificarse. |
| R-002 | Mitigado. El validador manual separa ausencia de candidatos, compilación satisfactoria y errores. |

### 14.4 Reconciliación de revisiones y mejoras

| ID | Estado al cierre de esta adenda |
|---|---|
| REV-001 | Tratado. Los contratos se definieron y aprobaron en 6.2. Las decisiones CT se consolidaron en el catálogo de evidencias. |
| REV-002 | Conforme en el alcance observado. Las corridas conservadas están separadas y asociadas a IDs de escenario. |
| REV-003 | Conforme en el alcance observado. Hay evidencia de ejecución independiente, reporting y sanitización focalizada. Se conserva el residual de excepciones y canales de terceros. |
| OM-001 | Aplicada en fase 6. Las convenciones de código se conservaron en la construcción del framework. |
| OM-002 | Aplicada al diseño. La priorización se incorporó a las matrices aprobadas. |
| OM-003 | Tratada en 6.2 con los contratos aprobados. |
| OM-004 | Mejora futura. Estandarizar el formato de salida del análisis de requisitos. |
| OM-005 | Mejora futura. Definir una escala común de prioridad y riesgo. |
| OM-006 | Aplicada en fase 6. Se realizaron los controles técnicos autorizados del framework. |
| OM-007 | Mejora futura. Registrar decisiones arquitectónicas mediante ADR. |
| OM-008 | Aplicada en fase 7. Se registraron hallazgos, correcciones y revalidación. |
| OM-009 | Mejora futura. Versionar las matrices y registrar fecha y procedencia de su aprobación. |
| OM-010 | Aplicada en las auditorías. Se distinguieron comprobaciones aprobadas, parciales, no ejecutadas y no verificables con sus límites. |
| OM-011 | Mejora futura. Fijar versiones o commits en referencias a código fuente externo. |
| OM-012 | Tratada en 9.3 y 9.4. Se consolidaron evidencias y dictámenes con fuentes disponibles. Las matrices originales completas y el manifiesto histórico faltante conservan sus salvedades. |
| H-003 | Cerrado. Se conserva la corrección documental aprobada al cierre de fase 5. |

### 14.5 Aprobaciones, seguridad y ejecución independiente

La aprobación de una matriz, la autorización para implementar y la autorización para ejecutar, publicar o escribir en rutas protegidas se registraron por separado. Los encargos de revisión mantuvieron su alcance de solo lectura. Se conservaron el sandbox y los límites de aprobación, la verificación TLS y la exclusión de configuraciones locales y evidencias generadas del control de versiones. El alcance de sanitización y los riesgos residuales se conservan en la [auditoría de calidad](../docs/quality-audit.md).

Pytest, HTTPX y Allure funcionan desde una terminal estándar con sus dependencias y la configuración documentada. El runtime del laboratorio es independiente de Codex, Skills, agentes, Hooks y MCP. El [README](../README.md) reúne el procedimiento operativo.
