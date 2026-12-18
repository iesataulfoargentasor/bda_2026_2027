---
title: Inicio
---

<p class="brand-logo" markdown="1">
![Logo del IES Ataúlfo Argenta](assets/branding/logo-ies-ataulfo-argenta.png)
</p>

# Big Data Aplicado

Apuntes del módulo **BDA** (código **5075**) del *Curso de especialización en Inteligencia Artificial y Big Data* del IES Ataúlfo Argenta (Cantabria).

Este sitio reúne la teoría de aula, reescrita para que puedas consultarla desde cualquier dispositivo: búsqueda, modo oscuro y ejemplos listos para copiar.

Las **entregas evaluables** y los cuestionarios siguen en el aula Moodle (educantabria).

## Qué módulo es

El Real Decreto [279/2021](https://www.boe.es/eli/es/rd/2021/04/20/279) fija el currículo básico. **Big Data aplicado** dura **75 horas** (8 ECTS) y forma para aplicar soluciones de Big Data, gestionar el almacenamiento y apoyar la toma de decisiones de negocio.

El sitio cubre la **[UT1](ut1/ra1.md)** (diseñar la solución: ingesta, formato, Pentaho), la **[UT2](ut2/ra2.md)** (gestionar el sistema: HDFS, cómputo distribuido, NoSQL/Mongo, réplicas) y la **[UT3](ut3/ra3.md)** (verificar el cierre y recuperar los datos).

## Unidades de trabajo

### U.T. 1. Gestión de soluciones de almacenamiento

Del problema de negocio al dato usable: las 5 Vs, clústeres, almacenes, ingesta, formatos y Pentaho.

- [La unidad](ut1/index.md)
- [El caso: grupo hotelero](ut1/caso-hotel.md)
- [RA1 y criterios de evaluación](ut1/ra1.md)
- [1.1 Por qué Big Data y las 5 Vs](ut1/por-que-big-data.md)
- [1.2 Clústeres](ut1/clusters.md)
- [1.3 Almacenamiento](ut1/almacenamiento.md)
- [Taller: AWS Academy y S3](ut1/aws-academy-s3.md)
- [1.4 Procesamiento](ut1/procesamiento.md)
- [1.5 Arquitectura y ecosistema](ut1/arquitectura.md)
- [1.6 Ingesta de datos](ut1/ingesta.md)
- [1.7 Formatos de datos](ut1/formatos.md)
- [1.8 Pentaho](ut1/pentaho.md)
- [Práctica integradora con Pentaho](ut1/tarea-clase.md)
- [Autoevaluación](ut1/autoevaluacion.md)

### U.T. 2. Gestión de sistemas de almacenamiento y su ecosistema

Hadoop/HDFS, MapReduce y YARN, familias NoSQL, MongoDB, modelado, réplicas y PyMongo. El sistema **aguanta** volumen, **fallos** y **crece** añadiendo nodos o módulos.

- [La unidad](ut2/index.md)
- [RA2 y criterios de evaluación](ut2/ra2.md)
- [2.1 Por qué un almacén masivo](ut2/por-que-almacenamiento.md)
- [2.2 Ecosistema Hadoop](ut2/ecosistema.md)
- [2.3 HDFS](ut2/hdfs.md)
- [2.4 Computación distribuida](ut2/computacion-distribuida.md)
- [2.5 Familias NoSQL](ut2/nosql.md)
- [2.6 MongoDB](ut2/mongodb.md)
- [2.7 Modelado documental](ut2/modelado.md)
- [2.8 Réplicas y particiones](ut2/replicas-shards.md)
- [2.9 MongoDB y Python](ut2/pymongo.md)
- [Práctica Integradora de la UT2](ut2/practica-integradora.md)
- [Autoevaluación](ut2/autoevaluacion.md)

### U.T. 3. Integridad de datos y mantenimiento de sistemas de ficheros

El fichero de cierre se lee sin errores, pero el informe suma 68 noches donde Finanzas esperaba 62. ¿Publicamos el panel de las 8:00?

- [La unidad](ut3/index.md)
- [RA3 y criterios de evaluación](ut3/ra3.md)
- [3.1 Calidad e integridad](ut3/calidad.md)
- [3.2 Volumen, riesgo y sobrecarga](ut3/volumen.md)
- [3.3 Sumas de verificación](ut3/checksums.md)
- [3.4 Cliente, NameNode y DataNodes](ut3/servidor.md)
- [3.5 Diagnóstico y mantenimiento de HDFS](ut3/mantenimiento.md)
- [3.6 Migración y recuperación con DistCp](ut3/migracion.md)
- [Taller de configuración en AWS EMR](ut3/emr.md)
- [Práctica integradora de la UT3](ut3/practica-integradora.md)
- [Autoevaluación](ut3/autoevaluacion.md)

## Cómo navegar

- Usa el **menú lateral** para saltar entre apartados.
- La **tabla de contenidos** de la derecha recorre los epígrafes de cada página.
- La **búsqueda** del encabezado localiza un concepto (`Parquet`, `HDFS`, `Spoon`…).

!!! tip "Cómo estudiar"
    Lee el apartado, completa la [práctica integradora con Pentaho](ut1/tarea-clase.md) y la [transición a la UT2](ut1/transicion-ut2.md) (500 GB, un portátil), responde las autoevaluaciones ([UT1](ut1/autoevaluacion.md), [UT2](ut2/autoevaluacion.md), [UT3](ut3/autoevaluacion.md)) y luego practica en Moodle. El test no sustituye a las pruebas del aula.

!!! info "Origen del material"
    Estos apuntes parten del temario de aula (eXeLearning UT1, PDF de Pentaho, ecosistema Hadoop/NoSQL del ciclo; licencia de partida [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) en los paquetes eXe). Se han reorganizado para el curso **2026/2027**.
