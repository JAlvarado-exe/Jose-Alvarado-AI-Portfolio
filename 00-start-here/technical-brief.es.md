# Orientación técnica

[English](technical-brief.md) | Español

## Diseñar para la aceptación

El objetivo de un flujo de IA no es producir una respuesta plausible, sino un resultado comprobable contra criterios explícitos, sujeto a revisión y a límites de autoridad definidos.

![Arquitectura de control conceptual: especificar, ejecutar, comprobar, revisar y decidir.](../assets/portfolio-controls.svg)

**Evidencia: método general.** La arquitectura explica una forma de trabajo; no representa un sistema privado desplegado.

| Etapa | Actividad | Criterio de paso |
|---|---|---|
| Intención | Definir problema, resultado y prueba de éxito | Objetivo verificable |
| Especificación | Alcance, entradas, límites, aceptación | Contexto suficiente |
| Selección | Código para reglas y cálculos; modelo adecuado para lenguaje | Capacidad y riesgo acordes |
| Ejecución | Producir artefacto y registro de verificación | Cumple especificación |
| Verificación | Probar comportamiento, fuentes y revisión separada | Evidencia ligada a la versión exacta |
| Decisión autorizada | Escalar acciones de impacto | Persona responsable |
| Aprendizaje | Registrar evidencia y fallas | Incorporar lecciones al siguiente flujo |

## Responsabilidad y autoridad

En mis proyectos independientes, defino los problemas, diseño los controles, establezco los criterios de aceptación, dirijo el trabajo y decido qué acepto. Los agentes de IA contribuyen sustancialmente al código y a la documentación.

| Rol | Responsabilidad | Límite |
|---|---|---|
| Responsable humano | Objetivos, diseño, prioridades y criterios | Decisión final |
| Agente ejecutor | Redactar, implementar y reportar brechas | No autoriza su propio trabajo |
| Comprobación determinista | Aplicar reglas explícitas | Limitada a reglas implementadas |
| Revisor separado | Examinar resultado y evidencia | Recomienda, no autoriza por sí solo |
| Persona autorizada | Aprobar trabajo de impacto y publicación | Alcance y versión registrados |

Separar los roles no demuestra que los errores de modelos sean estadísticamente independientes ni que haya existido una auditoría humana independiente.

## Decisiones de diseño

- Los modelos proponen; el código verifica las reglas que pueden formalizarse.
- La revisión separada ofrece otra fuente de retroalimentación, pero es falible.
- El traspaso de contexto por escrito facilita la continuidad y requiere preparación.
- Los límites de esfuerzo y criterios de detención reducen reintentos innecesarios.
- La aprobación humana preserva la responsabilidad y requiere capacidad de revisión.

[Metodología (EN)](../02-methodology/README.md) · [Gobernanza (EN)](../03-governance/README.md) · [Evaluación (EN)](../04-evaluation/README.md) · [Métricas y alcance (EN)](../07-metrics/README.md)

[Resumen ejecutivo](executive-brief.es.md) · [Inicio](../README.es.md)
