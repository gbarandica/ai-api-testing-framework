---
name: api-requirements-analyzer
description: "Analiza requisitos de una API REST y entrega una especificación trazable para diseñar pruebas."
---

# Analizar requisitos de una API

## Propósito y uso

Convierte fuentes aprobadas en una especificación verificable. Úsala para aclarar cobertura, contratos o criterios de aceptación antes del diseño. Usa `api-test-designer` cuando la tarea sea definir casos concretos y `pytest-framework-builder` cuando sea implementar una matriz aprobada.

## Entradas y contexto

Requiere el alcance autorizado, los identificadores funcionales y las fuentes disponibles, como requisitos del laboratorio, documentación de API o ejemplos identificados como tales. Consulta [AGENTS.md](../../../AGENTS.md), [reglas de negocio](../../../context/business-rules.md) y [estándares de pruebas API](../../../context/api-standards.md).

## Procedimiento

1. Identifica la fuente y sección de cada requisito. Registra el ID funcional, el método HTTP y la ruta de cada operación. Marca como propuesta cualquier ampliación de alcance.
2. Por operación, registra parámetros de ruta y consulta, cabeceras y payload cuando apliquen. Distingue campos obligatorios y opcionales. Registra autenticación y autorización si están documentadas. Usa «no aplica» solo cuando la fuente lo sustente.
3. Vincula reglas de negocio y criterios de aceptación con estados HTTP y contratos de respuesta. Registra tipo de contenido, campos, tipos, obligatoriedad y nulabilidad cuando estén definidos. Identifica comportamientos positivos y negativos respaldados por las fuentes.
4. Clasifica cada definición como confirmada, supuesto o pendiente. Registra riesgos, dependencias, contradicciones y la pregunta concreta que resolvería cada ambigüedad. Mantén separados los ejemplos y la evidencia de ejecución aportada.
5. Entrega la especificación a diseño. Si falta el criterio para determinar el resultado de un caso, indica qué parte queda bloqueada y conserva el análisis confirmado.

## Salida esperada

Entrega un resumen del alcance y una ficha por operación con ID funcional, método, ruta, fuente, entradas, autenticación y autorización, reglas, criterios, estados HTTP, contratos y comportamientos positivos y negativos. Añade una lista de riesgos, dependencias, supuestos y pendientes con su impacto en el diseño.

## Calidad y restricciones

Cada expectativa debe poder rastrearse a una fuente o aparecer etiquetada como supuesto o pendiente. Respeta la fase autorizada y las aprobaciones de `AGENTS.md`. No inventes contratos, requisitos ni resultados. Esta Skill se limita al análisis de fuentes y evidencia disponible.
