# Checklist de Auditoría Pre-Defensa — Capítulo III (3.1 a 3.7)

El agente debe verificar **todos** los controles siguientes antes de considerar finalizado el Capítulo III. Cualquier fallo en un control marcado como **[BLOQUEANTE]** debe corregirse o reportarse explícitamente al tesista.

---

- [ ] El Capítulo III renderizado ocupa **25–30 páginas**, incluidas las tablas y figuras integradas al capítulo.

## A. Estructura Institucional y Continuidad con el Perfil
- [ ] **[BLOQUEANTE]** Están presentes y en orden exacto las secciones `3.1`, `3.2`, `3.3`, `3.4` (`3.4.1`, `3.4.2`, `3.4.3`, `3.4.4`, `3.4.5`), `3.5`, y la decisión documentada de `*3.6` y `*3.7`.
- [ ] **[BLOQUEANTE]** El contenido amplía sustancialmente el Perfil de Tesis en estructura, profundidad teórica y reproducibilidad sin contradecir lo aprobado.
- [ ] **[BLOQUEANTE]** El tiempo verbal distingue acciones ejecutadas con evidencia y acciones previstas en el protocolo.

## B. Coherencia Vertical (Cap. I ↔ Cap. II ↔ Cap. III)
- [ ] **[BLOQUEANTE]** El 100% de los Objetivos Específicos del Capítulo I tiene parámetros de evaluación medibles en `3.5`.
- [ ] **[BLOQUEANTE]** Las variables, hipótesis y definiciones conceptuales usadas en `3.4`, `3.5` y `3.7` coinciden exactamente con los Capítulos I y II.
- [ ] **[BLOQUEANTE]** No se introducen resultados concluyentes ni discusión propia de los Capítulos IV y V dentro del Capítulo III.

## C. Evidencia Real del Proyecto y Cero Alucinación
- [ ] **[BLOQUEANTE]** Todas las versiones de software, modelos de hardware, scripts de prueba y datasets citados en `3.2`, `3.3`, `3.4.5`, `3.5` y `3.6` fueron verificados en archivos reales del repositorio.
- [ ] **[BLOQUEANTE]** Ningún dato (fechas, $N$, $n$, valores $p$, $\alpha$, $CVR$, $V$ de Aiken, métricas) fue inventado.
- [ ] **[BLOQUEANTE]** Todo dato faltante está etiquetado explícitamente con `[DATO PENDIENTE DE VERIFICACIÓN: ...]` y resumido en el Informe de Brechas.
- [ ] **[BLOQUEANTE]** Toda ruta de imagen o figura referenciada existe en el proyecto (o está marcada explícitamente como pendiente de generación).

## D. Rigor Metodológico Punto por Punto
- [ ] `3.1` especifica fechas exactas (inicio–fin) y ubicación física/institucional/entorno concreta.
- [ ] `3.2` clasifica hardware, software, instrumentos y datasets con propósito técnico claro (sin relleno trivial).
- [ ] `3.3` distingue método científico de metodología de desarrollo/ingeniería y detalla fases reproducibles.
- [ ] `3.4.1` declara y justifica enfoque, tipo/finalidad, alcance/nivel y diseño sin contradicciones.
- [ ] `3.4.2` y `3.4.3` presentan criterios observables y verificables; `3.4.3` NO son meras negaciones mecánicas de `3.4.2`.
- [ ] `3.4.4` define unidad de análisis, población (sin definición circular), muestreo, fórmula o 5 criterios de selección de caso, tipo de generalización (estadística vs. analítica) y límites de validez externa.
- [ ] `3.4.5` distingue técnica vs. instrumento e incluye validez/confiabilidad/calibración o rigor cualitativo y ética.
- [ ] `3.5` incluye tabla de operacionalización completa (definición conceptual, operacional, dimensiones, indicadores, escala, umbral, prueba).
- [ ] `*3.6` describe pipeline completo de depuración, codificación, herramientas con rol específico y análisis descriptivo/temático.
- [ ] `*3.7` (si aplica) incluye factores/niveles/réplicas/aleatorización, $H_0/H_1$, $\alpha$, pruebas de supuestos (normalidad/homocedasticidad) y ruta paramétrica/no paramétrica coherente con el nivel de medición.

## E. Normas APA 7ª Edición
- [ ] **[BLOQUEANTE]** Todas las citas en el texto cumplen APA 7 y tienen entrada correspondiente en el listado de referencias.
- [ ] **[BLOQUEANTE]** Todas las tablas llevan `**Tabla X**`, título en cursiva arriba y `*Nota.*` al pie, y son referidas en el texto.
- [ ] **[BLOQUEANTE]** Todas las figuras llevan `**Figura X**`, título en cursiva arriba y `*Nota.*` al pie, y son referidas en el texto.
- [ ] Ecuaciones escritas en LaTeX claro con definición de variables.
