# generate-tests

## Propósito y uso

Convierte escenarios aprobados en componentes y pruebas automatizadas según la arquitectura vigente. Úsalo cuando la persona responsable haya aprobado los casos y autorizado la fase y el alcance de implementación.

Ejemplo de solicitud a Codex: «Sigue `workflows/generate-tests.md` en la fase de implementación autorizada. Usa la matriz que aprobé en la conversación, limita el código a los IDs y archivos indicados y ejecuta únicamente las comprobaciones que autoricé».

## Entradas y precondiciones

- **Obligatorias.** Matriz aprobada con los doce campos de [analyze-api](analyze-api.md#salida-y-aceptación), IDs autorizados, autorización explícita de fase y alcance de código, criterios de aceptación, contratos aplicables, arquitectura aprobada y estado del repositorio.
- **Cuando corresponda.** Ambiente de ejecución y autorización explícita para cada conjunto de comprobaciones. Puedes recibir también evidencia previa y restricciones específicas de configuración o datos.
- **Precondiciones.** Consulta [AGENTS.md](../AGENTS.md), [reglas de negocio](../context/business-rules.md), [estándares de pruebas API](../context/api-standards.md) y [arquitectura](../context/architecture.md). Identifica en la conversación o en un documento existente la matriz aprobada y los IDs cubiertos por la aprobación. Una matriz producida por `analyze-api` requiere aprobación humana y autorización de implementación antes de generar código.

## Secuencia y dependencias

1. Valida la matriz, la fase, los IDs y las autorizaciones antes de generar o modificar código. Comprueba que cada escenario autorizado tenga criterios, datos y contratos suficientes. Si falta un insumo, indica el ID afectado, la información o decisión requerida y su impacto. Detén la implementación afectada hasta resolver el bloqueo.
2. Inspecciona los componentes existentes y aplica [pytest-framework-builder](../.agents/skills/pytest-framework-builder/SKILL.md). Identifica archivos autorizados y puntos de reutilización. Si hace falta una decisión arquitectónica, consulta o delega al [qa-architect](../.codex/agents/qa-architect.toml), presenta su propuesta y espera la aprobación humana antes de aplicar el cambio afectado.
3. Delega al [api-test-engineer](../.codex/agents/api-test-engineer.toml) tras resolver las dependencias anteriores. Incluye la matriz aprobada, el subconjunto de IDs, los contratos, las decisiones y los límites de archivos y ejecución. El ingeniero reutiliza componentes y edita exclusivamente los archivos autorizados.
4. Una vez disponibles los cambios, ejecuta las comprobaciones expresamente autorizadas. Registra comandos, resultados reales, errores y evidencias disponibles. Clasifica las comprobaciones como **no ejecutadas**, **aprobadas**, **fallidas** o **bloqueadas**. Reserva «aprobada» para una comprobación realmente ejecutada con resultado satisfactorio.
5. Solicita al [qa-reviewer](../.codex/agents/qa-reviewer.toml) una auditoría de solo lectura. Transfiere la matriz, el diff, los resultados y las limitaciones. Conserva sus hallazgos originales y consolida el dictamen para revisión humana.

## Coordinación multiagente

Aplica la delegación adaptada validada en la Fase 3. Lee el perfil TOML correspondiente y transfiere sus instrucciones completas al encargo de un subagente real mediante `spawn_agent`, cuando esté disponible. Usa el nombre de la tarea para identificar el rol. Conserva los resultados originales y la evidencia de creación y finalización disponible. Transfiere las salidas entre agentes cuando una actividad dependa de ellas y atribuye las conclusiones del coordinador por separado.

Esta delegación usa el TOML como fuente de instrucciones del encargo. La selección nativa del perfil y la aplicación efectiva de sus `features` siguen sin verificarse. Si la delegación requerida está indisponible, informa de la limitación y solicita autorización antes de usar una alternativa.

## Salida y aceptación

Entrega el resumen de implementación, escenarios cubiertos, archivos creados o modificados, decisiones técnicas, comandos, resultados reales, evidencias, hallazgos de auditoría, errores, limitaciones, pendientes y recomendación de aceptación o rechazo. El resultado es apto para revisión cuando los cambios se corresponden con los IDs y archivos autorizados, la evidencia respalda cada resultado declarado y el informe identifica los bloqueos y hallazgos abiertos. La decisión de aceptación corresponde a la persona responsable.

## Restricciones

Mantén los controles de [AGENTS.md](../AGENTS.md). Los commits, las correcciones adicionales y las ampliaciones de alcance requieren autorización. El informe de auditoría se entrega para decisión humana antes de aplicar correcciones.
