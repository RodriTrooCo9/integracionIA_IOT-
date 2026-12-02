#### 2.2.1.2 Dinámica térmica y control PID

##### Lazo de control realimentado y comparación con control On/Off

En la regulación térmica de espacios cerrados, el control en lazo cerrado (*feedback*) ajusta continuamente la energía aportada o extraída en función de la desviación respecto a una referencia. Dado un valor de consigna (*setpoint*) $r(t)$ y la variable de proceso medida $y(t)$, el controlador opera sobre el error $e(t) = r(t) - y(t)$ para generar una acción de control $u(t)$ que compense tanto la dinámica de la planta como las perturbaciones externas $d(t)$ (Ogata, 2010).

En contraste, el control de dos posiciones (*On/Off*) con banda de histéresis $\Delta h$ conmuta el actuador al máximo cuando $e(t) > \Delta h/2$ y lo desactiva cuando $e(t) < -\Delta h/2$. En plantas térmicas con inercia capacitiva y retardo de transporte, esta conmutación discreta induce una **oscilación límite** sostenida alrededor de la referencia, cuya amplitud supera $\Delta h$ por el sobreimpulso térmico acumulado tras el apagado (Åström & Hägglund, 1995). Dicha oscilación degrada la estabilidad microclimática y acelera el desgaste electromecánico de relés y actuadores por ciclos frecuentes de conmutación.

##### Modelado de la planta térmica de invernadero como sistema FOPDT

Para el análisis y la síntesis de controladores, la dinámica térmica dominante de un invernadero se aproxima mediante un modelo lineal de primer orden con tiempo muerto (**FOPDT**, *First-Order Plus Dead Time*), cuya función de transferencia relaciona la variación de temperatura interna $Y(s)$ con la señal de control $U(s)$ (Åström & Hägglund, 1995; Ogata, 2010):

$$G(s) = \frac{Y(s)}{U(s)} = \frac{K\, e^{-\theta s}}{\tau s + 1} \tag{1}$$

Cada parámetro de la ecuación (1) posee un significado físico directo:

- **Ganancia estática ($K$):** cambio de temperatura en estado estacionario por unidad de esfuerzo de control ($\Delta y_{ss} / \Delta u$), determinado por la potencia nominal de los actuadores y las pérdidas térmicas hacia el exterior.
- **Constante de tiempo ($\tau$):** inercia térmica del recinto (razón entre capacidad calorífica efectiva y conductancia térmica global); define el tiempo requerido para alcanzar el 63,2 % de la respuesta final ante un escalón.
- **Tiempo muerto ($\theta$):** retardo de transporte entre la activación del actuador y el inicio de una variación medible en el sensor, debido a la convección del aire, la inercia del elemento calefactor y la respuesta de la sonda.

La razón adimensional $\theta / \tau$ mide la dificultad de control: al incrementarse, se reduce el margen de fase y se requieren sintonías más conservadoras para evitar oscilaciones (Åström & Hägglund, 1995; Skogestad, 2003).

##### Controlador PID y técnicas de sintonía

El controlador Proporcional-Integral-Derivativo (**PID**) combina tres acciones sobre el error. En sus formas continua ideal (ISA) y paralela, la ley de control es (Åström & Hägglund, 1995; Ogata, 2010):

$$u(t) = K_p \left[ e(t) + \frac{1}{T_i} \int_{0}^{t} e(\xi)\, d\xi + T_d \frac{de(t)}{dt} \right] = K_p\, e(t) + K_i \int_{0}^{t} e(\xi)\, d\xi + K_d \frac{de(t)}{dt} \tag{2}$$

donde $K_p$ es la ganancia proporcional, $T_i$ el tiempo integral ($K_i = K_p / T_i$) y $T_d$ el tiempo derivativo ($K_d = K_p T_d$). Físicamente, la **acción proporcional (P)** responde de inmediato al error presente, reduciendo el tiempo de levantamiento pero dejando un error residual (*offset*) en plantas tipo 0; la **acción integral (I)** acumula el error histórico hasta anular el error estacionario ($e_{ss} \to 0$) ante perturbaciones sostenidas, aunque introduce atraso de fase; y la **acción derivativa (D)** anticipa la tendencia del error mediante su tasa de cambio, aportando amortiguamiento y reduciendo el sobreimpulso, aunque amplifica el ruido de alta frecuencia (Ogata, 2010).

Para sintonizar $(K_p, T_i, T_d)$ en sistemas FOPDT destacan cuatro enfoques:

1. **Ziegler-Nichols (1942):** reglas empíricas de lazo abierto (curva de reacción) y lazo cerrado (ganancia última $K_u$ y periodo último $T_u$) orientadas a una razón de decaimiento de un cuarto; suelen resultar agresivas y oscilatorias en procesos térmicos con retardo.
2. **Cohen-Coon (1953):** extiende la sintonía de lazo abierto incorporando explícitamente la razón $\theta / \tau$ para mejorar el rechazo a perturbaciones cuando el tiempo muerto es significativo.
3. **IMC / SIMC de Skogestad (2003):** método analítico derivado del Control por Modelo Interno que parametriza el controlador mediante una única constante de tiempo deseada en lazo cerrado $\tau_c$:

$$K_p = \frac{1}{K} \frac{\tau}{\tau_c + \theta}, \qquad T_i = \min\big(\tau,\; 4(\tau_c + \theta)\big) \tag{3}$$

equilibrando sistemáticamente velocidad de respuesta, robustez y suavidad del mando (Skogestad, 2003).
4. **Optimización bayesiana con Optuna / TPE:** ante no linealidades, saturaciones o criterios múltiples, las ganancias $\boldsymbol{\phi} = (K_p, K_i, K_d)$ se obtienen minimizando una función de costo multiobjetivo $J(\boldsymbol{\phi})$ que pondera error de seguimiento, sobreimpulso y desgaste de actuadores. El algoritmo **TPE** (*Tree-structured Parzen Estimator*) modela densidades condicionales $p(\boldsymbol{\phi} \mid J < J^*)$ y $p(\boldsymbol{\phi} \mid J \ge J^*)$ para maximizar la mejora esperada (Bergstra et al., 2011) dentro de arquitecturas *define-by-run* como Optuna (Akiba et al., 2019).

##### Implementación digital e industrial en sistemas térmicos

La implementación en microcontroladores discretiza la ecuación (2) con un periodo de muestreo $T_s$ adecuado frente a $\tau$ y $\theta$. Para evitar el *derivative kick* ante saltos en la consigna $r[k]$, la acción derivativa se evalúa exclusivamente sobre la variable de proceso filtrada $y_f[k]$ (Åström & Hägglund, 1995):

$$u_P[k] = K_p\, e[k], \qquad u_I[k] = u_I[k-1] + K_i\, T_s\, e[k], \qquad u_D[k] = -K_d \frac{y_f[k] - y_f[k-1]}{T_s} \tag{4}$$

Cuando la salida cruda $u_{\text{raw}}[k]$ excede los límites físicos $[u_{\min}, u_{\max}]$, la integración continua provoca *integral windup* y sobreimpulsos prolongados. Esto se evita mediante **anti-windup por *clamping* condicional**, congelando $u_I[k]$ mientras $u_{\text{raw}}[k]$ esté saturado y $e[k]$ mantenga el mismo signo que la saturación (Åström & Hägglund, 1995).

Para el control térmico bidireccional se emplea una estrategia en **rango partido (*split-range*)** sobre una señal normalizada $u[k] \in [-u_{\max}, +u_{\max}]$: valores positivos ($u > 0$) modulan la calefacción mediante ventana de tiempo proporcional en relés de estado sólido (**SSR**), mientras que valores negativos ($u < 0$) comandan la extracción de aire mediante modulación por ancho de pulso (**PWM**), con una banda muerta opcional alrededor de cero para impedir la operación simultánea.

El lazo se integra en una **arquitectura en cascada** (Ogata, 2010): un lazo interno rápido en el nodo embebido regula la temperatura local ante perturbaciones inmediatas, subordinado a un lazo externo supervisor que actualiza las consignas según criterios fenológicos o psicrométricos. Finalmente, para proteger la acción derivativa frente a ruido y lecturas espurias, la medición se filtra en dos etapas: un **filtro de Hampel / mediana móvil** que reemplaza valores atípicos cuando $|y[k] - m_k| > \gamma \cdot 1{,}4826\,\text{MAD}_k$ (Pearson, 2002), seguido de un **promedio móvil exponencial (EMA)**:

$$y_f[k] = \alpha\, y_{\text{Hampel}}[k] + (1 - \alpha)\, y_f[k-1], \qquad \alpha \in (0, 1] \tag{5}$$

##### Indicadores clásicos de desempeño dinámico y desgaste

La evaluación del lazo cerrado combina métricas temporales ante escalón, criterios integrales y variación del mando (Ogata, 2010; Skogestad, 2003):

- **Métricas temporales:** tiempo de levantamiento ($t_r$), tiempo de asentamiento ($t_s$), sobreimpulso máximo ($M_p$) y error en estado estacionario ($e_{ss}$).
- **Criterios integrales de error:** evalúan el desempeño acumulado en el horizonte $T$:

$$\text{IAE} = \int_{0}^{T} |e(t)|\, dt, \qquad \text{ISE} = \int_{0}^{T} e(t)^2\, dt, \qquad \text{ITAE} = \int_{0}^{T} t\, |e(t)|\, dt \tag{6}$$

- **Variación total de la señal de control ($TV_u$):** cuantifica el esfuerzo acumulado y el desgaste potencial de los actuadores en tiempo discreto (Skogestad, 2003):

$$TV_u = \sum_{k=1}^{N} \big|u[k] - u[k-1]\big| \tag{7}$$

Estos fundamentos matemáticos sustentan la estrategia de regulación térmica del prototipo propuesto para el cultivo de papa (*Solanum tuberosum*) bajo invernadero, permitiendo modelar la dinámica térmica del recinto, sintonizar el controlador PID discreto en rango partido y evaluar la estabilidad frente al desgaste de actuadores en una arquitectura en cascada.

---

## Referencias verificadas de la sección (APA 7)

Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining*, 2623–2631. https://doi.org/10.1145/3292500.3330701

Åström, K. J., & Hägglund, T. (1995). *PID controllers: Theory, design, and tuning* (2nd ed.). Instrument Society of America.

Bergstra, J., Bardenet, R., Bengio, Y., & Kégl, B. (2011). Algorithms for hyper-parameter optimization. *Advances in Neural Information Processing Systems*, 24, 2546–2554.

Cohen, G. H., & Coon, G. A. (1953). Theoretical consideration of retarded control. *Transactions of the ASME*, 75(5), 827–834.

Ogata, K. (2010). *Modern control engineering* (5th ed.). Prentice Hall.

Pearson, R. K. (2002). Outliers in process modeling and identification. *IEEE Transactions on Control Systems Technology*, 10(1), 55–63. https://doi.org/10.1109/87.974338

Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. *Journal of Process Control*, 13(4), 291–309. https://doi.org/10.1016/S0959-1524(02)00062-8

Ziegler, J. G., & Nichols, N. B. (1942). Optimum settings for automatic controllers. *Transactions of the ASME*, *64*(8), 759–765. https://doi.org/10.1115/1.4019264
