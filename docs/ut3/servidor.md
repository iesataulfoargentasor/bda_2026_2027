---
title: "3.4 Cliente, NameNode y DataNodes"
tags:
  - Big Data
  - BDA
  - RA3
---

# 3.4 Cliente, NameNode y DataNodes

Al ejecutar `hdfs dfs -put` dentro de `namenode` coinciden en la misma máquina dos papeles. El programa que lanzáis es un **cliente**. El servicio que mantiene el árbol de directorios es el **NameNode**. Para distinguirlos, pensad qué cambiaría al lanzar la misma orden desde otro equipo configurado para acceder al clúster.

## Antes de guardar el primer bloque

1. **El cliente** resuelve el destino con la URI y la configuración, solicita crear el fichero e indica parámetros como replicación y tamaño de bloque. La aplicación ya debe haber decidido qué bytes va a enviar.
2. **El NameNode** comprueba la ruta, permisos y condiciones de creación. Registra la escritura en curso. Cuando se solicita un bloque, asigna su identificador y propone DataNodes según disponibilidad, espacio y topología.
3. **El cliente** prepara fragmentos y calcula sus CRC mientras recibe bytes de la aplicación. Puede acumular datos en memoria antes de obtener el primer destino. La asignación del bloque es necesaria para enviarlo, no para calcular matemáticamente un CRC.
4. **Los DataNodes** reciben paquetes de datos y sumas. En una cadena de escritura reenvían los paquetes al siguiente destino y almacenan la réplica con sus metadatos. Las confirmaciones vuelven por la cadena. El cliente coordina el cierre con el NameNode.

```mermaid
sequenceDiagram
    participant C as Cliente HDFS
    participant N as NameNode
    participant A as DataNode A
    participant B as DataNode B
    C->>N: Crear la ruta del cierre
    N-->>C: Escritura admitida
    C->>C: Agrupar bytes y calcular CRC
    C->>N: Solicitar bloque
    N-->>C: Bloque y destinos A y B
    C->>A: Paquete con datos y CRC
    A->>B: Reenviar paquete
    B-->>A: Confirmar
    A-->>C: Confirmar cadena
    C->>N: Completar fichero
    N-->>C: Cierre confirmado
```

El dibujo simplifica una escritura con dos destinos. En vuestro Docker básico **solo existe A**. El flujo de bytes va del cliente al DataNode. El NameNode administra el espacio de nombres y el mapa de bloques. Los DataNodes comunican que siguen vivos mediante latidos e informan de sus bloques mediante inventarios.

## Al volver a leer

El cliente solicita ubicaciones al NameNode y lee de una réplica próxima. En una lectura normal con verificación activa calcula los CRC de los fragmentos recibidos y los compara con los almacenados. Si detecta una discrepancia puede probar otra réplica y comunicar la sospecha al NameNode. La recuperación de la redundancia requiere una fuente válida y destinos disponibles.

| Situación | Qué observaríais | Qué comprobar después |
| --- | --- | --- |
| Sin permiso de creación | Falla la solicitud inicial. | Usuario y permisos del directorio padre. |
| Sin destinos aptos | Puede admitirse la ruta y fallar la asignación del bloque. | DataNodes vivos, espacio y política de colocación. |
| Fallo al leer A, B disponible | La lectura podría terminar gracias a B. | Informe de bloques y recuperación del número de copias. |
| Única réplica dañada | El CRC permite detectar el problema. | Disponibilidad de una copia independiente validada. |

## ¿Dónde se ha producido el cambio?

Una tarea de Pentaho transforma el CSV antes de subirlo. Otra lo descarga al día siguiente. ¿Podéis atribuir a Hadoop una diferencia entre la huella previa a Pentaho y la descarga?

??? success "Situad los puntos de control"
    Guardad una huella del original y otra del resultado de Pentaho justo antes de `-put`. La segunda es la referencia para la descarga. Para comprobar la transformación necesitáis además reglas sobre las filas. El NameNode desconoce qué significa «tres noches».

**Para defender el criterio d)**, dibujad qué flechas desaparecerían al pasar de dos DataNodes a uno. Después explicad por qué ejecutar `sha256sum` en la consola de `namenode` no convierte al servicio NameNode en autor de esa huella.

[Arquitectura de HDFS](https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html) · [Comprobadlo en Docker](mantenimiento.md)
