---
name: tokens-normalize
description: Use when web styles repeat raw colors, spacing, radii, shadows, or motion values, or drift from an existing token system across components.
---

# Normalize tokens

Consolida valores que comparten significado, no solo apariencia. Por defecto entrega una propuesta; aplica la migración únicamente cuando esté autorizada dentro del alcance de trabajo.

## Pasos

1. Lee contexto, estilos y tokens existentes; identifica propietario y archivo central. Carga `impeccable:impeccable`: usa `normalize` si la versión lo ofrece; de lo contrario, usa los criterios de `extract` como equivalente para normalización. No inventes un comando CLI ausente.
2. Busca colores, espacios, radios, sombras y duraciones sueltos con `rg -n`. Agrupa por intención y consumidores; conserva valores locales legítimos. Las variables CSS en SVG, canvas y JavaScript también pueden necesitar revisión.
3. Propón un mapa `valor/rol → token existente o nuevo → consumidores`. Reutiliza antes de crear. Un color de estado no se fusiona con un color decorativo por tener el mismo hexadecimal.
4. Si falta un archivo central, usa la ubicación ya aprobada en el plan. Sin una ubicación aprobada, pregunta antes de crear un sistema nuevo. No añadas librerías ni una abstracción completa para un caso aislado.
5. Cuando la edición esté autorizada, migra un grupo acotado, preserva significado, contraste y estados; elimina declaraciones sustituidas. Comprueba CSS efectivo y dependencias dinámicas, sin reemplazos globales ciegos.
6. Verifica diff, consumidores, capturas y estados afectados. Sin navegador, declara pendiente la equivalencia visual.

## Checklist

- [ ] Cada token tiene un significado y consumidores identificados.
- [ ] Se reutilizan tokens existentes y se conservan excepciones locales justificadas.
- [ ] No se mezclan estados, marca y decoración por coincidencia de valor.
- [ ] La propuesta y la aplicación están diferenciadas por autorización.
- [ ] Contraste, estados y referencias dinámicas se conservan o quedan pendientes de prueba.

## Salida

`Estado: propuesta | aplicado` y tabla:

`archivo:línea | Valor/rol actual | Token propuesto | Consumidores | Motivo/excepción | Verificación`

Cierra con archivos modificados (ninguno en solo lectura), valores locales conservados y verificaciones realizadas/pendientes. Ejemplo de reutilización: `padding:16px → var(--gap)` cuando `--gap` ya representa ese espaciado; un radio aislado de 11 px no obliga a crear un token.
