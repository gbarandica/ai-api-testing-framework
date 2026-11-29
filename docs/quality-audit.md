# Auditoría de calidad del laboratorio

## Alcance y método

Este documento consolida las auditorías aprobadas de las fases 7 y 8 y las revisiones documentales de fase 9. Las decisiones históricas se atribuyen al coordinador. La revisión de 9.4 contrastó el documento con el repositorio, las fuentes aprobadas y los inventarios disponibles. Las pruebas, solicitudes HTTP y auditorías dinámicas corresponden a sus actividades originales. El [catálogo de evidencias](evidence.md) conserva las matrices, modalidades, resultados e inventarios. El [README](../README.md) contiene las instrucciones de ejecución.

La clasificación distingue defecto confirmado, riesgo, oportunidad de mejora, aspecto no verificable y bloqueante operativo. Los estados distinguen cierre técnico, cierre documental, mitigación, aceptación de riesgo, resultado parcial, pendiente y no verificable. En los registros históricos, solo se indica severidad cuando la fuente disponible la acredita. El dictamen de conformidad se limita al alcance observado y aprobado.

## Fase 7 · Dictamen y controles

El dictamen reconciliado de 7.6.2 registra **ocho controles conformes en su alcance, un control parcial aceptado y cero bloqueantes**.

| Control | Área | Dictamen y evidencia de referencia |
|---|---|---|
| AUD-701 | Arquitectura | Conforme. La inspección del framework verificó la separación de responsabilidades. |
| AUD-702 | Configuración e invariantes | Conforme tras 7.5. Centralización en `Settings` y revalidación de la configuración. |
| AUD-703 | HTTP, TLS y ciclo de vida | Conforme en alcance comprobado. Evidencia local de 7.3 y recuperación externa de 6.9.3. |
| AUD-704 | Contratos, fixtures y datos | Conforme con el riesgo de trazabilidad aceptado. Contratos aprobados y revisión requisito → ID → datos. |
| AUD-705 | Logging y Allure | Conforme para los canales comprobados. Cierre documental de OBS-705-001 en fase 9, con riesgo residual conservado. |
| AUD-706 | Seguridad del repositorio | Conforme con la exclusión preventiva de nombres aprobada en 7.5. |
| AUD-707 | Skills, agentes y workflows | Conforme en modalidad adaptada. Selección explícita, delegación observada y revisión humana. |
| AUD-708 | Hooks, MCP y permisos | Parcial aceptado. Evidencia de configuración y revisión del hook. Límites de activación, inventario y permisos descritos abajo. |
| AUD-709 | Correcciones y revalidación | Conforme con pendientes documentales. `REG-751` a `REG-757` aprobados en 7.5.3. |

### Hallazgos y revisiones históricas

En la siguiente tabla, la clasificación resume el tratamiento acreditado. Cuando el expediente disponible solo conserva el estado, el detalle original se deja pendiente de recuperación. Las referencias a actividades remiten al [catálogo de evidencias](evidence.md) y al dictamen reconciliado.

| ID | Clasificación y componente | Hallazgo e impacto | Evidencia y tratamiento | Estado |
|---|---|---|---|---|
| H-004 | Hallazgo técnico · URL | Las entradas inválidas comprometen la configuración del destino. | Validación de URL revisada y cierre aprobado por el coordinador. | Cerrado en alcance acreditado. |
| H-005 | Hallazgo técnico · rutas HTTP | Una ruta inválida altera el destino esperado de la solicitud. | Guardas de ruta en el cliente y cierre histórico en el alcance probado. | Cerrado en alcance acreditado. |
| H-006 | Hallazgo técnico · JSON | Las constantes no estándar afectan la validez del cuerpo. | El parser rechaza las constantes no estándar. Cierre histórico aprobado. | Cerrado en alcance acreditado. |
| H-007 | Incidencia de entorno · TLS | La confianza inicial impidió obtener la respuesta HTTP. | 6.9.3 registró el bloqueo y la recuperación con la confianza autorizada del sistema Windows. | Cerrado para ese entorno. |
| REV-002 | Revisión · trazabilidad Allure | Mezclar corridas dificultaría atribuir los resultados. | Corridas separadas e IDs vinculados en los artefactos observados. | Conformidad observada. |
| REV-003 | Revisión · ejecución y sanitización | La cobertura de diagnóstico depende del canal observado. | Ejecuciones, reportes y revisión focalizada de aserciones y logging. | Conformidad en el alcance observado. |
| REV-641 | Riesgo · configuración local | Los diagnósticos de `python-dotenv` limitan el alcance de sanitización. | Evaluación histórica conservada. El canal queda fuera de una garantía general. | Parcial. |
| REV-642 | Riesgo · reproducibilidad | Las versiones transitivas y el entorno pueden variar entre instalaciones. | Dependencias directas fijadas en [requirements.txt](../requirements.txt) y entorno de referencia documentado. | Pendiente de reproducibilidad completa. |
| REV-643 | Revisión histórica · convenciones de código | El detalle original y su impacto no están disponibles en el expediente consultado. | La consolidación histórica del coordinador identifica el componente y conserva el cierre aprobado. | Cerrado por decisión histórica. |
| REV-651 | Revisión · cliente y cookies | Los clientes compartidos podrían transferir estado entre casos. | 7.3 acreditó persistencia dentro del cliente, aislamiento entre clientes y cierre de recursos. | Cerrado en alcance probado. |
| REV-652 | Limitación · sanitización | La inspección cubre canales y patrones concretos. | Se mantiene la evidencia focalizada registrada, con límites por canal. | Parcial. |
| REV-653 | Revisión · HTTP, TCP y TLS | La evidencia se acota al timeout de lectura, reutilización TCP y TLS en los entornos observados. | Controles de 7.3 y recuperación externa registrada. Otros timeouts y ambientes quedan sin acreditar. | Cerrado en alcance probado. |
| REV-681 | Riesgo · diagnóstico de aserciones | Un diagnóstico amplio podría exponer valores innecesarios. | Comparaciones escalares de ID y fallos intencionales de 6.9.2. | Mitigado. |

### Correcciones y decisiones sobre el riesgo

| ID | Clasificación y componente | Impacto y evidencia | Tratamiento y estado |
|---|---|---|---|
| OBS-694-001 | Riesgo preventivo · bajo según `qa-reviewer` en 7.5.1 · Git | Riesgo de agregar archivos privados por descuido. 7.5.2 verificó los patrones con nombres sintéticos. | **Cierre técnico preventivo.** `.gitignore` excluye nombres según sus patrones. Los archivos ya rastreados, los agregados forzados y los nombres no cubiertos quedan fuera del control. |
| OBS-694-002 | Limitación histórica · integridad | El manifiesto histórico completo no está disponible. El resultado de los 525 hashes conserva el alcance de 6.9.4. | **Cierre documental en fase 9.** Se distinguen los manifiestos prospectivos desde 7.5.1. La limitación de trazabilidad histórica permanece. |
| OBS-702-001 | Defecto confirmado · medio según `qa-reviewer` en 7.5.1 · `Settings` | Identificada en 7.2 como oportunidad de mejora de severidad baja según el coordinador. En 7.5.1 se comprobó localmente que la construcción directa eludía invariantes que aplicaba el cargador. | **Cierre técnico.** 7.5.2 centralizó las validaciones y 7.5.3 confirmó la regresión simulada con Pytest. |
| OBS-704-001 | Riesgo residual · datos de escenarios | Una edición coherente de ruta, ID de recurso y estado esperado puede cambiar la cobertura de un ID histórico. | **Riesgo aceptado.** Revisión estática requisito → ID → datos y revisión del diff Git antes de aprobar cambios. |
| OBS-705-001 | Riesgo residual · excepciones y canales de terceros | El logger propio y las aserciones aplican controles acotados. Las excepciones propagadas, Allure y otros canales pueden exponer datos fuera de la muestra inspeccionada. | **Cierre documental en fase 9.** Se conserva el riesgo residual. La inspección focalizada de fase 8 acredita los archivos y patrones registrados. Para compartir evidencia, revisar los canales y adjuntos de esa corrida. |

## Ecosistema de IA

Se observó la selección explícita de Skills, el uso de los workflows y la delegación adaptada con los perfiles como fuente de instrucciones. Los límites de solo lectura se aplicaron en el encargo de los agentes. El aislamiento técnico y la aplicación nativa de los perfiles siguen sin acreditarse. [Adaptación a Codex](../context/codex-adaptation.md)

| ID | Clasificación y componente | Evidencia, alcance e impacto | Estado y tratamiento |
|---|---|---|---|
| LIM-001 | No verificable · Skills | Se observaron descubrimiento y selección explícita. Falta evidencia independiente de activación nativa. | Abierta. Se conserva el uso observado. |
| LIM-002 | No verificable · perfiles TOML | Perfiles válidos y delegación adaptada observada. Selección nativa y aplicación de `features` sin acreditar. | Abierta. Se conserva la modalidad adaptada. |
| LIM-003 | Limitación parcial · hook | Configuración reconocida en CLI y confianza individual concedida. Disparo automático sin acreditar en VS Code y en el intento desde CLI. No hay incompatibilidad confirmada. | Parcial aceptada. El hook se deshabilitó y retiró. La confianza individual quedó sin revocar. `PROBE-748` se aprobó con la salvedad del manifiesto histórico incompleto. |
| LIM-004 | No verificable · MCP | La interfaz está identificada y el inventario efectivo sigue sin confirmar. | Abierta. MCP queda fuera de las dependencias del laboratorio. |
| LIM-005 | No verificable · permisos | Sandbox y revisión automática observados. Valor exacto de `approval_policy` sin confirmar. | Abierta. Se conservan los límites autorizados. |
| R-001 | Riesgo · aislamiento de agentes | Las instrucciones de los perfiles y encargos limitan el trabajo. Falta evidencia de aislamiento técnico por agente. | Abierto. El control observado es declarativo y depende de la sesión. |
| R-002 | Riesgo · comprobación de sintaxis | Una comprobación sobre cero archivos puede interpretarse como compilación satisfactoria. | Mitigado mediante el [validador manual](../.codex/check_python_syntax.py), que distingue ausencia de candidatos, compilación y errores. |

## Fase 8 · Controles del reto

Se aprobaron **44 controles técnicos y de revisión**, distintos de los **cuatro escenarios funcionales**. Los resultados y la trazabilidad de las corridas se conservan en [evidence.md](evidence.md).

| Familia | Controles | Alcance aprobado |
|---|---:|---|
| `IMP-801` a `IMP-808` | 8 | Implementación, parametrización, trazabilidad, sintaxis, revisión e integridad. |
| `LOC-801` a `LOC-808` | 8 | Recolección, selección del reto, regresión simulada, fixtures, bloqueo de red e integridad. |
| `ALL-801` a `ALL-808` | 8 | Disponibilidad y versión del CLI existente, ayuda de generación e integridad. |
| `EXT-801` a `EXT-810` | 10 | Configuración temporal TLS, ejecución externa, reportes, trazabilidad, inspección focalizada, integridad y restauración. |
| `AUD-801` a `AUD-810` | 10 | Revisión del requisito, workflows, reutilización, evidencias, regresión, sanitización, integridad y dictamen. |

| ID | Clasificación y componente | Impacto y evidencia | Tratamiento y estado |
|---|---|---|---|
| BLQ-801 | Bloqueante operativo histórico · Allure CLI | La verificación previa no localizó el ejecutable. 8.4.2.A encontró y verificó la instalación existente de Allure CLI 3.33.0. | Resuelto. Se documentó la resolución por ruta en el README. |
| AUD-805-01 | No verificable · informativa · reportes | La inspección visual adicional de fase 8 se omitió por decisión del coordinador. La revisión técnica conservó la evidencia estática. | Limitación aceptada y no bloqueante. |

La fase 8 cerró con **cero nuevos defectos confirmados y cero bloqueantes**. El octavo commit incorporó únicamente los datos y la parametrización del reto.

## Auditoría documental

| ID | Clasificación y componente | Impacto y evidencia | Tratamiento y estado |
|---|---|---|---|
| OBS-902-001 | Oportunidad de mejora · baja · README | Faltaba el control de coherencia de dependencias instaladas. | Se documentó `pip check`. Cerrada en 9.2.A. |
| OBS-902-002 | Oportunidad de mejora · baja · README | El criterio de cuerpo para el 404 requería atribución precisa. | Se documentó CT-008 y su alcance. Cerrada en 9.2.A. |
| OBS-902-003 | Oportunidad de mejora · baja · README | El éxito de la generación Allure podía confundirse con el estado de las pruebas. | Se explicó la conservación del código de Pytest. Cerrada en 9.2.A. |
| OBS-902-004 | Oportunidad de mejora · informativa · README | Faltaban resultados externos históricos del reto y la regresión. | Se añadieron resultados y códigos de salida con su alcance histórico. Cerrada en 9.2.A. |
| OBS-903-001 | Oportunidad de mejora · baja · evidencia | Faltaban resultados HTTP y duraciones por caso en la regresión externa. | Se añadieron los registros históricos y su límite diagnóstico. Cerrada en 9.3.A. |
| OBS-903-002 | Oportunidad de mejora · baja · evidencia | Faltaban las referencias SHA-256 de los inventarios de fase 8. | Se añadieron como hashes de inventarios de archivos. Cerrada en 9.3.A. |
| OBS-903-003 | Oportunidad de mejora · informativa · evidencia | Faltaba distinguir las revisiones visuales históricas y la omisión de 8.4.3. | Se atribuyó la decisión al coordinador. Cerrada en 9.3.A. |
| AUD-903-01 | No verificable · informativa · evidencia histórica | Faltan matrices originales completas y el manifiesto histórico. | Limitación aceptada y no bloqueante. La consolidación conserva las fuentes disponibles. |
| AUD-905-01 | No verificable · informativa · ecosistema de IA | Persisten los límites de verificación descritos en la [adenda de adaptación](../context/codex-adaptation.md). | Limitación aceptada y no bloqueante. |
| AUD-906-01 | No verificable · informativa · reflexión | La [reflexión académica](reflection.md) se apoya en la evidencia histórica y distingue el uso observado de Codex de la aplicación hipotética en Claude Code. | Limitación aceptada y no bloqueante. |
| AUD-907-01 | Defecto documental · bajo · README | Los entregables ya elaborados figuraban como pendientes. | Corregido en 9.7.A con enlaces relativos a los documentos vigentes. |
| AUD-907-02 | Oportunidad de mejora · informativa · trazabilidad | Faltaba registrar la aceptación de AUD-905-01 y AUD-906-01. | Tratada en 9.7.A mediante las dos filas anteriores de aceptación. |
| AUD-907-03 | No verificable en 9.7 · informativa · guía académica | La revisión integral no disponía de la guía original. | Tratada documentalmente en 9.7.A mediante el cotejo directo del coordinador. |

### Cotejo académico del coordinador

El coordinador recuperó y consultó directamente `2180.pdf`, páginas 6 a 9. Las correspondencias y el cotejo literal de las cinco preguntas de reflexión se consignan según su revisión.

| Entregable original | Correspondencia y estado informado |
|---|---|
| `CLAUDE.md` | `AGENTS.md` · conforme adaptado. |
| `context/` | Conforme. |
| Skills | Conforme adaptado. |
| Subagents | Perfiles y delegación adaptada · conforme adaptado. |
| Commands | Workflows del repositorio · conforme adaptado. |
| `settings.json` y Hooks | Parcial aceptado. |
| Framework Pytest | Conforme. |
| Ejecución real | Conforme. |
| Informe del revisor | Conforme. |

La guía no exige instalar un servidor MCP. El reto solicita identificar escenarios positivos y negativos relevantes. `API-PST-002` cubre el escenario positivo aprobado. La cobertura negativa funcional del laboratorio permanece en `API-USR-002`. El alcance aprobado deja sin cobertura negativa específica el reto.

## Dictamen consolidado y mejoras futuras

**Favorable dentro del alcance aprobado del laboratorio.** El dictamen se apoya en las correcciones verificadas, la regresión simulada y externa, las revisiones independientes y las decisiones humanas sobre riesgos residuales. Su alcance se limita a los escenarios, entornos y canales acreditados. La preparación para producción y una garantía general de ausencia de defectos quedan fuera de la evaluación.

Como mejoras futuras, se puede registrar la resolución de dependencias transitivas y el entorno de instalación, asociar cada corrida nueva a su revisión y manifiesto, y ampliar las comprobaciones de sanitización a otros canales si cambia el alcance de distribución. La evidencia nativa de IA o del inventario MCP se puede ampliar si surge una necesidad autorizada. Estas mejoras quedan fuera de los criterios de aceptación de esta entrega.
