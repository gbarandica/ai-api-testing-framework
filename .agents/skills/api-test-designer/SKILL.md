---
name: api-test-designer
description: "Transforma requisitos REST trazables en una matriz de escenarios, datos y validaciones."
---

# Diseñar pruebas de API

## Propósito y uso

Convierte una especificación analizada en escenarios priorizados y revisables. Úsala cuando se necesite una matriz de pruebas. Si el contrato o el alcance aún requieren análisis, remite esas preguntas a `api-requirements-analyzer`. La implementación corresponde a `pytest-framework-builder` tras la aprobación pertinente.

## Entradas y contexto

Requiere el alcance autorizado, la especificación o requisitos analizados, IDs funcionales y evidencia de los resultados esperados. Consulta [AGENTS.md](../../../AGENTS.md), [reglas de negocio](../../../context/business-rules.md) y [estándares de pruebas API](../../../context/api-standards.md).

## Procedimiento

1. Identifica los requisitos cubiertos y las expectativas respaldadas. Conserva los IDs existentes y asigna un ID único para cada caso adicional propuesto.
2. Diseña casos positivos, negativos, de valor límite, de contrato o de seguridad según los requisitos aplicables. Usa particiones de equivalencia, valores límite o tablas de decisión cuando permitan justificar la selección de casos.
3. Define precondiciones, entradas concretas y expectativas comprobables. Garantiza que cada caso use sus propios datos y pueda ejecutarse en cualquier orden. Distingue el estado HTTP esperado, el contrato JSON y las reglas del escenario.
4. Prioriza según impacto e incertidumbre. Elimina duplicados que cubran la misma condición y explica los riesgos relevantes.
5. Marca cada caso como definido, pendiente o propuesta fuera de alcance. Si falta información, registra la pregunta y el impacto. Mantén pendiente el caso si no existe una expectativa verificable.

## Salida esperada

| ID del escenario | Requisito asociado | Nombre del escenario | Endpoint y método HTTP | Tipo de prueba | Precondiciones | Datos de entrada | Resultado esperado | Validaciones | Prioridad | Riesgo | Estado de definición |
|---|---|---|---|---|---|---|---|---|---|---|---|

Entrega la matriz con referencias a las fuentes y una lista de preguntas abiertas y propuestas fuera de alcance, cuando existan.

## Calidad y restricciones

Comprueba trazabilidad, independencia, ausencia de redundancia y expectativas verificables. El estado «definido» indica que el caso puede revisarse. La aprobación humana determina si puede implementarse. Esta Skill entrega diseño. Los casos adicionales requieren autorización antes de su implementación y los escenarios diferidos respetan la fase asignada.
