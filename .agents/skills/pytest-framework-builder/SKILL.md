---
name: pytest-framework-builder
description: "Construye y verifica componentes Pytest a partir de escenarios aprobados y una arquitectura autorizada."
---

# Construir el framework de pruebas

## Propósito y uso

Guía la implementación incremental con Python 3.14.8, Pytest, HTTPX, Pydantic y Allure Reports. Úsala para implementar componentes o escenarios concretos con autorización. Cuando la solicitud se limite al análisis o diseño, utiliza la Skill correspondiente.

## Entradas y contexto obligatorio

Requiere autorización explícita de la fase y del alcance de código, una matriz de escenarios aprobada, requisitos y contratos aplicables, y el estado del repositorio. Lee [AGENTS.md](../../../AGENTS.md), [arquitectura](../../../context/architecture.md), [estándares de pruebas API](../../../context/api-standards.md) y [reglas de negocio](../../../context/business-rules.md) antes de editar.

## Procedimiento

1. Confirma la autorización explícita antes de generar o modificar código. Vincula los cambios propuestos con los IDs de escenarios aprobados e identifica qué componentes existentes se pueden reutilizar.
2. Respeta los límites entre configuración, transporte, modelos, aserciones, datos y suites. Centraliza ambiente, URL base y timeout conforme a la arquitectura. Usa fixtures para gestionar creación, reutilización y cierre del cliente HTTPX síncrono.
3. Conserva la respuesta HTTP para comprobar estados negativos esperados. Diagnostica de forma diferenciada los errores de transporte, estados inesperados y fallos del contrato. Aplica Pydantic al JSON según el contrato acordado y reutiliza aserciones comunes. Deja las expectativas particulares visibles en cada prueba.
4. Usa `type hints`, convenciones PEP 8 y docstrings cuando aclaren una interfaz, una decisión o un comportamiento. Mantén datos mínimos y casos independientes. Introduce abstracciones cuando exista una responsabilidad compartida concreta.
5. Integra `logging` estándar y Allure según los estándares del repositorio. Protege credenciales y datos sensibles al preparar configuración, registros y adjuntos. Mantén ejecutables las pruebas y los reportes desde una terminal estándar.
6. Ejecuta las comprobaciones autorizadas para los cambios. Registra comandos, alcance, resultados reales y comprobaciones pendientes. Si falta un contrato o dato, identifica el ID afectado, solicita la precisión necesaria y continúa con el trabajo independiente que ya esté autorizado.

## Salida esperada

Entrega un resumen de los archivos y componentes modificados, los IDs de escenarios cubiertos, las comprobaciones realizadas y sus resultados, los hallazgos y las decisiones pendientes. Identifica cualquier comprobación omitida y el motivo.

## Calidad y restricciones

Verifica trazabilidad, reutilización, cierre de recursos, independencia de escenarios y protección de datos. Los cambios de fase, instalaciones, ejecuciones externas, rutas protegidas y commits están sujetos a las reglas de `AGENTS.md` y a la autorización vigente. La invocación de la Skill no autoriza generar código.
