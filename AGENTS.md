# Instrucciones del proyecto

`ai-api-testing-framework` es el laboratorio de QA Automatización para diseñar, ejecutar y reportar pruebas REST contra JSONPlaceholder. El stack aprobado es Python 3.14.8, Pytest, HTTPX, Pydantic y Allure Reports mediante `allure-pytest` y el generador HTML de Allure.

## Trabajo con Codex

1. Consulta los documentos de contexto y el estado real del repositorio. Confirma el alcance de la fase autorizada antes de editar, instalar, ejecutar pruebas o realizar acciones externas.
2. Limita los cambios a los entregables autorizados. Registra las decisiones y los supuestos en el documento correspondiente. Solicita aprobación antes de ampliar el alcance.
3. Al cerrar cada fase, presenta los archivos, las comprobaciones realizadas y los pendientes. Espera aprobación humana explícita antes de avanzar. Ejecuta commits únicamente con autorización.
4. Está prohibido inventar resultados, reportes, revisiones o evidencias. Indica qué se comprobó realmente y qué queda pendiente.

## Convenciones y calidad

- Escribe la documentación en español. Conserva en inglés los nombres técnicos y utiliza `snake_case` en módulos, funciones y pruebas Python.
- Separa configuración, transporte, contratos, aserciones, datos y escenarios. Reutiliza componentes existentes y añade abstracciones cuando resuelvan una necesidad concreta.
- Mantén pruebas independientes, expectativas trazables y mensajes de fallo diagnósticos. Usa `requirements.txt` para las dependencias y `pytest.ini` para Pytest.
- Mantén la ejecución de Pytest y la generación de reportes disponibles desde una terminal estándar, con independencia de Codex, Skills, agentes, hooks y MCP.

## Seguridad

Respeta el sandbox y la política de aprobación. Mantén intactas las restricciones globales de Codex. Si una ruta está protegida, solicita autorización específica o documenta el procedimiento manual. Excluye secretos de Git, registros, reportes y contexto compartido con agentes.

## Referencias

- [Reglas de negocio](context/business-rules.md) define el alcance y los criterios de aceptación.
- [Estándares de pruebas API](context/api-standards.md) define la validación y el manejo de evidencia.
- [Arquitectura](context/architecture.md) describe los componentes, sus relaciones y las decisiones técnicas.

## Workflows reutilizables

Estos procedimientos declarativos en Markdown se consultan mediante una solicitud a Codex que indique el archivo y aporte las entradas del encargo.

- Consulta [analyze-api](workflows/analyze-api.md) para analizar un endpoint y preparar una especificación y una matriz de pruebas para revisión humana.
- Consulta [generate-tests](workflows/generate-tests.md) cuando la matriz esté aprobada y exista autorización explícita de fase y alcance de implementación.
