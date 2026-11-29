# Reflexión académica del laboratorio

*Borrador sujeto a aprobación humana. La reflexión adopta la perspectiva profesional de QA Automatización y se apoya en las decisiones y evidencias del laboratorio.*

## 1. ¿Qué información debe vivir en CLAUDE.md y cuál conviene mantener en documentos separados?

En un proyecto que usa Claude Code, pondría en `CLAUDE.md` las instrucciones estables necesarias para trabajar en el repositorio. Incluiría el propósito, las convenciones, los límites de edición y ejecución, las acciones que requieren aprobación y los enlaces a las fuentes autorizadas. En este laboratorio, `AGENTS.md` cumplió esa función para Codex.

Los criterios que se revisan y aprueban por separado conviene mantenerlos en documentos propios. Por ejemplo, `RF-04` y el alcance de `GET /posts/2` pertenecen a las reglas de negocio. La separación entre transporte, contratos y fixtures se explica en arquitectura, y los criterios de validación y sanitización viven en los estándares. Los resultados de las corridas van en el catálogo de evidencias, que permite actualizarlos sin cambiar las instrucciones del agente. Esa separación facilita identificar qué fuente autoriza una nueva aserción y qué fuente demuestra que se ejecutó. [Instrucciones del proyecto](../AGENTS.md) · [Reglas de negocio](../context/business-rules.md) · [Arquitectura](../context/architecture.md) · [Estándares](../context/api-standards.md) · [Evidencias](evidence.md)

## 2. ¿Cuándo conviene crear una Skill y cuándo un Subagent?

Crearía una **Skill** cuando la tarea tenga entradas, pasos y una salida que convenga aplicar de forma repetible. Aquí, `api-requirements-analyzer` convierte requisitos en una especificación trazable, `api-test-designer` transforma la especificación en una matriz y `pytest-framework-builder` implementa escenarios aprobados. Los workflows `analyze-api` y `generate-tests` encadenan esas responsabilidades y mantienen la aprobación de la matriz como paso previo a la implementación.

Usaría un **Subagent** cuando el trabajo requiera un encargo con alcance propio o una revisión independiente. En el reto, `qa-architect` evaluó la reutilización en solo lectura, `api-test-engineer` implementó el cambio en las dos rutas autorizadas y `qa-reviewer` contrastó el diff y las evidencias. En Codex se observó la selección explícita de las Skills y la delegación adaptada a subagentes reales siguiendo los perfiles. La activación nativa de Skills, la selección y aplicación nativas de perfiles y el aislamiento técnico por agente quedaron sin acreditar. [analyze-api](../workflows/analyze-api.md) · [generate-tests](../workflows/generate-tests.md) · [Adaptación a Codex](../context/codex-adaptation.md)

## 3. ¿Qué tareas deben requerir aprobación humana?

Requeriría aprobación para fijar criterios de aceptación, autorizar cambios de código, ejecutar contra un servicio externo, cambiar la fuente de confianza TLS, activar un Hook y publicar cambios. Cada decisión controla un efecto distinto. Aprobar `HTTP 200`, el contrato `Post` y el ID `2` para `API-PST-002` fija qué comprobar. Autorizar la implementación delimita qué archivos se pueden editar. Autorizar por separado la simulación y la corrida externa permite revisar el código y su comportamiento local antes de acceder a la red.

En la recuperación TLS se autorizó el uso temporal de la confianza del sistema y se conservaron las comprobaciones de certificado y hostname. El piloto de Hooks recibió confianza individual en la TUI, pero el disparo automático quedó sin acreditar. El coordinador confirmó la deshabilitación y se retiraron los archivos temporales. Para publicar el reto, la autorización especificó las dos rutas, el mensaje y el remoto. Estos controles permiten revisar el riesgo y la evidencia antes de avanzar al siguiente paso. [Auditoría](quality-audit.md) · [Adaptación a Codex](../context/codex-adaptation.md)

## 4. ¿Cómo comprobarías que Claude realmente ejecutó las pruebas?

Contrastaría la ejecución con tres fuentes. Primero, el comando, la revisión o estado del árbol, los node IDs recolectados y el código de salida de Pytest. Segundo, la modalidad de transporte y los logs que permitan distinguir una respuesta HTTP de un fallo de conexión. Tercero, los JSON originales de Allure, vinculados por corrida con los IDs, estados, fixtures y adjuntos. Aplicaría el mismo criterio a Claude Code y a Codex. Un HTML generado acredita que Allure procesó resultados. El resultado de Pytest se comprueba en su salida y su código de retorno.

El laboratorio muestra por qué importan esas distinciones. Los fallos de ID inducidos con `MockTransport` comprobaron que las aserciones detectaban discrepancias. La primera corrida externa quedó bloqueada por TLS. Pytest registró tres fallos y Allure tres casos `broken`, antes de la recuperación autorizada. En fase 8, la simulación verificó los escenarios con red bloqueada. Las corridas externas posteriores registraron `1 passed in 0.59s` para el reto y `4 passed in 1.40s` para la regresión, ambas con código `0`. Los inventarios ayudan a verificar que los artefactos conservan sus bytes. La atribución de una prueba a una revisión concreta requiere el registro de esa corrida. [Catálogo e integridad de evidencias](evidence.md)

## 5. ¿Qué cambiarías para reutilizar el proyecto en otro equipo o producto?

Conservaría el cliente HTTP, la configuración validada, el ciclo de vida de las fixtures y las aserciones comunes. Adaptaría los modelos, los datos y los escenarios al contrato aprobado del producto nuevo. El reto demuestra el valor de esta separación. Añadir `GET /posts/2` solo requirió un registro de datos y un parámetro adicional que reutilizó el modelo `Post` y la prueba existente. Para una API con autenticación o estados persistentes, definiría previamente cómo inyectar secretos, aislar datos y limpiar recursos de prueba. [Arquitectura](../context/architecture.md) · [Evidencias del reto](evidence.md)

Para un equipo, propondría una pipeline de CI/CD que ejecute primero las pruebas deterministas con red bloqueada y reserve las externas para un ambiente autorizado. Registraría la revisión, los node IDs, las versiones directas y transitivas, el código de salida y los hashes por corrida. Fijaría un entorno de referencia y verificaría la instalación limpia para abordar la limitación de reproducibilidad. También revisaría excepciones propagadas, adjuntos y otros canales antes de distribuir evidencia, con acceso y retención acordes con el producto. La pipeline podría ejecutar Pytest y Allure desde terminal con independencia de la IA, los Hooks y MCP. [Guía de ejecución](../README.md) · [Riesgos y mejoras futuras](quality-audit.md)

## Conclusión

El laboratorio muestra que la IA puede ayudar a formalizar requisitos, implementar un cambio pequeño y revisar su trazabilidad. La confianza en el resultado proviene de aprobaciones explícitas, pruebas con modalidades identificadas y artefactos vinculados a cada corrida. Los compromisos principales fueron reutilizar componentes sin ocultar las expectativas por escenario, conservar TLS activo durante la recuperación y declarar los límites de reproducibilidad, sanitización y capacidades de automatización. Ese equilibrio deja un framework verificable desde terminal y una base concreta para futuras mejoras.
