# Reglas de negocio y cobertura

## Objetivo funcional

Comprobar que JSONPlaceholder devuelve el usuario y la publicación solicitados y comunica la ausencia de un usuario mediante la respuesta HTTP correspondiente.

## Requisitos confirmados

- **RF-01.** Utilizar JSONPlaceholder como API de práctica.
- **RF-02.** Cubrir inicialmente y de forma exclusiva `GET /users/1`, `GET /users/999` y `GET /posts/1`. Las operaciones POST, PUT, PATCH y DELETE quedan fuera de este alcance.
- **RF-03.** Ejecutar cada escenario por separado y en cualquier orden, con sus propios datos de entrada.
- **RF-04.** Diferir el diseño automatizado y la implementación de `GET /posts/2` hasta la fase 8. El reto requiere que se hayan validado el framework y el ecosistema de IA y que se haya aprobado la fase anterior. Se puede reservar previamente el marcador `challenge`.

## Criterios de aceptación por escenario

Las rutas y su asignación a fases están confirmadas. Los resultados de la tabla son expectativas de diseño aprobadas o preliminares, según se indica. Se contrastarán con evidencia en las fases autorizadas de construcción y validación.

| ID | Alcance | Tipo | Petición | Resultado esperado |
|---|---|---|---|---|
| API-USR-001 | Inicial | Positivo | `GET /users/1` | HTTP 200, JSON conforme al contrato de usuario e ID igual a 1. |
| API-USR-002 | Inicial | Negativo | `GET /users/999` | HTTP 404. La expectativa sobre el cuerpo queda pendiente. |
| API-PST-001 | Inicial | Positivo | `GET /posts/1` | HTTP 200, JSON conforme al contrato de publicación e ID igual a 1. |
| API-PST-002 | Reto diferido | Positivo | `GET /posts/2` | Criterio preliminar para la fase 8. HTTP 200, mismo contrato de publicación e ID igual a 2. |

La entrega inicial se acepta cuando Pytest descubre los tres casos obligatorios, cada uno se puede ejecutar por separado y una corrida real demuestra el resultado esperado. El caso negativo exige una respuesta 404 del servidor. Un fallo de transporte se registra como tal. En la fase 8, el reto se podrá seleccionar por separado y se repetirá la suite inicial.

## Suposiciones técnicas y pendientes

- Confirmar campos obligatorios, tipos, nulabilidad y nivel de detalle de los objetos anidados para los contratos de usuario y publicación.
- Acordar cómo tratar campos adicionales y confirmar si el laboratorio exige validar la estructura exacta del cuerpo del 404.
- Confirmar el formato de entrega de evidencias y si el reto requiere una corrida dedicada para el evaluador.

La [guía oficial de JSONPlaceholder](https://jsonplaceholder.typicode.com/guide/) es la referencia pública del servicio. Registrar el origen de cada expectativa adicional antes de convertirla en una aserción obligatoria.
