# Población, Muestra y Criterios de Selección (3.4.2, 3.4.3 y 3.4.4)

Guía estricta para redactar sin observaciones de jurado los apartados de criterios de inclusión/exclusión y la delimitación poblacional y muestral tanto en estudios cuantitativos como en estudios de caso de ingeniería.

---

## 1. Criterios de Inclusión, Exclusión y Eliminación (3.4.2 y 3.4.3)

- **Criterios de inclusión (3.4.2):** Características específicas, observables y verificables que **deben estar presentes** en cada unidad de análisis para ser admitida en el estudio (alineadas al problema y delimitación temporal/espacial).
- **Criterios de exclusión (3.4.3):** Características cuya existencia **obliga a no incluir** una unidad aun cuando cumpla con los criterios de inclusión, porque introducirían sesgo, contaminación de datos o invalidez metodológica.
  - **Regla anti-error:** Nunca redactar los criterios de exclusión como simples opuestos literales de los criterios de inclusión.
- **Criterios de eliminación (sub-bloque dentro de 3.4.3 si aplica):** Condiciones que surgen **durante la ejecución** del estudio o prueba y obligan a retirar una unidad ya admitida (ej. pérdida de conexión prolongada > umbral, fallo de sensor, cuestionarios con > 15% de ítems sin respuesta, corrupción de archivo de telemetría).

---

## 2. Población y Muestra en Investigación Cuantitativa (3.4.4)

### 2.1 Definiciones Base
- **Unidad de análisis (unidad de estudio):** Elemento mínimo concreto sobre el cual se ejecuta la medición (individuo, dispositivo, transacción, ciclo de control, petición HTTP, lote de imágenes, módulo de código).
- **Población ($N$):** Conjunto total delimitado de unidades que comparten especificaciones comunes en el tiempo y espacio definidos (Selltiz et al., 1980; Hernández-Sampieri et al., 2014).
  - *Población finita:* Se conoce el tamaño exacto $N$.
  - *Población infinita:* No se conoce $N$ o es suficientemente grande (convencionalmente $> 100\,000$ unidades).
- **Muestra ($n$):** Subconjunto representativo extraído de la población mediante un procedimiento explícito.
- **Censo poblacional ($n = N$):** Válido y recomendable cuando la población es pequeña y completamente accesible; debe justificarse explícitamente sin aplicar fórmulas de reducción innecesarias.

### 2.2 Fórmulas de Cálculo del Tamaño Muestral

#### A. Fórmula de Cochran para población infinita ($N$ desconocida)
$$n_0 = \frac{Z^2 \cdot p \cdot q}{e^2}$$

#### B. Fórmula de Cochran con corrección para población finita ($N$ conocida)
$$n = \frac{N \cdot Z^2 \cdot p \cdot q}{(N - 1) \cdot e^2 + Z^2 \cdot p \cdot q}$$

Donde:
- $n$: Tamaño de la muestra requerida.
- $N$: Tamaño de la población conocida.
- $Z$: Valor crítico de la distribución normal estándar según nivel de confianza ($90\% \Rightarrow Z = 1.645$; $95\% \Rightarrow Z = 1.96$; $99\% \Rightarrow Z = 2.576$). Elegir el nivel de confianza según el objetivo y el diseño, y dejarlo preespecificado.
- $p$: Proporción esperada del atributo ($p = 0.50$ cuando no existen antecedentes previos, maximizando la varianza).
- $q = 1 - p$: Proporción complementaria.
- $e$: Margen de error máximo aceptable expresado en proporción decimal (usualmente $e = 0.05$).

#### C. Fórmula para promedio poblacional (variable cuantitativa continua)
- Población infinita: $n_0 = \frac{Z^2 \cdot s^2}{e^2}$
- Población finita: $n = \frac{N \cdot Z^2 \cdot s^2}{(N - 1) \cdot e^2 + Z^2 \cdot s^2}$ (donde $s^2$ es la varianza muestral estimada mediante estudio piloto o literatura previa).

#### D. Reglas de selección de fórmula según tipo de estudio
- **Cochran:** Apta para encuestas con población finita o infinita (proporciones o medias).
- **Yamane / Krejcie & Morgan:** Útiles únicamente para encuestas en poblaciones finitas; **NO aptas para diseños experimentales**.
- **Fórmula de Green:** Específica para análisis de regresión múltiple en función del número de predictores ($k$).
- **Análisis de Potencia Estadística (Cohen, 1988 / G*Power):** **Estándar recomendado para diseños experimentales** ($t$-test, ANOVA, correlación, regresión), fijando error Tipo I ($\alpha$), potencia estadística ($1 - \beta \ge 0.80$) y tamaño del efecto esperado ($d$, $f$ o $r$).

### 2.3 Tipos de Muestreo
- **Probabilístico** (requiere marco muestral y permite generalización estadística):
  - *Aleatorio simple:* Cada elemento tiene igual probabilidad de selección.
  - *Sistemático:* Selección cada intervalo $k = N / n$ a partir de un arranque aleatorio.
  - *Estratificado:* División en estratos homogéneos (ej. roles, tamaños de empresa) y asignación proporcional.
  - *Por conglomerados:* Selección aleatoria de grupos naturales.
- **No probabilístico** (sin extrapolación estadística automática; exige justificación metodológica):
  - *Intencional / por criterio / teórico:* Selección deliberada por valor informativo o perfil técnico.
  - *Por cuotas:* Representación proporcional de subgrupos predefinidos sin selección aleatoria interna.
  - *Por conveniencia:* Casos disponibles; debe declararse con transparencia junto con sus limitaciones de validez externa.

---

## 3. Población y Muestra en Estudios de Caso e Ingeniería de Software (Marco de 5 Pasos)

Cuando el objeto de estudio es un **sistema de software, prototipo, arquitectura, herramienta o proceso técnico** y no un gran conjunto de personas, aplicar mecánicamente fórmulas de encuestas es un error grave. Basado en Pérez Rios (2026), Baltes y Ralph (2022), Wohlin et al. (2024), Runeson y Höst (2009), Yin (2018) y Eisenhardt (1989):

### 3.1 Reformulación Epistemológica
- **Población = Dominio de fenómenos/artefactos:** Clase de sistemas, arquitecturas, procesos u organizaciones a los que los hallazgos son potencialmente aplicables, definida por **características técnicas observables** (arquitectura, escala, contexto de despliegue, dominio funcional).
- **Muestra = Caso(s) seleccionado(s) intencionalmente (muestreo teórico / intencional):** Seleccionado por su capacidad estructural de revelar el fenómeno o validar el mecanismo propuesto.
- **Generalización = Analítica (no estadística):** Se generaliza hacia proposiciones teóricas, principios de diseño o clases de sistemas con características estructurales análogas.

### 3.2 Los 5 Criterios Obligatorios para Justificar la Selección del Caso
1. **Representatividad estructural:** Posee los componentes y capas típicos del dominio declarado.
2. **Complejidad suficiente y acotada:** Suficientemente complejo para manifestar el problema, pero manejable para verificación rigurosa.
3. **Documentación y trazabilidad verificable:** Permite auditoría y recolección de evidencia objetiva.
4. **Relevancia para el fenómeno:** Exhibe directamente las condiciones o desafíos de las preguntas de investigación.
5. **Condiciones controladas o declaradas:** Supuestos, restricciones de diseño y parámetros operativos explícitamente documentados.

### 3.3 Procedimiento Operativo de 5 Pasos para Redactar 3.4.4 en Ingeniería
1. **Definir el dominio de interés** en términos de atributos observables (NO circularmente).
2. **Documentar criterios explícitos de inclusión y exclusión** del caso (enlazados a 3.4.2 y 3.4.3).
3. **Justificar el tipo de diseño y muestreo** (caso representativo, crítico, extremo o múltiple; si hubo conveniencia, declararla y argumentar validez estructural).
4. **Declarar la vía de generalización** (generalización analítica o transferibilidad contextual).
5. **Delimitar explícitamente los límites de validez externa** (en qué tipos de sistemas o contextos *no* se garantiza el mismo comportamiento).

### 3.4 Los 5 Errores Eliminatorios de Jurado que el Agente Debe Evitar
1. Omitir la justificación de por qué se eligió ese caso o muestra.
2. Definir la población de forma circular (*"sistemas similares al sistema X estudiado"*).
3. Confundir generalización estadística con generalización analítica.
4. Omitir los límites de validez externa (afirmar que el sistema *"es efectivo en general"* sin declarar condiciones de borde).
5. Usar muestreo por conveniencia oculto o aplicar fórmulas cuantitativas sin coherencia con el diseño.
