# ai-api-testing-framework

Laboratorio de QA Automation para diseñar, ejecutar y reportar pruebas REST contra JSONPlaceholder. Cubre cuatro consultas `GET` de usuarios y publicaciones. Pytest y Allure se ejecutan desde PowerShell con las herramientas del entorno. Codex apoya el análisis, la implementación y la revisión.

## Framework y arquitectura

- **Configuración validada.** `Settings` centraliza la URL base, el timeout y la fuente de confianza TLS.
- **Ejecución aislada.** Pytest carga los datos JSON por ID de escenario. Cada caso recibe un cliente HTTPX síncrono que la fixture cierra al terminar.
- **Validación de respuestas.** Las pruebas distinguen fallos de transporte, estados HTTP inesperados e incumplimientos del contrato. Los casos positivos validan modelos Pydantic estrictos y comparan el ID como valor escalar.
- **Diagnóstico y evidencias.** El cliente registra método, ruta, duración y estado o clase de error. `allure-pytest` recoge resultados y Allure CLI genera el reporte HTML.

| Ruta | Responsabilidad |
|---|---|
| `framework/config.py` y `framework/api_client.py` | Configuración y transporte HTTP. |
| `framework/models/` y `framework/assertions.py` | Contratos y validaciones reutilizables. |
| `tests/conftest.py` y `tests/data/` | Fixtures y datos por escenario. |
| `tests/users/` y `tests/posts/` | Suites funcionales por recurso. |
| `requirements.txt`, `pytest.ini` y `.env.example` | Dependencias directas, configuración de Pytest y ejemplo de configuración local. |
| `context/`, `workflows/`, `.agents/skills/` y `.codex/` | Contexto, workflows, Skills, perfiles de agentes y validador manual de sintaxis. |

Pytest selecciona un nodo y resuelve sus fixtures. La prueba toma los datos del caso, llama a `ApiClient.get` y comprueba el estado HTTP, el media type y el JSON. Después valida el contrato y el ID cuando corresponden. Con Allure habilitado, el plugin conserva los resultados de la corrida y el CLI los convierte en un reporte. [Arquitectura](context/architecture.md) · [Estándares de pruebas API](context/api-standards.md)

## Escenarios automatizados

| ID | Solicitud | HTTP esperado | Validación del cuerpo |
|---|---|---:|---|
| `API-USR-001` | `GET /users/1` | 200 | `application/json`, JSON válido conforme a `User` e ID `1`. |
| `API-USR-002` | `GET /users/999` | 404 | `application/json` y objeto JSON válido. |
| `API-PST-001` | `GET /posts/1` | 200 | `application/json`, JSON válido conforme a `Post` e ID `1`. |
| `API-PST-002` | `GET /posts/2` | 200 | `application/json`, JSON válido conforme a `Post` e ID `2`. Reto de `RF-04`. |

La tabla describe las comprobaciones de la suite vigente. Para `API-USR-002`, `CT-008` aprobó comprobar que el cuerpo sea un objeto JSON válido, sin exigir una estructura exacta ni que el objeto esté vacío.

En la fase 8, el reto individual contra JSONPlaceholder registró `1 passed in 0.59s` y la regresión completa registró `4 passed in 1.40s`. Ambas corridas de Pytest terminaron con código `0`. Son resultados históricos. Una ejecución futura depende de la disponibilidad, el contrato y el entorno de red del servicio. [Reglas de negocio](context/business-rules.md)

## Entorno de referencia e instalación

La ejecución se verificó en **Windows con PowerShell**. Se usaron **Python 3.14.8**, **Node.js 24.21.0**, **npm 11.19.0** y **Allure CLI 3.33.0**. Las dependencias directas de Python verificadas son Pytest `9.2.0`, HTTPX `0.29.0`, Pydantic `2.14.4`, `allure-pytest` `2.16.2` y `python-dotenv` `1.2.4`.

Necesitas Git para clonar, Python 3.14.8 para las pruebas y acceso HTTPS al servicio para una corrida externa. Node.js y npm se usan para instalar y ejecutar el generador de reportes. La compatibilidad con otras versiones y plataformas queda sin verificar. Los pins de [requirements.txt](requirements.txt) fijan las dependencias directas. La resolución de transitivas, las fuentes de confianza TLS y el servicio remoto pueden variar entre instalaciones.

Desde PowerShell, con el intérprete de referencia disponible como `python`:

```powershell
git clone https://github.com/gbarandica/ai-api-testing-framework.git
Set-Location ai-api-testing-framework
python --version
python -m venv .venv
$python = '.\.venv\Scripts\python.exe'
& $python -m pip install -r requirements.txt
& $python -m pip check
```

Los ejemplos siguientes se ejecutan desde la raíz y usan `$python`. Si abres otra terminal, vuelve a asignar esa variable.

## Configuración por ambiente

Por cada variable, el framework usa **proceso → `.env` en la raíz → valor predeterminado**. El archivo local es opcional y se lee en UTF-8 sin interpolar referencias. Puedes crearlo a partir de [`.env.example`](.env.example) si necesitas cambiar los defaults.

| Variable | Default | Uso |
|---|---|---|
| `API_BASE_URL` | `https://jsonplaceholder.typicode.com` | URL base HTTP o HTTPS con host, sin credenciales incrustadas, query ni fragmento. Usa HTTPS para el servicio público. |
| `API_TIMEOUT` | `10` | Timeout en segundos, finito y mayor que cero. |
| `API_TLS_TRUST` | `certifi` | Usa la verificación predeterminada de HTTPX. `system` utiliza un contexto SSL con la confianza del sistema. |

En Windows se verificó la recuperación de una corrida bloqueada por confianza TLS mediante `system`, con certificado y hostname verificados. Úsalo temporalmente cuando la CA autorizada esté disponible en la confianza del sistema. El ejemplo ejecuta la suite y restaura el valor previo incluso si la corrida falla:

```powershell
$previousTlsTrust = [Environment]::GetEnvironmentVariable('API_TLS_TRUST', 'Process')
try {
    $env:API_TLS_TRUST = 'system'
    & $python -B -m pytest -c pytest.ini -p no:cacheprovider -v
    if ($LASTEXITCODE -ne 0) { throw "Pytest terminó con código $LASTEXITCODE" }
} finally {
    [Environment]::SetEnvironmentVariable('API_TLS_TRUST', $previousTlsTrust, 'Process')
}
```

## Selección y ejecución

**Suite completa**, incluidos los cuatro escenarios:

```powershell
& $python -B -m pytest -c pytest.ini -p no:cacheprovider -v
```

**Regresión de los tres escenarios iniciales** por node ID:

```powershell
$initialNodes = @(
    'tests/users/test_users.py::test_get_existing_user[API-USR-001]'
    'tests/users/test_users.py::test_get_nonexistent_user[API-USR-002]'
    'tests/posts/test_posts.py::test_get_existing_post[API-PST-001]'
)
& $python -B -m pytest -c pytest.ini -p no:cacheprovider -v @initialNodes
```

**Reto individual** por node ID. El proyecto no registra un marcador `challenge`.

```powershell
$challengeNode = 'tests/posts/test_posts.py::test_get_existing_post[API-PST-002]'
& $python -B -m pytest -c pytest.ini -p no:cacheprovider -v $challengeNode
```

## Reportes Allure

Instala Allure CLI **fuera del repositorio**, bajo `LOCALAPPDATA`. Comprueba primero la ruta dedicada. En `BLQ-801`, el CLI ya existía allí y la búsqueda por `PATH` no lo encontraba.

```powershell
node.exe --version
npm.cmd --version
$toolDir = Join-Path $env:LOCALAPPDATA 'QA-Tools\allure-3.33.0'
$allureCli = Join-Path $toolDir 'node_modules\.bin\allure.cmd'
if (-not (Test-Path -LiteralPath $allureCli -PathType Leaf)) {
    npm.cmd install --prefix $toolDir --no-save --package-lock=false --registry https://registry.npmjs.org allure@3.33.0
    if ($LASTEXITCODE -ne 0) { throw "npm terminó con código $LASTEXITCODE" }
}
$allureVersion = & $allureCli --version
if ($LASTEXITCODE -ne 0 -or $allureVersion -ne '3.33.0') {
    throw 'Se requiere Allure CLI 3.33.0 operativo'
}
$allureVersion
```

Usa un identificador nuevo por corrida. El siguiente ejemplo conserva los resultados de Pytest y genera el reporte en otro directorio. Allure puede generar un reporte correctamente aunque alguna prueba falle. `$pytestExit` conserva el código de salida de Pytest para comprobar el resultado de la corrida.

```powershell
$runId = "suite-$(Get-Date -Format 'yyyyMMdd-HHmmss-fff')"
$resultsDir = Join-Path 'allure-results' $runId
$reportDir = Join-Path 'allure-report' $runId
if ((Test-Path -LiteralPath $resultsDir) -or (Test-Path -LiteralPath $reportDir)) {
    throw 'Los destinos de la corrida deben ser nuevos'
}

& $python -B -m pytest -c pytest.ini -p no:cacheprovider -o log_cli=true -v "--alluredir=$resultsDir"
$pytestExit = $LASTEXITCODE
Write-Output "Pytest exit: $pytestExit"
if (-not (Test-Path -LiteralPath $resultsDir -PathType Container)) {
    throw 'Pytest no produjo un directorio de resultados'
}
& $allureCli generate $resultsDir --output $reportDir
if ($LASTEXITCODE -ne 0) { throw "Allure terminó con código $LASTEXITCODE" }
& $allureCli open --host 127.0.0.1 $reportDir
```

Para reportar solo el reto o la regresión inicial, añade `$challengeNode` o `@initialNodes` al comando de Pytest y usa destinos nuevos. Si el entorno requiere la confianza del sistema, ejecuta esa llamada a Pytest dentro del bloque temporal de TLS anterior. `allure open` sirve el reporte existente en loopback y lo abre en el navegador.

## Ecosistema de IA

[analyze-api](workflows/analyze-api.md) usa `api-requirements-analyzer` y `api-test-designer` para preparar una especificación y una matriz para revisión humana. Tras aprobar la matriz y autorizar el alcance, [generate-tests](workflows/generate-tests.md) usa `pytest-framework-builder` para implementar y verificar.

El laboratorio observó la selección explícita de Skills y la delegación adaptada a `qa-architect`, `api-test-engineer` y `qa-reviewer`. La activación nativa de Skills, la carga nativa de perfiles TOML y la ejecución automática del hook quedaron sin acreditar. Las comprobaciones de sintaxis disponen del validador manual en `.codex/check_python_syntax.py`. Pytest y Allure operan desde terminal con independencia de Skills, agentes, Hooks y MCP. [Adaptación a Codex](context/codex-adaptation.md) · [Instrucciones del proyecto](AGENTS.md)

## Seguridad, límites y documentación relacionada

- Mantén la verificación de certificados y hostname activa. Usa `.env` solo para configuración local y conserva valores de ejemplo sin secretos en `.env.example`.
- Git excluye configuraciones locales, determinados nombres de archivos privados, logs y salidas Allure. Las reglas de exclusión dependen del nombre y del estado de seguimiento. Revisa el contenido antes de compartir evidencias.
- El logger del framework registra metadatos de la solicitud y excluye la query de la ruta registrada. Las excepciones propagadas y los canales de terceros requieren una revisión independiente antes de compartir sus salidas.
- Los artefactos de `allure-results/` y `allure-report/` permanecen locales. El repositorio contiene las pruebas y los pasos para generar nuevas evidencias.

**Documentación de cierre.** [Evidencias y trazabilidad](docs/evidence.md) · [Auditoría de calidad](docs/quality-audit.md) · [Adaptación a Codex](context/codex-adaptation.md) · [Reflexión académica](docs/reflection.md)
