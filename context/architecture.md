# Arquitectura del framework

## Estado y estructura prevista

Al cierre de la fase 1 existen `.git/`, `AGENTS.md` y los tres documentos de contexto marcados en el árbol. Los elementos con número de fase están planificados.

~~~text
ai-api-testing-framework/
├── .git/                                 # Existe
├── AGENTS.md                             # Existe
├── context/
│   ├── api-standards.md                   # Existe
│   ├── architecture.md                    # Existe
│   ├── business-rules.md                  # Existe
│   └── codex-adaptation.md                # Fase 5
├── .agents/skills/                        # Fase 2
│   ├── api-requirements-analyzer/SKILL.md
│   ├── api-test-designer/SKILL.md
│   └── pytest-framework-builder/SKILL.md
├── .codex/agents/                         # Fase 3
│   ├── qa-architect.toml
│   ├── api-test-engineer.toml
│   └── qa-reviewer.toml
├── workflows/                             # Fase 4
│   ├── analyze-api.md
│   └── generate-tests.md
├── .env.example                           # Fase 6
├── .gitignore                             # Fase 6
├── pytest.ini                             # Fase 6
├── requirements.txt                      # Fase 6
├── framework/                             # Fase 6
│   ├── __init__.py
│   ├── api_client.py
│   ├── assertions.py
│   ├── config.py
│   └── models/
│       ├── __init__.py
│       ├── post.py
│       └── user.py
├── tests/                                 # Fase 6 y ampliación en fase 8
│   ├── conftest.py
│   ├── data/
│   │   ├── posts.json
│   │   └── users.json
│   ├── posts/test_posts.py
│   └── users/test_users.py
├── README.md                              # Fase 9
└── docs/                                  # Fase 9
    ├── evidence.md
    ├── quality-audit.md
    └── reflection.md
~~~

El entorno virtual, el `.env` local y las salidas de Allure serán artefactos excluidos de Git. Los archivos de configuración para hooks o MCP dependen de la verificación y aprobación de la fase 5.

## Componentes y dependencias

| Componente | Responsabilidad |
|---|---|
| `framework/config.py` | Resolver y validar ambiente, URL base y timeout para las fixtures. |
| `framework/api_client.py` | Encapsular HTTPX síncrono, reutilizar conexiones, devolver respuestas y registrar metadatos mediante `logging`. |
| `framework/models/` | Describir los contratos de usuario y publicación mediante Pydantic. |
| `framework/assertions.py` | Centralizar comprobaciones de estado, contenido y contrato. |
| `tests/conftest.py` | Componer configuración, cliente y datos mediante fixtures y gestionar el cierre del cliente. |
| `tests/data/` y suites por recurso | Proporcionar entradas y expectativas mínimas y comprobar el comportamiento particular de cada escenario. |
| `requirements.txt`, `pytest.ini` y `.env.example` | Declarar dependencias, configurar Pytest y documentar variables de ambiente, respectivamente. |
| Pytest y Allure | Ejecutar escenarios, recoger resultados y generar evidencia en HTML. |

## Flujo de ejecución

1. Pytest selecciona una prueba. Las fixtures resuelven la configuración, preparan el cliente y suministran los datos.
2. La suite llama al cliente, que envía una petición HTTPX y devuelve la respuesta. El cliente registra los metadatos disponibles.
3. La suite usa las aserciones comunes y el modelo Pydantic correspondiente según los [estándares de pruebas API](api-standards.md). Comprueba por separado las expectativas particulares del escenario.
4. Pytest determina el resultado. `allure-pytest` guarda los datos de ejecución y el generador de Allure puede convertirlos en un reporte HTML.

## Decisiones técnicas

- **Configuración por ambientes.** El perfil de laboratorio apunta por defecto a JSONPlaceholder. Se pueden sobrescribir los parámetros mediante variables del proceso. Si se habilita la carga de `.env`, las variables del proceso tendrán precedencia sobre el archivo y se aplicarán los valores predeterminados al final.
- **Evaluación de `python-dotenv`.** En fase 6 se determinará si el flujo local requiere carga automática. Si se adopta, se usará un lector dedicado y se comprobarán su compatibilidad con Python 3.14.8, la precedencia y el comportamiento cuando falte el archivo.
- **Paquete en la raíz.** Ejecutar Pytest como módulo desde la raíz permite importar `framework/` sin configuración de empaquetado. `requirements.txt` y `pytest.ini` cubren las necesidades actuales.
- **Transporte síncrono y logging estándar.** Cubren el volumen inicial con pocos componentes. El reto reutilizará los contratos y comprobaciones de publicación en su fase autorizada.
- **Independencia de la IA.** `AGENTS.md`, el contexto, las Skills, los perfiles y los flujos apoyan el desarrollo y la revisión. Pytest y Allure se ejecutan desde una terminal estándar. HTTPX accede directamente al servicio.

## Riesgos y decisiones pendientes

- Verificar las dependencias en Windows con Python 3.14.8, incluido el binario de `pydantic-core`, la carga del adaptador de Allure y la generación del HTML.
- Confirmar las expectativas pendientes de [reglas de negocio](business-rules.md). La disponibilidad de JSONPlaceholder, el proxy y TLS pueden afectar una corrida independiente de la validez del contrato.
- Verificar en el cliente de Codex el descubrimiento de Skills y agentes, la delegación, los hooks y las opciones de MCP. Documentar las alternativas disponibles y obtener autorización específica si se debe escribir en rutas protegidas.
