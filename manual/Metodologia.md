# Metodología y límites

FINOVA separa los datos observados de los supuestos y las decisiones. Un resultado financiero no es una predicción cierta ni una recomendación profesional certificada.

## Motores financieros

- Valor presente y futuro: capitalización y descuento coherentes con tasa nominal, frecuencia y horizonte. Ahorro: aportes vencidos; la sensibilidad modifica aporte y tasa.
- Crédito: cronogramas francés, alemán y americano; interés por período, reducción de principal, saldo y pagos. Los períodos de gracia y residuales requieren revisar sus condiciones contractuales.
- VAN: suma del valor presente de flujos incrementales y residual menos inversión inicial. CAPM extendido: Ke = rf + beta × ERP + prima país. WACC pondera Ke y el costo efectivo de deuda después de impuestos según los pesos ingresados. El servicio de deuda no se resta de los flujos descontados con WACC; se estudia por separado mediante DSCR. La tasa manual exige un criterio documentado. TIR puede ser ambigua con múltiples cambios de signo.
- Estados: análisis horizontal de cambios absolutos/relativos, vertical de composición, razones financieras, DuPont, orígenes y aplicaciones y proyecciones. Datos incompletos pueden impedir cálculos. Los fondos por diferencias de balances no constituyen un estado formal de flujos de efectivo. El proforma depende de supuestos y no sustituye contabilidad.
- Monte Carlo: variaciones aleatorias de ingresos, gastos y tasa, con correlación especificada; semilla reproducible. La proporción de VAN negativo es condicional al modelo, no una frecuencia empírica. Buscar objetivo y optimización financiera evalúan alternativas bajo los límites indicados.

## Operación empresarial

Maximiza Σ(precio − costo variable) × cantidad − costos fijos. El presupuesto limita los costos variables; el modelo agrega mínimos de contrato, máximos de capacidad/demanda, metas de ingresos y consumos compartidos. Simplex de dos fases resuelve el problema continuo; ramificación resuelve cantidades enteras, con límite de tiempo y nodos. Hasta 40 productos, 30 recursos y seis productos con descuentos simultáneos. Los descuentos se aplican a todas las unidades cuando se alcanza el umbral; no son tramos marginales. La solución es óptima únicamente cuando el motor lo indica. Los escenarios de períodos son independientes; el modelo de reinversión es una hipótesis distinta. La comparación de insumos utiliza la cotización más reciente registrada y el menor costo de esa fecha; no estima automáticamente costos logísticos ni precios en vivo.

## Inteligencia predictiva

El modelo anual Ridge se compara con un referente ingenuo mediante validación temporal. El modelo de demanda diaria utiliza observaciones anteriores y compara promedio de calendario con última observación, mediante error absoluto medio. Excluye registros marcados como agotados; otros casos de demanda censurada pueden permanecer. Un día faltante no equivale a cero. Solo se deben declarar eventos conocidos antes del pronóstico. El aprendizaje utiliza datos disponibles en orden cronológico; la reutilización de predicciones antiguas como datos reales no es una práctica válida. Un pronóstico no implica causalidad y requiere suficiente historial. Los modelos no usan un LLM externo para inventar cifras; los prompts son material opcional para análisis externo y pueden contener información que el usuario debe anonimizar antes de compartir.

## Monedas, persistencia y validación

El tipo indicativo externo depende de disponibilidad y cobertura del proveedor. Los bancos y proveedores se registran manualmente; la app no raspa tiendas ni obtiene tasas bancarias en vivo. La moneda del libro es única; el cambio empresarial es gerencial a tasa única. No garantiza cumplimiento de normas contables de reexpresión. Los XLSX se procesan en el navegador; máximo 20 MB de archivo, 10.000 filas y 101 columnas por hoja. El archivo de intercambio conserva entradas; las hojas de resultados son instantáneas. Los controles auxiliares del Excel no reemplazan la validación en la aplicación.

## Procedencia

Las 15 empresas integrales y dos casos operativos son demostraciones sintéticas. Los datos históricos, supuestos, cotizaciones y proyectos no son observaciones de entidades reales. La ampliación operativa refleja las discusiones del 27 de noviembre de 2026: presupuesto limitado, demanda, mínimos, precios variables, recursos, descuentos y estacionalidad. Los ejercicios de referencia se contrastaron con la Unidad 6 y el Excel de clase. No se incluyen las transcripciones privadas ni los archivos docentes en el paquete distribuible.

## Pronóstico diario y selección de modelos

Los cuatro candidatos son última observación, media de siete observaciones, promedio por calendario/eventos y regresión Ridge con tendencia y variables cíclicas de calendario. Se comparan en las mismas fechas históricas (hasta 28 observaciones de validación por producto), utilizando solo datos anteriores a cada fecha. Los registros agotados se excluyen. La regresión utiliza hasta 365 observaciones válidas por ajuste y penalización fija de 3 en los coeficientes distintos del intercepto. Los percentiles 10 y 90 de los residuos de validación se suman al pronóstico para construir un rango descriptivo: no garantiza cobertura futura ni es una banda de confianza calibrada. El MAE del método seleccionado puede ser optimista al haber utilizado esas mismas fechas para elegirlo. Los precios futuros no se inventan; se emplean fechas y eventos conocidos. La transferencia al plan conserva el máximo existente si es más restrictivo; se bloquea si el nuevo máximo es inferior al mínimo contractual.
