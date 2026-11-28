<div align="center">
  <img src="docs/marca/portada.png" alt="FINOVA — De los datos a las decisiones. Interfaz real de la plataforma." width="100%">
  <br><br>
  <a href="https://juaniflls.github.io/finova-van-financiamiento/"><strong>Abrir FINOVA en la web</strong></a> · <a href="recursos/FINOVA_Plantilla_Empresarial.xlsx">Plantilla Excel</a> · <a href="manual/Manual_de_usuario.md">Manual de usuario</a> · <a href="manual/Metodologia.md">Metodología</a>
  <br><br>
  <img src="https://img.shields.io/badge/Licencia-MIT-246e91" alt="MIT"> <img src="https://img.shields.io/badge/Datos-procesamiento%20local-217e72" alt="Procesamiento local"> <img src="https://img.shields.io/badge/Excel-XLSX-217346" alt="Excel XLSX"> <img src="https://img.shields.io/badge/Interfaz-Aero%20Glass-367d9e" alt="Aero Glass">
</div>

# FINOVA | Inteligencia financiera empresarial

**Una plataforma web de análisis cuantitativo, planificación financiera y optimización operativa para pequeñas y medianas empresas.** FINOVA reúne los datos de una empresa en un espacio de trabajo único. Permite interpretar su desempeño, valorar inversiones, evaluar créditos, medir incertidumbre, anticipar demanda y asignar recursos bajo restricciones, con resultados auditables y explicaciones orientadas a decisiones.

No requiere una cuenta ni una base de datos centralizada para el análisis principal. El motor se ejecuta en el navegador y el intercambio de información se realiza mediante un libro Excel consolidado. El notebook fuente permite reproducir la aplicación.

> FINOVA está disponible en GitHub Pages. La consulta automática al BCCR fue verificada el 28 de noviembre de 2026 (37 entidades). Las cotizaciones son indicativas y su vigencia debe confirmarse con cada entidad. Consulte las [versiones publicadas](https://github.com/juaniflls/finova-van-financiamiento/releases).

## Una empresa, múltiples decisiones

| Área | Pregunta empresarial | Herramientas |
| --- | --- | --- |
| Salud financiera | ¿Cómo está mi empresa? | Análisis horizontal y vertical, indicadores, DuPont, origen y aplicación de fondos, proforma |
| Inversiones | ¿Conviene invertir? | VAN, TIR, CAPM, WACC, capacidad de pago, sensibilidad |
| Crédito y ahorro | ¿Cómo me financio? | Sistemas francés, alemán y americano, interés, valor presente y futuro, ahorro, flujos fechados |
| Riesgo | ¿Qué pasa si cambian las condiciones? | Monte Carlo con semilla reproducible, escenarios y distribución del VAN |
| Producción · Solver | ¿Qué producir y cuánto? | Programación lineal, cantidades enteras, mínimos, máximos, recursos compartidos, descuentos y reinversión |
| Pronóstico | ¿Qué puedo anticipar? | Ridge anual; demanda por producto, modelos de referencia y calendario, validación temporal |
| Optimización de inversiones | ¿Cómo mejorar una inversión? | Buscar objetivo y búsqueda discreta de alternativas con restricciones |
| Monedas y bancos | ¿Qué conversión me conviene? | Conversor internacional, cotizaciones USD/CRC por entidad, reexpresión empresarial confirmada |
| Inteligencia financiera | ¿Cómo interpretar los resultados? | Pronóstico local y asistente de prompts con evidencia financiera |

## Empezar

1. Abra la aplicación web o genere `index.html` localmente.
2. Cargue una demostración, cree una empresa o [descargue la plantilla](recursos/FINOVA_Plantilla_Empresarial.xlsx).
3. Complete las hojas pertinentes a su decisión. No se exige información contable completa para todos los módulos.
4. Abra el Excel en **Empresa y Excel**, revise los datos disponibles y seleccione el análisis.
5. Guarde el libro de trabajo para conservar datos y resultados antes de cerrar o recargar.

<p align="center"><img src="docs/capturas/01_inicio.webp" alt="Centro de decisiones de FINOVA" width="100%"></p>

## Galería del producto

Las capturas muestran la interfaz real con **Órbita Estudio**, una empresa ficticia. No son maquetas ni imágenes generativas. Los archivos originales se conservan sin redimensionar ni recomprimir.

<table>
  <tr><td width="50%"><strong>Empresa y Excel</strong><br><a href="docs/capturas/02_empresa_excel.webp"><img src="docs/capturas/02_empresa_excel.webp" alt="Empresa y Excel" width="100%"></a></td><td width="50%"><strong>CAPM y WACC</strong><br><a href="docs/capturas/04_costo_capital.webp"><img src="docs/capturas/04_costo_capital.webp" alt="CAPM y WACC" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Evaluación de inversiones</strong><br><a href="docs/capturas/03_evaluacion_inversion.webp"><img src="docs/capturas/03_evaluacion_inversion.webp" alt="Evaluación de inversiones" width="100%"></a></td><td width="50%"><strong>Proyección proforma</strong><br><a href="docs/capturas/05_proyeccion.webp"><img src="docs/capturas/05_proyeccion.webp" alt="Proyección proforma" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Créditos y valor del dinero</strong><br><a href="docs/capturas/06_creditos.webp"><img src="docs/capturas/06_creditos.webp" alt="Créditos y valor del dinero" width="100%"></a></td><td width="50%"><strong>Riesgo y Monte Carlo</strong><br><a href="docs/capturas/07_monte_carlo.webp"><img src="docs/capturas/07_monte_carlo.webp" alt="Riesgo y Monte Carlo" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Solver: resultado óptimo</strong><br><a href="docs/capturas/08_solver.webp"><img src="docs/capturas/08_solver.webp" alt="Solver: resultado óptimo" width="100%"></a></td><td width="50%"><strong>Pronóstico de demanda</strong><br><a href="docs/capturas/09_demanda.webp"><img src="docs/capturas/09_demanda.webp" alt="Pronóstico de demanda" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Escenarios operativos y reinversión</strong><br><a href="docs/capturas/10_escenarios.webp"><img src="docs/capturas/10_escenarios.webp" alt="Escenarios operativos y reinversión" width="100%"></a></td><td width="50%"><strong>Optimización de inversiones</strong><br><a href="docs/capturas/11_optimizacion.webp"><img src="docs/capturas/11_optimizacion.webp" alt="Optimización de inversiones" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Monedas y cotizaciones</strong><br><a href="docs/capturas/12_monedas.webp"><img src="docs/capturas/12_monedas.webp" alt="Monedas y cotizaciones" width="100%"></a></td><td width="50%"><strong>Inteligencia financiera</strong><br><a href="docs/capturas/13_inteligencia_financiera.webp"><img src="docs/capturas/13_inteligencia_financiera.webp" alt="Inteligencia financiera" width="100%"></a></td></tr>
  <tr><td width="50%"><strong>Guía interactiva</strong><br><a href="docs/capturas/14_guia_visual.webp"><img src="docs/capturas/14_guia_visual.webp" alt="Guía interactiva" width="100%"></a></td><td width="50%"><strong>Manual de metodología</strong><br><a href="docs/capturas/15_manual_metodologia.webp"><img src="docs/capturas/15_manual_metodologia.webp" alt="Manual de metodología" width="100%"></a></td></tr>
</table>

## El libro empresarial

La [plantilla XLSX](recursos/FINOVA_Plantilla_Empresarial.xlsx) es una extensión de FINOVA: contiene 21 hojas con instrucciones, validaciones, desplegables y controles de preparación. Puede rellenarse de forma parcial según el análisis requerido.

| Bloque | Información |
| --- | --- |
| Identificación | Guía, Preparación, Empresa, Monedas y Diccionario |
| Contabilidad | Estados, Catálogo y Control de estados |
| Inversión | Proyecto, Flujos y Supuestos |
| Operaciones | Producción, Productos, Recursos, Consumos y Control operativo |
| Planeación | Ventas históricas, Presupuestos y Cotizaciones de insumos |
| Finanzas | Ahorro y Bancos |

Los libros exportados pueden contener resultados adicionales. Los archivos de clientes no deben publicarse en el repositorio. FINOVA admite libros con su estructura definida, no cualquier formato de ERP sin adaptar las partidas.

## Biblioteca de demostraciones

Incluye 15 empresas integrales y dos casos exclusivamente operativos, todos sintéticos. Mercado Cedro incorpora 730 días y 5.840 registros de ventas; las demás empresas permiten explorar estructuras y riesgos diferentes. Las demostraciones ilustran funcionalidades, no constituyen información auditada ni una conciliación contable integral de cada venta histórica.

| Caso | Enfoque destacado | Excel |
| --- | --- | --- |
| Grupo Horizonte | Diagnóstico integral | [Abrir libro](demostraciones/01_Grupo_Horizonte_Comercial_S__A_.xlsx) |
| Lumen Café | Crecimiento | [Abrir libro](demostraciones/02_Lumen_Cafe_SRL.xlsx) |
| Nébula Servicios Digitales | Inversión no viable | [Abrir libro](demostraciones/03_Nebula_Servicios_Digitales_Ltd.xlsx) |
| Atlas Taller Industrial | Expansión financiada | [Abrir libro](demostraciones/04_Atlas_Taller_Industrial_S__L_.xlsx) |
| Brisa Servicios Profesionales | Riesgo financiero | [Abrir libro](demostraciones/05_Brisa_Servicios_Profesionales_S__A_.xlsx) |
| Mercado Cedro | Estacionalidad y demanda | [Abrir libro](demostraciones/06_Mercado_Cedro.xlsx) |
| Mar Azul Alojamiento | Alojamiento turístico | [Abrir libro](demostraciones/07_Mar_Azul_Alojamiento.xlsx) |
| Verde Vivo | Materias primas | [Abrir libro](demostraciones/08_Verde_Vivo.xlsx) |
| Nova Textil | Capacidad laboral | [Abrir libro](demostraciones/09_Nova_Textil.xlsx) |
| Órbita Estudio | Servicios creativos | [Abrir libro](demostraciones/10_Orbita_Estudio.xlsx) |
| Costa Solar | Capital intensivo | [Abrir libro](demostraciones/11_Costa_Solar.xlsx) |
| Panadería Trigal | Ingredientes y proveedores | [Abrir libro](demostraciones/12_Panaderia_Trigal.xlsx) |
| Punto Farma | Inventario | [Abrir libro](demostraciones/13_Punto_Farma.xlsx) |
| Ruta Verde | Logística | [Abrir libro](demostraciones/14_Ruta_Verde.xlsx) |
| Casa Nativa | Recursos compartidos | [Abrir libro](demostraciones/15_Casa_Nativa.xlsx) |
| Restaurante (operativo) | Solver de producción | [Abrir libro](demostraciones/16_Solo_Produccion_Restaurante.xlsx) |
| Dos productos (operativo) | Solver con mínimos contratados | [Abrir libro](demostraciones/17_Solo_Produccion_Dos_Productos.xlsx) |

## Arquitectura y metodología

```mermaid
flowchart TD
    A[Excel empresarial o ingreso manual] --> B[Empresa activa y control de datos]
    B --> C[Estados financieros e inversiones]
    B --> D[Producción y ventas]
    C --> E[Riesgo y optimización]
    D --> F[Pronóstico de demanda y Solver]
    C --> G[Inteligencia financiera y proforma]
    E --> H[Decisiones y resultados]
    F --> H
    G --> H
    H --> I[Exportación Excel y presentación]
```

- **Python/Jupyter:** código fuente y generación reproducible del sitio.
- **HTML, CSS y JavaScript:** interfaz Aero Glass, cálculo y procesamiento XLSX en el cliente.
- **Finanzas:** flujos operativos descontados a Ke/WACC; servicio de deuda evaluado por separado para evitar doble conteo.
- **Investigación de operaciones:** simplex y ramificación para cantidades enteras; se distingue optimalidad de factibilidad.
- **Modelos predictivos:** Ridge y referencias temporales, con error MAE y límites metodológicos explícitos.
- **Monte Carlo:** escenarios condicionales a distribuciones y supuestos; no son probabilidades observadas.

Consulte [Metodología](manual/Metodologia.md) y [Manual de usuario](manual/Manual_de_usuario.md). El asistente de IA generativa prepara prompts localmente; no incluye un modelo generativo remoto integrado.

## Ejecutar localmente

Requisitos: Python 3.10+ para generar el HTML y un navegador moderno para usarlo. El generador base utiliza la biblioteca estándar de Python.

```bash
git clone https://github.com/juaniflls/finova-van-financiamiento.git
cd finova-van-financiamiento
python3 generar.py
```

Abra `index.html`, o ejecute todas las celdas de [FINOVA_Generador.ipynb](FINOVA_Generador.ipynb). Para servirlo con HTTP local sin cotizaciones automáticas, use `python3 -m http.server 8000 --bind 127.0.0.1` y abra `http://127.0.0.1:8000/`.

## Publicación y servicios de datos

FINOVA usa dos procesos separados:

| Proceso | Función |
| --- | --- |
| [GitHub Pages](.github/workflows/pages.yml) | Genera `index.html` y publica los recursos estáticos cuando cambia la aplicación o se ejecuta manualmente. |
| [Cotizaciones de Costa Rica](.github/workflows/cotizaciones.yml) | Intenta actualizar el archivo público USD/CRC cada cuatro horas y conserva la última copia válida si las fuentes fallan. |

El conversor internacional utiliza ExchangeRate-API bajo solicitud. El comparador bancario tiene dirección, monto y comisión independientes y utiliza cotizaciones de ventanilla USD/CRC. Su extractor consulta el cuadro SDDE del BCCR y admite respaldos opcionales. La primera actualización real recuperó 37 entidades; la cobertura y vigencia pueden variar. El comparador distingue la tasa por dólar del monto neto y ordena por importe recibido, mostrando la fecha de actualización de cada entidad. No se incluyen cotizaciones automáticas inventadas. En modo local se puede ejecutar el servidor de consulta o importar el archivo de actualización obtenido por el conector.

**Configuración del mantenedor:** [Publicación GitHub Pages](manual/Publicacion_GitHub_Pages.md). Las claves se guardan en GitHub Secrets, nunca en el HTML ni en el repositorio.

## Privacidad, alcance y validación

Los libros y modelos se procesan en el navegador. No se envían estados financieros a un servidor de FINOVA. Las consultas de divisas son externas y optativas; compartir un prompt con otro servicio es decisión del usuario. Consulte [Privacidad](PRIVACIDAD.md) y [Seguridad](SECURITY.md).

Los datos de demostración son ficticios. FINOVA es una herramienta de apoyo a decisiones, no un sistema contable certificado ni asesoría financiera, fiscal o legal. Los resultados dependen de la calidad de los datos, los supuestos y las restricciones. Se requiere validar el uso con registros reales y las fuentes externas antes de adoptar decisiones empresariales.

## Estructura del repositorio

```text
FINOVA_Generador.ipynb    Fuente reproducible de la aplicación
index.html               Aplicación web generada
generar.py               Generador desde Terminal
recursos/                Plantilla, extractor bancario y servidor local
demostraciones/          17 libros XLSX sintéticos
docs/marca/              Identidad visual y social preview
docs/capturas/           Capturas originales del software
manual/                  Guías, metodología y pruebas
CHANGELOG.md             Historial de versiones públicas
herramientas/            Generación de portada y publicación segura
.github/workflows/       Despliegue y actualización bancaria
```

## Autoría y licencia

Desarrollado por **Juan Ignacio Garbanzo Fallas**. [Perfil de GitHub](https://github.com/juaniflls) · [Contribuir](CONTRIBUTING.md) · [Licencia MIT](LICENSE).
