# analyze-api

## Propósito y uso

Convierte una solicitud de análisis de un endpoint REST en una especificación funcional y una matriz de pruebas trazable. Úsalo cuando se necesite definir o revisar requisitos y escenarios antes de decidir su implementación.

Ejemplo de solicitud a Codex: «Sigue `workflows/analyze-api.md` para analizar `GET /users/1` (`API-USR-001`) dentro del alcance documental autorizado. Usa las reglas de negocio y los estándares del repositorio y presenta la matriz para mi revisión».

## Entradas y precondiciones

- **Obligatorias.** Método HTTP, endpoint, fase y alcance autorizados, fuentes aplicables y restricciones vigentes. Incluye los identificadores de requisitos y escenarios cuando estén disponibles.
- **Opcionales.** Especificaciones de contrato, ejemplos identificados como tales, evidencia previa y decisiones técnicas relevantes.
- **Precondiciones.** La fase debe permitir el análisis del endpoint y debe existir una fuente que permita delimitarlo. Consulta [AGENTS.md](../AGENTS.md), [reglas de negocio](../context/business-rules.md), [estándares de pruebas API](../context/api-standards.md) y [arquitectura](../context/architecture.md).

## Secuencia y dependencias

1. Valida las entradas, la fase y el alcance con los documentos de contexto. Si falta una entrada que impida identificar la operación, la fuente o el alcance autorizado, informa del bloqueo y pide la precisión necesaria antes de diseñar el caso afectado.
2. Aplica [api-requirements-analyzer](../.agents/skills/api-requirements-analyzer/SKILL.md) para identificar requisitos, parámetros, reglas, estados HTTP, contratos, riesgos y datos faltantes. Conserva los IDs existentes y registra la fuente de cada expectativa. Separa lo confirmado, los supuestos y los pendientes.
3. Usa la especificación del paso anterior como entrada de [api-test-designer](../.agents/skills/api-test-designer/SKILL.md). Diseña y prioriza los casos manteniendo su independencia. Registra los adicionales como propuestas fuera del alcance. Si falta una expectativa verificable, marca el caso como pendiente e indica la pregunta concreta y su impacto.
4. Si aparece una decisión arquitectónica relevante, consulta el perfil [qa-architect](../.codex/agents/qa-architect.toml). Cuando se requiera su propuesta, delega conforme al [mecanismo de coordinación multiagente](generate-tests.md#coordinación-multiagente) y espera su respuesta antes de consolidar la decisión afectada. Presenta las decisiones nuevas como propuestas para aprobación humana.
5. Consolida la especificación, la matriz y las preguntas abiertas. Presenta la matriz para revisión humana con su estado de aprobación y los IDs afectados.

## Salida y aceptación

Entrega el resumen del alcance, la especificación funcional, la matriz, las fuentes consultadas, los riesgos, las prioridades, la información pendiente, las propuestas fuera de alcance y el estado de aprobación. Conserva los doce campos de la matriz:

| ID del escenario | Requisito asociado | Nombre del escenario | Endpoint y método HTTP | Tipo de prueba | Precondiciones | Datos de entrada | Resultado esperado | Validaciones | Prioridad | Riesgo | Estado de definición |
|---|---|---|---|---|---|---|---|---|---|---|---|

La salida es apta para revisión cuando los IDs y las expectativas son trazables, la matriz usa los doce campos y cada pendiente identifica qué falta y qué impide. El estado de definición de un caso y su aprobación para implementación se registran por separado. Tras aprobación explícita, la persona responsable puede compartir la matriz en la conversación o señalar su ubicación en un documento existente para [generate-tests](generate-tests.md).

## Restricciones

El flujo termina en la revisión humana. La generación o modificación de código corresponde a un encargo de implementación autorizado. La ejecución de pruebas y las peticiones externas requieren autorización independiente y explícita.
