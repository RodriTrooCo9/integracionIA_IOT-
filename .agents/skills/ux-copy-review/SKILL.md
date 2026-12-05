---
name: ux-copy-review
description: Use when interface actions, labels, helper text, empty states, errors, loading messages, or success confirmations are ambiguous or inconsistent.
---

# UX copy review

Revisa el texto de la tarea completa en solo lectura. La claridad debe conservar la verdad del producto, especialmente en resultados científicos y órdenes a dispositivos.

## Pasos

1. Lee público, voz y terminología del contexto; marca lo desconocido. Carga `impeccable:impeccable` y los criterios de `clarify` cuando estén disponibles.
2. Sigue llegada, acción, carga, resultado y recuperación. Comprueba CTAs con verbo/objeto, etiquetas persistentes, ayudas oportunas y coherencia entre páginas.
3. Contrasta mensajes con el estado real del endpoint. Distingue petición recibida, orden publicada, recepción por dispositivo y ejecución confirmada. No conviertas una simulación, estimación o recomendación en un resultado medido.
4. Revisa vacío inicial, ausencia de resultados, permisos, carga, error de validación/red y éxito. Cada mensaje debe aclarar lo ocurrido y la siguiente acción disponible, sin prometer tiempos o causas desconocidas.
5. Propón texto breve y concreto en el idioma del producto, conservando términos técnicos necesarios. No reescribas copy legal, cifras académicas o afirmaciones factuales sin autorización/evidencia.
6. Cita archivo:línea y estado; verifica nombres accesibles coherentes con las etiquetas visibles y espacio para texto largo. Sin navegador, deja ajuste visual y anuncios pendientes.

## Checklist

- [ ] Los CTAs explican el resultado y las etiquetas no dependen del placeholder.
- [ ] Los estados de carga, vacío, error y éxito tienen recuperación honesta.
- [ ] El mensaje coincide con la confirmación real de la API.
- [ ] Simulación, datos reales y métricas científicas no se confunden.
- [ ] Terminología, idioma, nombres accesibles y tono son consistentes.
- [ ] Texto legal y afirmaciones protegidas permanecen intactos.

## Salida

`P0/P1/P2 | archivo:línea | Estado y texto actual | Confusión/impacto | Texto propuesto | Evidencia factual | Verificación`

P0: información falsa que impide una decisión esencial; P1: acción o estado importante ambiguo; P2: redacción o consistencia local. Propuestas dependientes de contexto desconocido se marcan como condicionales.

Ejemplo: si solo se confirma publicación MQTT, proponer «Orden publicada. Aplicación en el nodo pendiente de confirmación», nunca «Configuración aplicada». Cierra con términos que preservar y pendientes; no modifiques archivos como parte de la revisión.
