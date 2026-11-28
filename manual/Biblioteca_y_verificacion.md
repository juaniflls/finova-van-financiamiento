# Biblioteca y pruebas de FINOVA

Todos los casos son ficticios. Las cifras son resultados del modelo, no estados auditados.

| Empresa | Moneda | Productos | Registros de ventas | VAN | Estado operativo | Pronósticos |
|---|---|---:|---:|---:|---|---:|
| Grupo Horizonte Comercial S. A. | CRC | 3 | 168 | 3,237,411.15 | optimo | 3 |
| Lumen Café S. R. L. | CRC | 3 | 168 | 3,932,788.01 | optimo | 3 |
| Nébula Servicios Digitales Ltd. | USD | 3 | 168 | -34,569.10 | optimo | 3 |
| Atlas Taller Industrial S. L. | EUR | 3 | 168 | 121,382.06 | optimo | 3 |
| Brisa Servicios Profesionales S. A. | MXN | 3 | 168 | 232,791.91 | optimo | 3 |
| Mercado Cedro · empresa ficticia | CRC | 8 | 5840 | 2,867,955.12 | optimo | 8 |
| Mar Azul Alojamiento · empresa ficticia | CRC | 3 | 336 | 1,500,991.04 | optimo | 3 |
| Verde Vivo · empresa ficticia | COP | 3 | 336 | 18,431.67 | optimo | 3 |
| Nova Textil · empresa ficticia | MXN | 3 | 336 | 268,055.13 | optimo | 3 |
| Órbita Estudio · empresa ficticia | USD | 3 | 336 | 64,394.94 | optimo | 3 |
| Costa Solar · empresa ficticia | EUR | 3 | 336 | 124,239.94 | optimo | 3 |
| Panadería Trigal · empresa ficticia | CRC | 4 | 448 | 1,801,442.53 | optimo | 4 |
| Punto Farma · empresa ficticia | CLP | 3 | 336 | 6,317,256.58 | optimo | 3 |
| Ruta Verde · empresa ficticia | CRC | 3 | 336 | 3,140,593.19 | optimo | 3 |
| Casa Nativa · empresa ficticia | PEN | 3 | 336 | 17,747.26 | optimo | 3 |

## Casos adicionales
- 16: restaurante, operación en CRC sin balances. Óptimo entero ₡74.200; continuo ₡75.000.
- 17: dos productos, operación en CRC sin balances. Óptimo ₡4.620.000.

## Verificación de esta revisión

- Ejecutadas todas las celdas del notebook en orden y generación de index.html.
- Chromium: navegación de Empresa y Excel, Solver, Demanda, Inversiones, DuPont y manual contextual.
- Solver: 15 empresas con solución óptima y pronósticos para sus productos.
- Dos casos exclusivamente operativos exportados y reimportados; resultados enteros de ₡74.200 y ₡4.620.000.
- Caso continuo del restaurante: ₡75.000. Se probó la edición del presupuesto mediante teclado.
- Plantilla vacía importada; VAN, moneda, número de productos y registros preservados tras reimportar Horizonte, Cedro, Trigal y Casa Nativa.
- Monte Carlo y entrenamiento anual probados en cuatro empresas. Mercado Cedro: 8 pronósticos, escenarios y prompt con evidencia operativa. Panadería Trigal: cotizaciones disponibles.
- Integridad ZIP de los 18 libros XLSX comprobada. No se detectaron errores JavaScript en los recorridos ejecutados.
- Resultados numéricos por empresa: `Resultados_pruebas.json`.
- Límites pendientes: prueba de todas las funciones en Safari y Excel de escritorio, validación con una PYME real, validación sostenida de fuentes externas. GitHub Pages y una consulta real al BCCR se comprobaron posteriormente el 28 de noviembre de 2026. No es una certificación financiera ni una prueba exhaustiva de todos los casos extremos.
