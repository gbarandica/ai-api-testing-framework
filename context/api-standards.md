# Estándares de pruebas API

## Validación REST y contratos

Identifica cada escenario mediante la matriz de [reglas de negocio](business-rules.md). Prepara los datos, ejecuta la petición y comprueba primero el estado HTTP exacto. Cuando el caso exige JSON, verifica el tipo de contenido, interpreta el cuerpo y aplica el modelo Pydantic correspondiente. Comprueba en la prueba los valores propios del escenario, como el ID solicitado.

Define en los modelos los campos, tipos y estructuras acordados. Usa validación estricta donde la coerción pueda ocultar una desviación. Documenta la política sobre campos adicionales y nulabilidad cuando se confirme. Conserva el detalle de los errores de validación en el diagnóstico.

Para respuestas negativas, comprueba el código esperado y aplica las validaciones de cuerpo respaldadas por el contrato. Conserva la respuesta HTTP en el cliente para permitir la comprobación del 404 esperado. Distingue tres tipos de fallo en los diagnósticos: error de transporte, estado HTTP inesperado e incumplimiento de contrato.

## HTTPX, Pytest y datos

- Usa un cliente síncrono de HTTPX con URL base y timeout explícitos, resueltos por ambiente. La fixture gestiona su ciclo de vida y cierre. Mantén activa la verificación TLS y evita reintentos automáticos que oculten fallos.
- Incluye método, ruta y tipo de fallo en los diagnósticos de transporte cuando estén disponibles. Un timeout o un fallo de conexión se informa como error de transporte.
- Organiza las suites por recurso. Cada escenario debe poder ejecutarse de forma aislada. Usa fixtures para la configuración, el cliente y los datos. Parametriza cuando exista comportamiento compartido y conserva IDs legibles para cada caso.
- Mantén entradas y expectativas mínimas por recurso en `tests/data/`. Evita copiar respuestas completas si bastan el ID y el estado esperado. La estructura JSON se valida mediante los modelos.
- Reutiliza aserciones de estado, tipo de contenido y contrato. Mantén visibles las expectativas de cada escenario y configura Pytest en `pytest.ini`.

## Logging, reporting y seguridad

- Usa `logging` estándar de Python. Configura formato y nivel en `pytest.ini`. Registra método, ruta, estado y duración cuando estén disponibles.
- Excluye credenciales, cabeceras sensibles y cuerpos completos del registro habitual. Limita los adjuntos a datos pertinentes y sanitizados. Mantén el `.env` local fuera de Git y usa valores de ejemplo sin secretos en `.env.example`.
- Genera los datos de ejecución mediante `allure-pytest` y el HTML mediante el generador de Allure. Separa los resultados por corrida y vincula la evidencia con el escenario y la ejecución. Registra los fallos observados y las comprobaciones pendientes.
