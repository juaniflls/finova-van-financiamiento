# Manual de usuario | FINOVA

## 1. Espacio empresarial

Inicio muestra el nombre, la moneda y los análisis disponibles. Configure Empresa y Excel antes de incorporar datos propios. Puede utilizar herramientas independientes sin estados financieros completos. Para cambiar de análisis utilice el menú lateral; Volver conserva la ubicación anterior. La opción Pantalla completa es apropiada para mostrar resultados. Ayuda contiene el manual contextual y el buscador de temas.

## 2. Excel: captura, revisión y conservación

1. Seleccione el primer año histórico y número de años (1–30), y el horizonte de inversión (1–15), o abra la plantilla incluida. Los años históricos son editables; manténgalos en orden creciente. Flujos contiene 15 filas preparadas: registre únicamente las correspondientes al horizonte del proyecto.
2. En Empresa escriba nombre, país, actividad, fuente, moneda y escala. Seleccione monedas por nombre completo; las tasas porcentuales se expresan como 10 para 10 %. La escala de miles/millones solo aplica a Estados. Los demás importes están en unidades monetarias.
3. Revise Preparacion y Diccionario. Los fondos azules identifican entradas; las columnas explicativas contienen orientación. Las hojas Control_estados y Control_operativo tienen fórmulas auxiliares para revisar cuadre, margen por unidad y plan actual. Los controles se actualizan en Excel al recalcular.
4. En Estados seleccione categorías contables del desplegable. Agregue subcuentas, pero no subtotales que las dupliquen. Escriba 0 cuando un valor conocido es cero y deje en blanco lo desconocido. La depreciación acumulada es negativa.
5. En Proyecto y Flujos use importes incrementales del proyecto antes del servicio de deuda. La moneda vacía en Proyecto hereda la empresarial. No confunda costos de toda la empresa con costos de la inversión.
6. En Produccion registre presupuesto, costos fijos y período. En Productos agregue precio, costo, mínimos contratados, máximos y plan actual. Los descuentos requieren umbral entero y costo descontado. Recursos y Consumos relacionan insumos y disponibilidad. Ventas_historicas admite una fila por producto y fecha; use fecha AAAA-MM-DD y marque agotamientos.
7. Presupuestos permite registrar un capital distinto y cambios porcentuales de precios/costos por período. Cotizaciones_insumos permite registrar proveedor, fecha y costo por unidad de recurso. Bancos permite comparar tasas destino/origen y comisiones en destino. No son cotizaciones en vivo.
8. Guarde como XLSX. Importe con Empresa y Excel. La app reconoce las hojas FINOVA, comprueba tipos, categorías y restricciones, y muestra una confirmación antes de reemplazar la empresa. Puede eliminar hojas opcionales completas, pero conserve la hoja Empresa y los encabezados de las hojas que utilice. No se admite interpretación automática de cualquier formato contable de terceros: clasifique previamente las cuentas en la plantilla. No importa resultados anteriores como datos; recalcule.
9. Exporte Guardar Excel antes de cambiar de empresa. La exportación conserva entradas y agrega resultados calculados disponibles. Las hojas de resultados son valores de una corrida, salvo los controles de captura que contienen fórmulas.

## 3. Rutas por necesidad

| Necesidad | Entradas mínimas | Ruta | Resultado |
|---|---|---|---|
| ¿Cómo está la empresa? | Estados por año | Estados financieros → Diagnóstico | Indicadores y advertencias |
| ¿Qué cambió? | Dos períodos comparables | Horizontal y vertical | Variaciones y estructura |
| ¿Por qué cambia el ROE? | Ventas, utilidad, activos, patrimonio | DuPont | Margen, rotación, apalancamiento |
| ¿Vale la pena invertir? | Proyecto, flujos y tasa | Inversiones | VAN, TIR, WACC, DSCR |
| ¿Qué riesgo asume? | Proyecto evaluable, dispersión, correlación | Monte Carlo | Probabilidad simulada, percentiles |
| ¿Cómo mejorar un proyecto? | Proyecto y límites de modificación | Optimización | Alternativas, buscar objetivo |
| ¿Qué producir/vender? | Productos, costos, precio, presupuesto | Producción · Solver | Mezcla óptima, restricciones y holguras |
| ¿Qué pasa con cambios diarios? | Plan y Presupuestos | Escenarios operativos avanzados | Comparación sin modificar el plan |
| ¿Cómo cambian costos de materiales? | Recursos, consumos, cotizaciones | Comparar costo de insumos | Estimación de costo parcial por producto |
| ¿Cuánto podría vender? | Historial diario, fecha futura | Pronóstico de demanda | Cantidades estimadas, error temporal |
| ¿Cuánto pagaré por un crédito? | Principal, plazo, tasa y frecuencia | Créditos | Cuota, intereses, amortización |
| ¿Cuánto acumularé? | Aporte, tasa, horizonte | Valor del dinero y ahorro | Valor futuro y sensibilidad |
| ¿Cómo evoluciona la empresa? | Historia anual suficiente | Inteligencia financiera → Proforma | Pronóstico y transferencia confirmada |
| ¿Qué banco ofrece mejor conversión? | Cotizaciones para el mismo par | Monedas | Equivalencias y monto neto |

## 4. Recorrido recomendado de demostración

Cargue Mercado Cedro para una exposición centrada en decisiones operativas. En Inicio observe diagnóstico y VAN. En Producción · Solver calcule el plan, compare capital utilizado y holguras, consulte ventas históricas y pronostique el evento Black Friday. Pruebe escenarios de capital, precios y costos y compare el resultado sin tocar el plan. Para costos de ingredientes cambie a Panadería Trigal; en Escenarios operativos avanzados compare cotizaciones y recursos. Para un caso de inversión no viable cargue Nébula y evalúe sensibilidad y alternativas. Termine exportando un Excel y reimportándolo.

## 5. Controles y decisiones responsables

La moneda de consulta no altera los registros. Convertir empresa reexpresa los importes a una tasa única previa confirmación; no equivale a conversión contable histórica. Los pronósticos no garantizan ventas y no prueban causalidad. Los costos de insumos cotizados pueden excluir otros costos; no se sustituyen automáticamente los costos completos. Las restricciones de capacidad deben representar límites reales. El motor identifica si la solución es óptima, factible con límite o inviable. No confíe en un indicador aislado. Conserve versiones del libro de origen y valide los resultados con el responsable de la empresa.

## 6. Nueva navegación de trabajo

### Empresa y Excel

- **Empresa**: revise identificación, sector, moneda y escala. Pulse Aplicar perfil.
- **Excel**: descargue una plantilla si empieza de cero, abra un libro ya completado o guarde el trabajo actual. No son tres formatos distintos; cada acción corresponde a un momento diferente. Los años de la plantilla son opcionales y no modifican los de un libro importado.
- **Analizar**: muestra qué estudios tienen datos suficientes o requieren revisión. Puede ejecutar los análisis disponibles sin completar módulos ajenos a su objetivo.

### Producción · Solver

1. Datos del plan: seleccione período, capital, costos fijos y productos. Ingrese los mínimos contratados y máximos vendibles solo cuando apliquen.
2. Recursos: registre capacidades y consumos por producto si existen restricciones adicionales.
3. Solver y resultados: calcule, revise el resultado, las cantidades y las holguras; vuelva a calcular tras cambiar datos.
4. Demanda: agregue observaciones diarias, seleccione una fecha futura y ejecute la validación. Revise los cuatro métodos y su MAE. Puede aplicar las estimaciones como máximos vendibles, sin elevar un límite existente ni incumplir un mínimo contratado.
5. Escenarios: compare capital, costos y precios; no alteran el plan base automáticamente.

### Inteligencia financiera

El modelo anual se evalúa frente a una referencia ingenua. El modelo diario compara última observación, media reciente, calendario/eventos y Ridge con calendario y tendencia. Se utiliza validación cronológica. Los errores mostrados sirven para seleccionar el método; no son una validación externa posterior a la selección. Los rangos residuales son orientativos, no intervalos calibrados.

El asistente generativo permite formular una consulta y elegir nivel ejecutivo, técnico o guiado. Puede omitir el nombre empresarial; esto no garantiza anonimización de todos los datos, por lo que debe revisar el texto antes de compartirlo. La aplicación no envía el prompt a un proveedor externo.
