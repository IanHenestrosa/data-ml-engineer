# Roadmap profesional: Data Engineer → ML Engineer

**Versión:** diciembre de 2026\
**Objetivo principal:** conseguir el primer empleo como Junior Data
Engineer y construir, a largo plazo, un perfil capaz de diseñar
plataformas de datos y desarrollar soluciones de Machine Learning en
producción.

------------------------------------------------------------------------

## 1. Perfil y punto de partida

Este roadmap está diseñado para una persona con el siguiente contexto:

-   Formación académica en Matemática Algorítmica.
-   Interés por las demostraciones, los fundamentos y el razonamiento
    abstracto.
-   Conocimientos básicos de Python y SQL, con avance en programación
    orientada a objetos.
-   Estudio de NumPy y conceptos de Python como excepciones, context
    managers, decoradores y dataclasses.
-   Formación en APIs REST con Python y arquitectura.
-   Interés en Git/GitHub y flujos profesionales de control de
    versiones.
-   Experiencia laboral administrativa/contable y posibilidad de
    desarrollar un proyecto de datos relacionado con gastos
    empresariales.
-   Preferencia por ingeniería de datos, sistemas y programación; no
    busca dedicarse al desarrollo de aplicaciones.
-   Objetivo de largo plazo: combinar Data Engineering, matemáticas
    aplicadas, estadística y Machine Learning.

### Enfoque de la trayectoria

La ruta tiene dos objetivos que deben mantenerse diferenciados:

1.  **Objetivo laboral cercano:** estar preparado para postular a
    posiciones Junior Data Engineer.
2.  **Objetivo profesional de largo plazo:** evolucionar hacia Machine
    Learning Engineering, ML Platform Engineering o una especialización
    que combine ingeniería de datos y modelos estadísticos.

La formación matemática continuará principalmente en la escuela. Este
roadmap se concentra en programación, ingeniería de software, bases de
datos, arquitectura, infraestructura y sistemas de datos. Los temas
matemáticos se incorporarán cuando sean necesarios para Machine
Learning, sin duplicar el plan académico.

------------------------------------------------------------------------

## 2. Principios de estudio

No se busca memorizar herramientas ni cubrir tecnologías
superficialmente. Cada tema debe estudiarse desde sus fundamentos y
después llevarse a la práctica.

### Metodología obligatoria para cada tema

1.  **Problema y motivación:** qué problema real resuelve y por qué
    existe.
2.  **Fundamentos:** conceptos, terminología y principios técnicos.
3.  **Funcionamiento interno:** arquitectura, mecanismos y decisiones de
    diseño.
4.  **Análisis:** ventajas, limitaciones, alternativas y trade-offs.
5.  **Implementación:** ejemplos progresivos con Python, SQL u otras
    herramientas.
6.  **Laboratorio:** experimentos y ejercicios que permitan observar el
    comportamiento.
7.  **Aplicación profesional:** buenas prácticas, errores frecuentes y
    escenarios reales.
8.  **Integración:** conexión con los conocimientos y componentes
    anteriores.
9.  **Evaluación:** ejercicios de razonamiento, revisión de código y
    defensa de decisiones técnicas.

### Estándar de profundidad

Para cada concepto importante se debe poder explicar:

-   Qué es.
-   Qué problema resuelve.
-   Cómo funciona internamente.
-   Por qué se diseñó de esa manera.
-   Cuándo conviene utilizarlo.
-   Cuándo no conviene utilizarlo.
-   Qué alternativas existen.
-   Qué fallos pueden ocurrir y cómo recuperarse.
-   Cómo probarlo y monitorearlo en un entorno productivo.

### Recursos de aprendizaje

Priorizar, en este orden:

1.  Documentación oficial.
2.  Libros técnicos reconocidos.
3.  Artículos técnicos y blogs de ingeniería.
4.  Cursos y videos como apoyo.
5.  Laboratorios y proyectos propios.

No utilizar tutoriales como sustituto de comprender los fundamentos.

------------------------------------------------------------------------

## 3. Vista general del roadmap

Las duraciones son estimaciones y pueden cambiar según la profundidad
alcanzada. Las fases no deben darse por terminadas solo porque haya
transcurrido el tiempo estimado.

  ------------------------------------------------------------------------
  Fase             Área                 Duración estimada Prioridad
  ---------------- ---------------- --------------------- ----------------
  0                Fundamentos de            4--6 semanas Muy alta
                   ingeniería de                          
                   software y                             
                   Python                                 
                   profesional                            

  1                Bases de datos,           5--7 semanas Muy alta
                   SQL avanzado y                         
                   PostgreSQL                             

  2                APIs y                    4--5 semanas Muy alta
                   adquisición                            
                   confiable de                           
                   datos                                  

  3                Pipelines                 6--8 semanas Muy alta
                   ETL/ELT y                              
                   modelado de                            
                   datos                                  

  4                Orquestación,             5--6 semanas Alta
                   Docker y                               
                   automatización                         

  5                Cloud Computing           6--8 semanas Alta
                   y Data                                 
                   Warehousing                            

  6                Sistemas                 8--10 semanas Alta
                   distribuidos y                         
                   procesamiento                          
                   avanzado                               

  7                Machine Learning        10--12 semanas Posterior
                   Engineering y                          
                   MLOps                                  
  ------------------------------------------------------------------------

**Importante:** comenzar a preparar postulaciones laborales al alcanzar
un nivel sólido en las fases 0 a 4, sin esperar a terminar todo el
roadmap. Las fases 5 y 6 fortalecerán el perfil mientras se busca empleo
o se adquiere experiencia.

------------------------------------------------------------------------

# FASE 0. Fundamentos de ingeniería de software y Python profesional

**Duración estimada:** 4--6 semanas\
**Prioridad:** muy alta\
**Objetivo:** escribir software Python mantenible, testeable, legible y
preparado para evolucionar; dejar atrás el enfoque de scripts aislados.

## 0.1. Diagnóstico y consolidación de Python

Revisar el nivel existente y profundizar donde sea necesario, sin
repetir innecesariamente contenidos dominados.

-   Modelo de ejecución de Python.
-   Mutabilidad e inmutabilidad.
-   Referencias y gestión de objetos.
-   Scope y namespaces.
-   Iterables e iteradores.
-   Generadores y `yield`.
-   Closures y funciones de orden superior.
-   Decoradores y composición de decoradores.
-   Context managers y `with`.
-   Excepciones integradas y personalizadas.
-   Módulos, paquetes e imports.
-   `dataclasses`.
-   Type hints.
-   `Protocol`, `Generic`, `TypedDict` y tipos de colección.
-   Manejo de archivos y rutas con `pathlib`.
-   Serialización JSON.
-   Gestión de dependencias y entornos virtuales.

## 0.2. Diseño y arquitectura de software

-   Separación de responsabilidades.
-   Cohesión y acoplamiento.
-   Composición frente a herencia.
-   Principios SOLID y sus límites prácticos.
-   Inyección de dependencias.
-   Diseño por capas.
-   Interfaces y abstracciones.
-   Configuración frente a lógica de negocio.
-   Manejo de errores en los límites del sistema.
-   Diseño de módulos y paquetes.
-   Introducción a arquitectura hexagonal/ports and adapters.
-   Patrones útiles para aplicaciones de datos.

## 0.3. Testing profesional

-   Pirámide de pruebas.
-   Unit tests, integration tests y end-to-end tests.
-   `pytest`.
-   Fixtures y scopes.
-   Parametrización.
-   Mocks, stubs y monkeypatch.
-   Pruebas de excepciones.
-   Pruebas de código que consume APIs.
-   Pruebas de acceso a bases de datos.
-   Aislamiento de dependencias externas.
-   Test coverage: utilidad y limitaciones.
-   Pruebas deterministas.
-   Testing de regresión.
-   Introducción a property-based testing.
-   Diseño de código testeable.

## 0.4. Calidad y herramientas de desarrollo

-   Git y GitHub.
-   Branching, merge y rebase.
-   Pull requests y code review.
-   Resolución de conflictos.
-   Conventional Commits.
-   Ruff.
-   Mypy o Pyright.
-   Logging con el módulo estándar.
-   Configuración mediante variables de entorno.
-   Gestión segura de secretos.
-   `pyproject.toml`.
-   Automatización básica con GitHub Actions.

## Laboratorios

1.  Diseñar un paquete Python con separación entre dominio,
    infraestructura y entrada/salida.
2.  Escribir pruebas unitarias para funciones de transformación.
3.  Simular una API externa mediante mocks.
4.  Probar escenarios de timeout, respuesta inválida y error HTTP.
5.  Incorporar tipado estático, linting y logging.
6.  Configurar un flujo de integración continua que ejecute pruebas y
    validaciones.

## Proyecto integrador

Crear una aplicación Python que consuma una API, valide la respuesta,
transforme los registros y los guarde en archivos locales.

Requisitos:

-   Estructura modular.
-   Tipado.
-   Configuración externa.
-   Logging.
-   Excepciones bien diseñadas.
-   Pruebas unitarias e integración.
-   README con instrucciones.
-   Git con ramas y commits coherentes.
-   CI básico.

## Criterios de dominio

La fase se considera dominada cuando se puede:

-   Explicar por qué el código está dividido en módulos.
-   Diseñar pruebas para casos normales y fallos.
-   Sustituir dependencias externas durante los tests.
-   Identificar responsabilidades mal ubicadas.
-   Mantener código tipado, legible y reproducible.
-   Justificar decisiones de diseño.

## Recursos

-   Python: https://docs.python.org/3/
-   pytest: https://docs.pytest.org/en/stable/
-   Python Packaging User Guide: https://packaging.python.org/
-   Ruff: https://docs.astral.sh/ruff/
-   mypy: https://mypy.readthedocs.io/
-   Git: https://git-scm.com/doc
-   Pro Git: https://git-scm.com/book/en/v2
-   GitHub Actions: https://docs.github.com/actions

------------------------------------------------------------------------

# FASE 1. Bases de datos, SQL avanzado y PostgreSQL

**Duración estimada:** 5--7 semanas\
**Prioridad:** muy alta\
**Objetivo:** comprender el modelo relacional, escribir SQL avanzado y
entender cómo PostgreSQL ejecuta y administra consultas y transacciones.

## 1.1. Fundamentos relacionales

-   Modelo relacional.
-   Relaciones, tuplas y atributos.
-   Dominios y restricciones.
-   Claves candidatas, primarias y foráneas.
-   Integridad de entidad y referencial.
-   Álgebra relacional.
-   Dependencias funcionales.
-   Normalización: 1NF, 2NF, 3NF y BCNF.
-   Desnormalización y sus motivaciones.
-   Diseño de esquemas.

## 1.2. SQL avanzado

-   JOINs y sus implicaciones.
-   Subconsultas correlacionadas y no correlacionadas.
-   CTE y CTE recursivas.
-   Window functions.
-   Agregaciones y agrupaciones.
-   `CASE`, `NULL` y lógica ternaria.
-   Operaciones de conjuntos.
-   Vistas y vistas materializadas.
-   Funciones y procedimientos cuando corresponda.
-   Consultas analíticas.
-   Manejo de fechas y zonas horarias.

## 1.3. PostgreSQL internals

-   Arquitectura cliente-servidor.
-   Procesamiento de una consulta.
-   Parser, planner y executor.
-   Query planner y estadísticas.
-   `EXPLAIN` y `EXPLAIN ANALYZE`.
-   Índices B-tree y otros tipos de índices.
-   Selectividad y cardinalidad.
-   MVCC.
-   WAL.
-   VACUUM y autovacuum.
-   Buffers y caché.
-   Bloqueos y deadlocks.
-   Niveles de aislamiento.
-   Transacciones y propiedades ACID.
-   Conexiones y connection pooling.

## 1.4. Administración y operación

-   Roles y privilegios.
-   Backups y restauración.
-   Migraciones de esquema.
-   Pooling de conexiones.
-   Importación y exportación.
-   Monitoreo básico.
-   Seguridad de acceso.
-   Estrategias de recuperación.

## Laboratorios

1.  Diseñar un esquema relacional desde requisitos de negocio.
2.  Normalizar un conjunto de tablas y justificar cada decisión.
3.  Analizar planes de ejecución.
4.  Comparar consultas con y sin índices.
5.  Reproducir un problema de bloqueo o deadlock.
6.  Experimentar con niveles de aislamiento.
7.  Realizar backup y restauración.
8.  Medir el efecto de diferentes estrategias de consulta.

## Proyecto integrador

Diseñar una base de datos para eventos y gastos empresariales.

Entidades sugeridas:

-   Clientes.
-   Eventos.
-   Colaboradores.
-   Proveedores.
-   Gastos.
-   Categorías.
-   Documentos de comprobación.
-   Monedas y tipos de cambio.

Incluir consultas operativas y analíticas, índices justificados,
restricciones de integridad y documentación del modelo.

## Criterios de dominio

-   Diseñar un esquema a partir de requisitos.
-   Explicar normalización y desnormalización.
-   Escribir consultas SQL complejas.
-   Interpretar un plan de ejecución.
-   Justificar índices.
-   Explicar MVCC, WAL y aislamiento.
-   Diagnosticar problemas básicos de rendimiento y concurrencia.

## Recursos

-   PostgreSQL: https://www.postgresql.org/docs/
-   SQLBolt: https://sqlbolt.com/
-   Use The Index, Luke: https://use-the-index-luke.com/
-   *SQL Performance Explained*, Markus Winand.
-   *Database System Concepts*, Silberschatz, Korth y Sudarshan.
-   *Designing Data-Intensive Applications*, Martin Kleppmann.

------------------------------------------------------------------------

# FASE 2. APIs y adquisición confiable de datos

**Duración estimada:** 4--5 semanas\
**Prioridad:** muy alta\
**Objetivo:** desarrollar extractores robustos capaces de consumir
fuentes externas, controlar su estado y recuperarse de fallos.

## 2.1. HTTP y REST

-   Modelo cliente-servidor.
-   Request y response.
-   Métodos HTTP.
-   Status codes.
-   Headers.
-   Content types.
-   JSON.
-   Autenticación y autorización.
-   API keys, Basic Auth y OAuth 2.0.
-   Paginación.
-   Rate limiting.
-   Idempotencia.
-   Semántica de métodos HTTP.
-   Versionado de APIs.
-   Contratos y documentación OpenAPI.

## 2.2. Consumo de APIs con Python

-   `requests` y `httpx`.
-   Timeouts.
-   Reintentos y backoff exponencial.
-   Jitter.
-   Manejo de errores HTTP.
-   Validación con Pydantic.
-   Serialización y deserialización.
-   Clientes reutilizables.
-   Configuración y secretos.
-   Logging y métricas de extracción.

## 2.3. Patrones de extracción

-   Full extraction.
-   Incremental extraction.
-   Offset y cursor pagination.
-   Watermarks.
-   Checkpoints.
-   Backfills.
-   Detección de registros modificados.
-   Duplicados.
-   Entrega at-least-once y sus implicaciones.
-   Idempotencia en la persistencia.
-   Reanudación de procesos.

## 2.4. Fiabilidad y consistencia

-   Límites transaccionales.
-   Persistencia de datos y checkpoint.
-   Ventanas de fallo.
-   Reintentos seguros.
-   Manejo de respuestas parciales.
-   Cambios de esquema.
-   Datos tardíos.
-   Auditoría de extracciones.

## Laboratorios

1.  Consumir una API paginada.
2.  Implementar autenticación.
3.  Simular rate limiting y aplicar backoff.
4.  Simular fallos intermitentes.
5.  Crear extracción incremental con watermark.
6.  Diseñar un mecanismo de reanudación.
7.  Demostrar cómo evitar que un checkpoint avance si la persistencia
    falla.
8.  Probar idempotencia ante reejecuciones.

## Proyecto integrador

Crear un extractor de API con:

-   Paginación.
-   Validación de respuestas.
-   Reintentos.
-   Timeouts.
-   Rate limiting.
-   Persistencia de datos.
-   Checkpoints.
-   Logs.
-   Pruebas automatizadas.
-   Capacidad de reanudar una ejecución fallida.

## Criterios de dominio

Poder explicar y demostrar cómo el extractor se comporta ante fallos,
cómo evita perder registros y cómo controla duplicados. Justificar la
estrategia de checkpoint y los límites transaccionales.

## Recursos

-   HTTP Semantics, RFC 9110: https://www.rfc-editor.org/rfc/rfc9110
-   HTTPX: https://www.python-httpx.org/
-   Requests: https://requests.readthedocs.io/
-   Pydantic: https://docs.pydantic.dev/
-   OpenAPI: https://spec.openapis.org/oas/latest.html
-   *Designing Data-Intensive Applications*, Martin Kleppmann.

------------------------------------------------------------------------

# FASE 3. Pipelines ETL/ELT y modelado de datos

**Duración estimada:** 6--8 semanas\
**Prioridad:** muy alta\
**Objetivo:** diseñar pipelines completos, reproducibles y confiables, y
comprender cómo organizar los datos para usos operativos y analíticos.

## 3.1. Fundamentos de integración

-   ETL frente a ELT.
-   Batch processing.
-   Procesamiento incremental.
-   Extract, load y transform.
-   Separación de responsabilidades.
-   Reprocesamiento.
-   Backfills.
-   Idempotencia.
-   Manejo de errores.
-   Auditoría.

## 3.2. Formatos de datos

-   CSV.
-   JSON y JSONL.
-   Parquet.
-   Avro.
-   Row-oriented frente a column-oriented.
-   Compresión.
-   Schema evolution.
-   Tipos de datos.
-   Metadatos.
-   Lectura y escritura eficiente.

## 3.3. Procesamiento con Python

-   Pandas para exploración y transformación.
-   PyArrow.
-   Lectura y escritura de archivos.
-   Tipos y conversiones.
-   Tratamiento de valores faltantes.
-   Duplicados.
-   Validación.
-   Procesamiento por lotes.
-   Uso eficiente de memoria.

## 3.4. Modelado analítico

-   OLTP frente a OLAP.
-   Data Warehouse.
-   Hechos y dimensiones.
-   Star schema.
-   Snowflake schema.
-   Granularidad.
-   Dimensiones conformadas.
-   Slowly Changing Dimensions.
-   Surrogate keys.
-   Métricas y definiciones de negocio.

## 3.5. Calidad y contratos

-   Unicidad.
-   Completitud.
-   Validez.
-   Consistencia.
-   Integridad referencial.
-   Freshness.
-   Schema contracts.
-   Data lineage.
-   Reglas de negocio.
-   Detección de anomalías.
-   Pruebas de datos con dbt.

## 3.6. dbt

-   Modelos.
-   Sources.
-   Seeds.
-   Tests.
-   Macros.
-   Snapshots.
-   Documentación.
-   Dependencias.
-   Materializaciones.
-   Incremental models.

## Arquitectura de referencia

Organizar los datos por capas:

-   **Bronze:** datos originales, con mínima intervención.
-   **Silver:** datos validados, limpios y estandarizados.
-   **Gold:** modelos listos para consumo analítico.

La arquitectura medallion es un patrón útil, no una regla universal. Se
debe justificar cuándo aporta valor.

## Laboratorios

1.  Convertir datos CSV y JSON a Parquet.
2.  Comparar tamaño y rendimiento de lectura.
3.  Limpiar y validar conjuntos de datos.
4.  Construir un modelo dimensional.
5.  Implementar cargas incrementales.
6.  Diseñar pruebas de calidad.
7.  Crear modelos dbt con documentación.
8.  Simular cambios de esquema y datos tardíos.

## Proyecto integrador

Evolucionar el proyecto de gastos empresariales para integrar API y
archivos Excel.

Arquitectura mínima:

1.  Extraer datos de las fuentes.
2.  Conservar una copia de los datos originales.
3.  Validar y estandarizar registros.
4.  Transformar y relacionar las fuentes.
5.  Cargar PostgreSQL.
6.  Construir modelos analíticos.
7.  Añadir pruebas de calidad.
8.  Documentar lineage y reglas de negocio.

Preguntas analíticas posibles:

-   ¿Qué clientes concentran mayor gasto?
-   ¿Qué tipos de evento tienen mayor costo?
-   ¿Cómo evoluciona el gasto por periodo?
-   ¿Qué categorías presentan anomalías?
-   ¿Qué proporción de comprobaciones tiene incidencias?

## Criterios de dominio

-   Diseñar un pipeline por capas.
-   Elegir formatos de almacenamiento justificadamente.
-   Modelar hechos y dimensiones.
-   Implementar cargas incrementales.
-   Garantizar calidad y trazabilidad.
-   Explicar decisiones ETL/ELT y OLTP/OLAP.

## Recursos

-   Pandas: https://pandas.pydata.org/docs/
-   Apache Arrow: https://arrow.apache.org/docs/
-   Parquet: https://parquet.apache.org/docs/
-   dbt: https://docs.getdbt.com/
-   Great Expectations: https://docs.greatexpectations.io/
-   *Fundamentals of Data Engineering*, Joe Reis y Matt Housley.
-   *The Data Warehouse Toolkit*, Ralph Kimball y Margy Ross.

------------------------------------------------------------------------

# FASE 4. Orquestación, Docker y automatización

**Duración estimada:** 5--6 semanas\
**Prioridad:** alta\
**Objetivo:** ejecutar y operar pipelines de forma automatizada,
observable y recuperable.

## 4.1. Orquestación

-   Qué es orquestar.
-   Diferencia entre scheduling y orquestación.
-   DAGs.
-   Tasks y dependencies.
-   Estados de ejecución.
-   Scheduling.
-   Retries.
-   Timeouts.
-   Backfills.
-   Catchup.
-   Variables y conexiones.
-   XCom y comunicación entre tareas.
-   Sensibilidad a reejecuciones.
-   Idempotencia de tareas.

## 4.2. Apache Airflow

-   Arquitectura general.
-   Scheduler.
-   Executor.
-   Metadata database.
-   Webserver.
-   DAG authoring.
-   Operators y hooks.
-   TaskFlow API.
-   Pools y concurrency.
-   Configuración.
-   Logs.
-   Monitoreo.
-   Buenas prácticas de producción.

## 4.3. Docker

-   Contenedores e imágenes.
-   Dockerfile.
-   Layers y caching.
-   Volúmenes.
-   Redes.
-   Variables de entorno.
-   Docker Compose.
-   Persistencia.
-   Health checks.
-   Construcción reproducible.
-   Seguridad básica de imágenes.

## 4.4. Operación y observabilidad

-   Logs estructurados.
-   Métricas.
-   Alertas.
-   SLAs y SLOs.
-   Freshness.
-   Duración de tareas.
-   Tasas de error.
-   Reprocesamiento controlado.
-   Runbooks básicos.

## Laboratorios

1.  Contenerizar un extractor Python.
2.  Levantar PostgreSQL y el extractor con Docker Compose.
3.  Crear un DAG con dependencias.
4.  Configurar retries y timeouts.
5.  Simular una tarea fallida y recuperarla.
6.  Ejecutar backfills.
7.  Añadir alertas y logs útiles.
8.  Verificar que una reejecución no duplique datos.

## Proyecto integrador

Orquestar el pipeline empresarial de gastos construido en fases
anteriores.

Debe incluir:

-   Extracción.
-   Validación.
-   Persistencia.
-   Transformación.
-   Pruebas de calidad.
-   Manejo de errores.
-   Logs.
-   Reintentos.
-   Backfills.
-   Documentación operativa.

## Criterios de dominio

Poder explicar el ciclo de vida de un DAG, diseñar dependencias
correctas, operar fallos, ejecutar backfills y garantizar que las tareas
puedan repetirse de forma segura.

## Recursos

-   Airflow: https://airflow.apache.org/docs/
-   Docker: https://docs.docker.com/
-   Docker Compose: https://docs.docker.com/compose/
-   OpenTelemetry: https://opentelemetry.io/docs/

------------------------------------------------------------------------

# HITO LABORAL: preparación para el primer empleo

Al terminar las fases 0--4, realizar una evaluación de preparación
laboral. No es necesario esperar a completar Cloud o Spark para comenzar
a postular.

## Competencias esperadas

-   Python mantenible y testeable.
-   SQL avanzado.
-   PostgreSQL.
-   Consumo de APIs.
-   ETL/ELT.
-   Cargas incrementales.
-   Modelado de datos.
-   Calidad de datos.
-   Git y GitHub.
-   Docker.
-   Orquestación con Airflow.
-   Documentación técnica.
-   Capacidad de explicar decisiones y resolver fallos.

## Portafolio mínimo

El proyecto empresarial de gastos debe tener:

-   Repositorio GitHub organizado.
-   README claro.
-   Diagrama de arquitectura.
-   Instrucciones reproducibles.
-   Esquema de base de datos.
-   Pruebas automatizadas.
-   Docker Compose.
-   Pipeline orquestado.
-   Ejemplos de datos o datos sintéticos.
-   Decisiones técnicas documentadas.
-   Evidencia de manejo de fallos y reejecuciones.

Preparar también ejercicios de SQL, Python, modelado y preguntas de
arquitectura.

------------------------------------------------------------------------

# FASE 5. Cloud Computing y Data Warehousing

**Duración estimada:** 6--8 semanas\
**Prioridad:** alta\
**Objetivo:** desplegar arquitecturas de datos en la nube y comprender
almacenamiento, cómputo, seguridad y costos.

## 5.1. Fundamentos cloud

-   IaaS, PaaS y SaaS.
-   Regiones y zonas de disponibilidad.
-   Redes virtuales.
-   IAM y mínimo privilegio.
-   Cómputo.
-   Almacenamiento.
-   Bases de datos administradas.
-   Seguridad.
-   Alta disponibilidad.
-   Escalabilidad.
-   Costos y presupuestos.

## 5.2. Elegir una plataforma principal

Elegir **una** plataforma para profundizar inicialmente. AWS es una
opción de referencia; Azure o GCP también son válidas según el mercado y
las oportunidades laborales.

### Ruta AWS sugerida

-   IAM.
-   S3.
-   EC2.
-   RDS.
-   Lambda.
-   Glue.
-   Redshift.
-   CloudWatch.
-   VPC y fundamentos de redes.

No se busca memorizar todos los servicios, sino entender
responsabilidades, límites y costos.

## 5.3. Data Lake y Data Warehouse en cloud

-   Object storage.
-   Data Lake.
-   Data Warehouse.
-   Lakehouse.
-   Separación de almacenamiento y cómputo.
-   Particionamiento.
-   Formatos columnares.
-   Compresión.
-   Catálogo de datos.
-   Políticas de acceso.
-   Lifecycle policies.
-   Costos de consulta y almacenamiento.

## 5.4. Infraestructura como código

-   Fundamentos de IaC.
-   Terraform.
-   Providers.
-   Resources.
-   State.
-   Variables.
-   Outputs.
-   Módulos.
-   Plan y apply.
-   Gestión segura del estado.

## Laboratorios

1.  Crear un bucket y configurar permisos mínimos.
2.  Cargar archivos particionados.
3.  Configurar una base administrada.
4.  Analizar costos de almacenamiento y consultas.
5.  Desplegar una parte del pipeline.
6.  Gestionar configuración y secretos.
7.  Reproducir infraestructura mediante Terraform.

## Proyecto integrador

Migrar parte del pipeline de gastos a cloud:

-   Datos originales en object storage.
-   Procesamiento y validación.
-   Catálogo o metadatos.
-   Carga a un almacén analítico.
-   Permisos y seguridad.
-   Monitoreo y estimación de costos.

## Criterios de dominio

Diseñar una arquitectura cloud básica, justificar servicios, configurar
permisos mínimos, explicar costos y desplegar recursos reproducibles.

## Recursos

-   AWS: https://docs.aws.amazon.com/
-   AWS Skill Builder: https://skillbuilder.aws/
-   Azure Learn: https://learn.microsoft.com/training/azure/
-   Google Cloud Skills Boost: https://www.cloudskillsboost.google/
-   Terraform: https://developer.hashicorp.com/terraform

------------------------------------------------------------------------

# FASE 6. Sistemas distribuidos y procesamiento avanzado

**Duración estimada:** 8--10 semanas\
**Prioridad:** alta\
**Objetivo:** comprender y utilizar tecnologías para procesar grandes
volúmenes de datos y eventos distribuidos.

## 6.1. Fundamentos de sistemas distribuidos

-   Procesos y nodos.
-   Concurrencia y paralelismo.
-   Comunicación por red.
-   Latencia y throughput.
-   Fallos parciales.
-   Replicación.
-   Particionamiento.
-   Consistencia.
-   Disponibilidad.
-   Tolerancia a fallos.
-   Ordenamiento de eventos.
-   Entrega de mensajes.
-   Idempotencia.
-   Coordinación distribuida.

## 6.2. Apache Spark

-   Arquitectura de Spark.
-   Driver y executors.
-   Cluster managers.
-   RDD.
-   DataFrames.
-   Transformations y actions.
-   Lazy evaluation.
-   DAG execution.
-   Partitions.
-   Shuffling.
-   Joins distribuidos.
-   Broadcast.
-   Caching y persistence.
-   Catalyst Optimizer.
-   Adaptive Query Execution.
-   Formatos de entrada y salida.
-   Optimización y debugging.

## 6.3. Streaming y Kafka

-   Event streaming.
-   Producers y consumers.
-   Topics y partitions.
-   Brokers.
-   Consumer groups.
-   Offsets.
-   Retención.
-   Orden de eventos.
-   Semánticas de entrega.
-   Reprocesamiento.
-   Schema Registry y evolución de esquemas.
-   Event time y processing time.
-   Late-arriving events.

## 6.4. Tablas y formatos de Lakehouse

-   Parquet en profundidad.
-   Delta Lake.
-   Apache Iceberg.
-   Metadatos.
-   Snapshots.
-   Schema evolution.
-   Time travel.
-   ACID sobre object storage.
-   Compactación.
-   Gestión de archivos pequeños.

## Laboratorios

1.  Procesar un conjunto de datos con Spark.
2.  Comparar ejecución local y distribuida.
3.  Observar el efecto del shuffling.
4.  Analizar particionamiento y skew.
5.  Implementar un producer y consumer Kafka.
6.  Gestionar offsets y reintentos.
7.  Procesar eventos tardíos.
8.  Comparar formatos y tablas Lakehouse.

## Proyecto integrador

Construir una plataforma de procesamiento de transacciones:

-   Ingesta batch.
-   Ingesta de eventos.
-   Procesamiento con Spark.
-   Almacenamiento columnar.
-   Gestión de esquemas.
-   Reprocesamiento.
-   Observabilidad.
-   Controles de calidad.

## Criterios de dominio

Explicar los principales mecanismos de ejecución de Spark, identificar
cuellos de botella, razonar sobre particionamiento y describir garantías
y limitaciones de un sistema de streaming.

## Recursos

-   Spark: https://spark.apache.org/docs/latest/
-   Kafka: https://kafka.apache.org/documentation/
-   Delta Lake: https://docs.delta.io/
-   Apache Iceberg: https://iceberg.apache.org/docs/latest/
-   *Designing Data-Intensive Applications*, Martin Kleppmann.

------------------------------------------------------------------------

# FASE 7. Machine Learning Engineering y MLOps

**Duración estimada:** 10--12 semanas\
**Prioridad:** posterior a la base de Data Engineering\
**Objetivo:** integrar pipelines de datos con entrenamiento, evaluación,
despliegue y monitoreo de modelos de Machine Learning.

La formación matemática se desarrolla en paralelo en la escuela. Esta
fase se concentra en la implementación computacional, el ciclo de vida
de modelos y su operación.

## 7.1. Ecosistema Python para ML

-   NumPy.
-   Pandas.
-   Matplotlib.
-   Scikit-learn.
-   Pipelines de transformación.
-   Separación train/validation/test.
-   Reproducibilidad.
-   Gestión de dependencias.

## 7.2. Fundamentos computacionales de ML

-   Regresión.
-   Clasificación.
-   Árboles de decisión.
-   Random Forest.
-   Gradient Boosting.
-   Clustering.
-   Preprocesamiento.
-   Feature engineering.
-   Selección de variables.
-   Métricas de evaluación.
-   Validación cruzada.
-   Overfitting y underfitting.
-   Leakage.
-   Interpretación de modelos.

La comprensión matemática de estos métodos debe conectarse con los
cursos de probabilidad, estadística, álgebra lineal y optimización.

## 7.3. Pipelines de Machine Learning

-   Data ingestion para ML.
-   Feature pipelines.
-   Feature stores.
-   Entrenamiento reproducible.
-   Tracking de experimentos.
-   Hiperparámetros.
-   Evaluación.
-   Registro de modelos.
-   Versionado de datos y modelos.

## 7.4. MLOps

-   MLflow.
-   Model Registry.
-   Model serving.
-   Batch inference.
-   Online inference.
-   Model deployment.
-   CI/CD para ML.
-   Monitoreo de predicciones.
-   Data drift.
-   Concept drift.
-   Model drift.
-   Reentrenamiento.
-   Trazabilidad.

## Laboratorios

1.  Construir un pipeline de entrenamiento reproducible.
2.  Comparar modelos y métricas.
3.  Registrar experimentos en MLflow.
4.  Versionar modelos.
5.  Ejecutar inferencia batch.
6.  Desplegar un modelo de forma controlada.
7.  Monitorear cambios en datos y predicciones.
8.  Automatizar una ejecución de entrenamiento.

## Proyecto integrador final

Construir un sistema predictivo de gastos empresariales usando el
proyecto de datos desarrollado en fases anteriores.

Flujo esperado:

1.  Ingesta de datos.
2.  Validación y transformación.
3.  Construcción de features.
4.  Entrenamiento.
5.  Evaluación.
6.  Registro del modelo.
7.  Inferencia batch.
8.  Monitoreo.
9.  Reentrenamiento controlado.

El objetivo no es solamente obtener un modelo con buenas métricas, sino
construir un sistema reproducible, observable y mantenible.

## Criterios de dominio

-   Explicar el ciclo de vida de un modelo.
-   Evitar leakage.
-   Construir pipelines reproducibles.
-   Comparar modelos mediante métricas apropiadas.
-   Registrar experimentos y versiones.
-   Desplegar inferencia.
-   Detectar cambios en los datos y monitorear resultados.

## Recursos

-   Scikit-learn: https://scikit-learn.org/stable/
-   NumPy: https://numpy.org/doc/
-   Pandas: https://pandas.pydata.org/docs/
-   MLflow: https://mlflow.org/docs/latest/
-   Made With ML: https://madewithml.com/
-   Full Stack Deep Learning: https://fullstackdeeplearning.com/

------------------------------------------------------------------------

## 4. Proyecto longitudinal: plataforma de datos de gastos empresariales

Este proyecto debe evolucionar a medida que se completan las fases. No
se debe construir todo desde el principio.

### Contexto

Integrar información procedente de:

-   Una API empresarial con información de eventos.
-   Archivos Excel relacionados con transporte y cuentas por pagar.
-   Otras fuentes que puedan incorporarse posteriormente.

### Evolución por fases

  Fase   Evolución del proyecto
  ------ -------------------------------------------------
  0      Código modular, tipado, pruebas, logging y Git
  1      Modelo relacional y PostgreSQL
  2      Extractor API robusto, paginación y checkpoints
  3      ETL/ELT, Parquet, calidad y modelos analíticos
  4      Docker y orquestación con Airflow
  5      Migración parcial a cloud
  6      Procesamiento distribuido y streaming
  7      Modelo predictivo y MLOps

### Reglas de ingeniería

-   No utilizar información confidencial de la empresa en repositorios
    públicos.
-   Usar datos sintéticos o anonimizados para el portafolio.
-   Separar secretos de código.
-   Documentar las decisiones técnicas.
-   Mantener pruebas automatizadas.
-   Diseñar procesos idempotentes.
-   Registrar errores e incidencias.
-   Poder reproducir el entorno.
-   No agregar tecnologías sin una necesidad arquitectónica concreta.

------------------------------------------------------------------------

## 5. Cómo iniciar cada fase en una conversación nueva

Al abrir una conversación nueva, adjuntar este archivo y copiar el
siguiente mensaje. Cambiar el número de fase según corresponda.

### Prompt de inicio

> Quiero comenzar la Fase \[N\] del roadmap incluido en el archivo
> adjunto.
>
> Actúa como mi profesor y mentor técnico especializado en Data
> Engineering y arquitectura de datos.
>
> **Mi nivel:** intermedio en programación y en formación progresiva
> hacia un nivel profesional de ingeniería de datos.
>
> **Metodología:** profunda, rigurosa y orientada a comprender
> fundamentos, no memorizar herramientas.
>
> **Prioridad:** arquitectura, funcionamiento interno, buenas prácticas
> profesionales y aplicaciones reales.
>
> Para cada tema utiliza esta estructura:
>
> 1.  Objetivos de aprendizaje.
> 2.  Problema que resuelve y motivación.
> 3.  Fundamentos técnicos profundos.
> 4.  Funcionamiento interno y arquitectura.
> 5.  Ejemplos progresivos con código cuando corresponda.
> 6.  Análisis de alternativas y trade-offs.
> 7.  Laboratorio conceptual y práctico.
> 8.  Ejercicios de razonamiento.
> 9.  Recursos: documentación oficial, libros, artículos, videos y
>     blogs.
> 10. Evaluación de comprensión.
>
> No avances automáticamente al siguiente tema. Explica, plantea
> ejercicios, revisa mis respuestas y profundiza en mis errores.
>
> Incluye laboratorios y proyectos integradores cuando aporten valor.
> Utiliza estándares y flujos de trabajo profesionales.
>
> Antes de comenzar, revisa los prerrequisitos de la fase, identifica
> qué conocimientos ya tengo y realiza un diagnóstico breve. No repitas
> contenidos que ya domine: profundiza en ellos o evalúalos.
>
> Mantén continuidad con el proyecto longitudinal de gastos
> empresariales descrito en el roadmap.
>
> Comencemos por el primer tema de la Fase \[N\].

------------------------------------------------------------------------

## 6. Seguimiento y control de avance

Mantener un registro de avance al terminar cada tema o módulo.

  Campo            Qué registrar
  ---------------- ------------------------------------------------
  Fase             Número y nombre
  Tema             Concepto estudiado
  Estado           Pendiente / En curso / Dominado
  Fundamentos      Qué puedo explicar
  Práctica         Laboratorios completados
  Proyecto         Entregables realizados
  Dificultades     Conceptos que debo reforzar
  Evidencia        Repositorio, tests, documentación o resultados
  Siguiente paso   Tema que corresponde continuar

### Definición de "dominado"

Un tema no se considera dominado por haber visto un video o completado
un tutorial. Debo poder:

1.  Explicarlo con mis propias palabras.
2.  Resolver un problema sin seguir instrucciones paso a paso.
3.  Implementarlo.
4.  Probarlo.
5.  Identificar fallos y limitaciones.
6.  Justificar decisiones técnicas.
7.  Relacionarlo con la arquitectura general.

------------------------------------------------------------------------

## 7. Dedicación y estrategia

Como el usuario trabaja y estudia, el roadmap debe adaptarse a una
dedicación sostenible. No se establece una carga semanal rígida.

Prioridades:

1.  Mantener continuidad y profundidad.
2.  Construir evidencia práctica para el portafolio.
3.  No estudiar varias herramientas equivalentes al mismo tiempo.
4.  Priorizar fundamentos transferibles.
5.  Empezar la búsqueda laboral al alcanzar el hito de las fases 0--4.
6.  Continuar las fases avanzadas mientras se gana experiencia
    profesional.

### Regla central

**Primero comprender el problema y los fundamentos; después estudiar la
herramienta; finalmente demostrar que se puede utilizar para construir y
operar un sistema real.**

El objetivo no es acumular tecnologías en el CV. Es desarrollar criterio
de ingeniería.
