---
title: "UD05 · Teoría"
weight: 1
bookToc: true
---

# UD05 · Actividad sostenible

## Resumen del tema

En esta unidad pasas a la acción. Primero **mides** cuánto emite una organización con su **{{< g "huella" "huella de carbono" >}}**. Después **reduces**: sala de servidores, puestos, software y horarios. Por último, **cumples**: qué hacer con los equipos que se retiran, cómo borrar sus datos y qué normas ambientales afectan a una empresa informática.

{{< ra "RA5" >}}

> [!TIP]
> **Desde cero.** Es lo mismo que depurar un programa: mides, encuentras el cuello de botella, cambias una cosa y vuelves a medir. Sin la primera medida no sabrás si has mejorado.

### Objetivos de aprendizaje

- Revisar una actividad con la mirada de la economía circular.
- Calcular la huella de carbono de una organización por alcances.
- Reducir el consumo de una sala de servidores y de un programa.
- Retirar equipos de forma segura y legal.
- Identificar la normativa ambiental que se aplica en cada caso.

---

## 1. De la teoría a tu taller

En la [UD04](/ud04-economia-circular/ud04-teoria/) comparaste el modelo lineal y el circular con un producto. Ahora los comparas con una **actividad**: renovar los equipos de una oficina.

| Paso | Forma lineal | Forma circular |
|---|---|---|
| **Decidir** | Se cambian todos a los cuatro años | Se cambia el que ya no cumple su función |
| **Comprar** | El más barato | Con piezas, años de soporte y consumo conocidos |
| **Usar** | Hasta que falla | Con mantenimiento: limpieza, disco, memoria y batería |
| **Retirar** | Contenedor | Otro uso, donación, piezas o gestor autorizado |

Cada paso tiene una persona responsable. Si nadie se encarga de «retirar», los equipos acaban en un armario durante años.

{{< practicas "ud05-actividad-sostenible/ud05-teoria#1" >}}

## 2. Medir: la huella de carbono

La **huella de carbono** suma los gases de efecto invernadero de una actividad durante un año, en **CO₂ equivalente**. La fórmula básica cabe en una línea:

**emisiones = dato de actividad × {{< g "factor" "factor de emisión" >}}**

### 2.1 Los tres alcances

| {{< g "alcances" "Alcance" >}} | Qué incluye | En una empresa informática |
|--:|---|---|
| **1** | Lo que se quema en instalaciones y vehículos propios | Caldera, furgoneta, gases del aire acondicionado |
| **2** | La electricidad comprada | Oficina y sala de servidores |
| **3** | Todo lo demás de la cadena | Equipos comprados, desplazamientos de la plantilla, nube, uso de lo que se vende |

{{< ilustra id="ud05-alcances" alt="Tu empresa en el centro con el alcance 1: caldera, furgoneta y gases del aire acondicionado. A la izquierda, el alcance 2, la electricidad comprada, y el alcance 3 anterior: equipos, nube y viajes al trabajo. A la derecha, el alcance 3 posterior: uso y residuo de lo que vendes." pie="Para saber el alcance, pregunta de dónde sale el gas." >}}

En informática, el alcance 3 suele ser el mayor y el más difícil de medir.

### 2.2 Los factores

En España los publica el **Ministerio para la Transición Ecológica** (MITECO). Estos son los de **2025** que aparecen en su [guía de mayo de 2026](https://www.miteco.gob.es/content/dam/miteco/es/cambio-climatico/temas/mitigacion-politicas-y-medidas/guia_huella_carbono_tcm30-479093.pdf):

| Fuente | Factor |
|---|--:|
| Electricidad sin garantía de origen (ejemplo de comercializadora) | 0,258 kg CO₂e/kWh |
| Electricidad con garantía de origen renovable | 0 kg CO₂e/kWh |
| Gas natural | 0,182 kg CO₂e/kWh |
| Gasolina E5, en turismos | 2,249 kg CO₂e/litro |
| Gasóleo B7, en furgonetas | 2,505 kg CO₂e/litro |

**Ejemplo.** 38 400 kWh de electricidad × 0,258 = 9907 kg, es decir, **9,9 toneladas** de CO₂e.

> [!WARNING]
> **Dos formas de contar la electricidad.** El factor de tu comercializadora depende de tu **contrato** (método de mercado). El de la red del país depende de **dónde estás** (método de ubicación). Dan resultados distintos. Escribe siempre cuál has usado y no los mezcles. La norma voluntaria europea pide el de ubicación.

Los factores **cambian cada año**. Usa siempre los del año de tus datos.

{{< practicas "ud05-actividad-sostenible/ud05-teoria#2" >}}

## 3. Reducir en la sala de servidores

### 3.1 El PUE

El **{{< g "pue" "PUE" >}}** mide cuánta energía de la sala llega de verdad a los equipos:

**PUE = energía total de la sala / energía de los equipos informáticos**

El ideal es 1. Un valor de 1,56 significa que, por cada kWh de cálculo, se gastan otros 0,56 en refrigeración y otros servicios.

| Medida | Efecto |
|---|---|
| **Apagar servidores sin uso** | Ahorra su consumo y su refrigeración |
| **Virtualizar y consolidar** | Un servidor al 50 % gasta menos que cinco al 10 % |
| **Separar pasillos fríos y calientes** | El aire frío no se mezcla con el caliente |
| **Subir la temperatura de consigna** | Dentro de los márgenes del fabricante, no hace falta una nevera |
| **Aprovechar el aire exterior** | En invierno refrigera casi gratis |

{{< ilustra id="ud05-pasillos" alt="Planta de una sala con dos filas de armarios. El aire frío entra por delante desde los pasillos fríos y sale caliente por detrás a un pasillo común, de donde vuelve al climatizador." pie="Los armarios se colocan espalda con espalda para juntar todo el aire caliente en un pasillo." >}}

> [!CAUTION]
> El PUE no dice si el trabajo de los servidores es útil. Si apagas uno que no hacía nada y no tocas la refrigeración, el consumo **baja** pero el PUE **empeora**. Mira siempre también los kWh totales.

### 3.2 ¿Y si lo subo a la nube?

Un proveedor grande suele aprovechar mejor sus máquinas, pero la nube no es gratis para el planeta. Ahorra si **apagas lo que no usas** y dimensionas bien. Si dejas máquinas encendidas «por si acaso», solo has cambiado el consumo de sitio. Pide al proveedor su PUE, el agua que gasta y la región donde estarán tus datos.

{{< practicas "ud05-actividad-sostenible/ud05-teoria#3" >}}

## 4. Reducir con el software

La norma **ISO/IEC 21031:2024** define la **{{< g "sci" "intensidad de carbono del software" >}}** (SCI):

**SCI = ((E × I) + M) / R**

| Letra | Qué es | Ejemplo |
|---|---|---|
| **E** | Energía que consume, en kWh | 0,03 kWh |
| **I** | Intensidad de carbono de la electricidad, en g/kWh | 258 |
| **M** | Parte de la fabricación del equipo que le toca, en g | 20 |
| **R** | Unidad funcional | 1000 peticiones |

Con esos valores: (0,03 × 258 + 20) / 1 = **27,7 g por cada 1000 peticiones**.

Hay tres caminos para bajarla: **gastar menos energía**, **usar menos hardware** y **elegir el momento y el lugar**. La norma no permite restar compensaciones: solo cuenta lo que se deja de emitir.

### 4.1 Elegir el momento

La electricidad no contamina igual a todas horas. A mediodía hay mucha solar. Al anochecer entran más centrales de gas. Una tarea que puede esperar, como una copia completa, un entrenamiento o un informe, se puede programar en las horas más limpias:

```bash
# Copia completa los domingos a las 13:00, con mucha energía solar
0 13 * * 0  /usr/local/bin/copia_completa.sh
```

Puedes ver la generación de cada momento en la web de [Red Eléctrica](https://www.ree.es/es/datos/generacion).

{{< practicas "ud05-actividad-sostenible/ud05-teoria#4" >}}

## 5. Retirar equipos bien

Un equipo que ya no usas puede ser dos cosas muy distintas:

- **Aparato usado:** funciona o se puede reparar y alguien lo va a utilizar. Se vende, se dona o cambia de puesto.
- **{{< g "raee" "RAEE" >}}:** es un residuo. Solo lo puede tratar un **gestor autorizado**.

```mermaid
flowchart TB
    A[Equipo que se retira] --> B[Copia lo que haga falta<br/>y borra los datos]
    B --> C{¿Funciona o se<br/>puede reparar?}
    C -->|Sí| D[Otro puesto,<br/>venta o donación]
    C -->|No| E{¿Tiene piezas útiles?}
    E -->|Sí| F[Recupera las piezas]
    E -->|No| G[Gestor autorizado]
    F --> G
    G --> H[Guarda el justificante]
```

### 5.1 Borrar de verdad

{{< ilustra id="ud05-borrado" alt="Tres estados de un disco. Antes, el índice apunta a los datos. Después de rm, el índice desaparece y los datos siguen. Después de shred, todas las celdas están sobrescritas." pie="Así queda un disco magnético. En la práctica 5.3 lo verás con tus propios ojos." >}}

Borrar un fichero o formatear rápido **no elimina** los datos. Los métodos se llaman **{{< g "borrado" "borrado seguro" >}}** y dependen del soporte:

| Soporte | Método | Orden en Linux |
|---|---|---|
| Disco magnético | Sobrescribir todo | `shred -v -n 1 /dev/sdX` |
| SSD NVMe | Orden de borrado del propio disco | `nvme format /dev/nvme0n1 --ses=1` |
| SSD SATA | *Secure Erase* del fabricante | Herramienta del fabricante o `hdparm` |
| Averiado o muy sensible | Destrucción física certificada | — |

> [!CAUTION]
> Estas órdenes **destruyen los datos sin preguntar**. Comprueba el dispositivo con `lsblk` antes de ejecutarlas y practica solo en una máquina virtual. En un SSD, `shred` no es fiable, porque el disco reparte las escrituras.

Lo más cómodo es prevenir: si el disco está **cifrado** desde el primer día, basta con destruir la clave.

{{< practicas "ud05-actividad-sostenible/ud05-teoria#5" >}}

## 6. La normativa ambiental

| Norma | Qué te afecta |
|---|---|
| **[Ley 7/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809)**, residuos | Separar los residuos, entregarlos a un gestor autorizado y guardar los justificantes |
| **[RD 110/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-1762)**, RAEE | Las tiendas recogen gratis el aparato viejo al comprar uno equivalente. Las de 400 m² o más aceptan, sin compra, aparatos de menos de 25 cm. Antes de reutilizar un equipo se borran los datos personales con software certificado |
| **[RD 214/2025](https://www.boe.es/buscar/act.php?id=BOE-A-2025-7439)**, huella | Cálculo anual y plan de reducción, si la empresa está obligada (UD01) |
| **[RD 1032/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24439)**, centros de datos | Requisitos de energía y agua para los que pidan conexión a la red con 10 MW o más. Desde 500 kW informáticos, deben enviar sus datos de eficiencia cada año |
| **Ordenanza municipal** | Horarios, contenedores y ecoparque de tu municipio |

> [!NOTE]
> El **RD 1032/2026** se publicó el 21 de noviembre de 2026. Una sala de servidores de pyme queda muy por debajo de sus límites, pero los grandes centros de datos donde alojas tus webs no.

{{< practicas "ud05-actividad-sostenible/ud05-teoria#6" >}}

## Autoevaluación

{{< quiz >}}
- q: "La electricidad que compra una empresa es de alcance…"
  options: ["1", "2", "3", "Ninguno, si es renovable"]
  answer: 1
  explain: "La quema la central, no la empresa, pero la empresa la consume. Aunque sea renovable, sigue siendo alcance 2 con factor bajo o cero."
- q: "Una sala gasta 12 000 kWh y sus equipos informáticos 8000. ¿Cuál es el PUE?"
  options: ["0,67", "1,2", "1,5", "4000"]
  answer: 2
  explain: "12 000 / 8000 = 1,5."
- q: "¿Qué orden borra bien un SSD NVMe?"
  options: ["`rm -rf /`", "`shred`", "`nvme format` con `--ses=1`", "Formato rápido"]
  answer: 2
  explain: "La orden la ejecuta el propio disco sobre todas sus celdas. shred no es fiable en un SSD."
- q: "Compras un móvil nuevo. ¿Qué tiene que hacer la tienda con el viejo?"
  options: ["Nada", "Recogerlo gratis si se lo entregas", "Cobrarte el reciclaje", "Pagarte su valor"]
  answer: 1
  explain: "Lo dice el RD 110/2015: un aparato equivalente por otro, sin coste."
- q: "¿Cuál de estas acciones NO baja el SCI?"
  options: ["Mejorar el algoritmo", "Ejecutar la tarea a mediodía", "Usar menos servidores", "Comprar compensaciones de carbono"]
  answer: 3
  explain: "La norma excluye las compensaciones: solo cuentan las emisiones que se evitan."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud05-actividad-sostenible/ud05-juego/): quiz, parejas y caza de errores.
