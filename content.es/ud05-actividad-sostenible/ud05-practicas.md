---
title: "UD05 · Prácticas"
weight: 2
bookToc: true
---

# UD05 · Prácticas

{{< ra "RA5" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [5.1 La huella de una empresa](#práctica-51--la-huella-de-una-empresa) | Guiada | ●●○ | 1,5 | RA5: d, f |
| [5.2 Código que gasta menos](#práctica-52--código-que-gasta-menos) | Autónoma | ●●● | 1 | RA5: e, f, g |
| [5.3 Jubilar equipos sin dejar rastro](#práctica-53--jubilar-equipos-sin-dejar-rastro) | Guiada | ●●○ | 1 | RA5: a, b, c, h, i |
| [Tarea del proyecto · Plan de reducción](#tarea-del-proyecto--plan-de-reducción) | Proyecto | ●●○ | 0,5 | RA5: d, f, h, i |
| **Total** | | | **4 h** | |

---

## Práctica 5.1 · La huella de una empresa

{{< practica num="5.1" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA5: d, f" entorno="Python 3 · hoja de cálculo" entrega="p5_1.ods + p5_1.md" >}}

{{< teoria "5.1" >}}

#### Objetivo

Calcular la {{< g "huella" "huella de carbono" >}} de Marjal Digital por {{< g "alcances" "alcances" >}} y encontrar dónde actuar.

{{< descarga "recursos/marjal/consumos.csv" "text" >}}

{{< descarga "recursos/marjal/factores.csv" "text" >}}

{{< descarga "recursos/marjal/inventario.csv" "text" >}}

{{< descarga "recursos/marjal/huella.py" >}}

#### Desarrollo

{{% steps %}}

1. **A mano primero.** Abre `consumos.csv` y `factores.csv` en una hoja de cálculo. Calcula las emisiones de cada fila y suma por alcance.
2. **Comprueba** con el programa, que tiene que estar en la misma carpeta que los CSV:

    ```bash
    python3 huella.py --plantilla 24
    ```

    Alcances 1 y 2: **18,76 t**. Con el alcance 3 calculado: **31,82 t**. Si no te coincide, busca la fila con error.
3. **Interpreta.** ¿Cuáles son las tres fuentes más grandes? ¿Alguna te sorprende?
4. **La sala de servidores.** Con `inventario.csv`, calcula los kWh al año de cada equipo. Después calcula el {{< g "pue" "PUE" >}}: los equipos de la sala son los servidores, el NAS y los conmutadores, y la climatización es el resto.
5. **Simula medidas.** Prueba varias combinaciones:

    ```bash
    python3 huella.py --cambio "Electricidad=-20"
    python3 huella.py --cambio "Gas natural=-100" --cambio "Electricidad=15"
    ```

    La segunda sustituye la caldera de gas por una bomba de calor, que gasta algo más de electricidad.
6. **Elige tres medidas** ordenadas por ahorro y esfuerzo.
7. **Duda de tus datos.** ¿Qué falta en el alcance 3? Escribe dos fuentes que no están y cómo conseguirías el dato.

{{% /steps %}}

<details>
<summary>Comprueba el paso 4</summary>

Servidores 6570 kWh, NAS 394,2 y conmutadores 525,6: suman 7489,8 kWh. La climatización gasta 4204,8 kWh. PUE = 11 694,6 / 7489,8 = **1,56**.

Los tres servidores consumen más del doble que los 22 portátiles, los 4 sobremesas y los 26 monitores juntos (2944,6 kWh).

</details>

#### Lista de comprobación

- [ ] La hoja de cálculo coincide con el programa.
- [ ] Las tres fuentes principales, identificadas.
- [ ] PUE calculado.
- [ ] Tres medidas con su ahorro en kg.
- [ ] Dos datos que faltan y cómo obtenerlos.

---

## Práctica 5.2 · Código que gasta menos

{{< practica num="5.2" tipo="Autónoma" duracion="1 h" nivel="3" ra="RA5: e, f, g" entorno="Python 3" entrega="p5_2.md" >}}

{{< teoria "5.2" >}}

#### Objetivo

Reducir la {{< g "sci" "intensidad de carbono" >}} de un programa mejorando el algoritmo y eligiendo la hora.

{{< descarga "recursos/sci/sci.py" >}}

{{< descarga "recursos/sci/cuando.py" >}}

{{< descarga "recursos/sci/intensidad_dia.csv" "text" >}}

#### Desarrollo

{{% steps %}}

1. **Lee** `sci.py` y localiza las funciones `lento` y `rapido`. Las dos dan el mismo resultado. ¿Qué cambia?
2. **Mide.** Usa los vatios que obtuviste en la práctica 3.3 (o 30 si no la hiciste):

    ```bash
    python3 sci.py --vatios 30
    ```

3. **Escala.** Repite con `--clientes 3000`, `6000` y `12000`. Haz una tabla con los segundos de cada versión. ¿Cuántas veces crece cada una al duplicar los datos?
4. **Otra red.** Repite con `--intensidad 80`. ¿Qué parte de la fórmula baja y cuál no? Explica por qué **M** no depende de la electricidad.
5. **El momento.** Una copia tarda 3 horas y gasta 6 kWh. Averigua la mejor franja con `python3 cuando.py --horas 3 --kwh 6`. ¿Cuánto se ahorra respecto a la peor?
6. **Datos de hoy.** Cambia los valores de `intensidad_dia.csv` por los de ayer, a partir de los datos de Red Eléctrica. ¿Sale la misma franja?
7. **Piensa.** ¿Qué tareas de tu empresa pueden esperar y cuáles no?

{{% /steps %}}

> [!NOTE]
> Los tiempos cambian en cada equipo. Fíjate en la **proporción** entre las dos versiones, no en los segundos exactos. La curva del CSV es un ejemplo inventado de un día soleado.

#### Lista de comprobación

- [ ] Explicas por qué una versión es más rápida.
- [ ] Tabla con tres tamaños de datos.
- [ ] Papel de E, I y M explicado con tus resultados.
- [ ] Ahorro entre la mejor franja y la peor.
- [ ] Lista de tareas que pueden esperar.

---

## Práctica 5.3 · Jubilar equipos sin dejar rastro

{{< practica num="5.3" tipo="Guiada" duracion="1 h" nivel="2" ra="RA5: a, b, c, h, i" entorno="Máquina virtual Debian 13 con un disco extra de 1 GB" entrega="p5_3.md + capturas" >}}

{{< teoria "5.3" >}}

#### Objetivo

Organizar la retirada de equipos con criterio circular, {{< g "borrado" "borrado seguro" >}} y cumplimiento de la ley.

> [!CAUTION]
> Hazlo **solo en la máquina virtual**. Comprueba con `lsblk` que `/dev/sdb` es el disco extra de 1 GB y no el del sistema.

#### Desarrollo

{{% steps %}}

1. **Prepara el disco** con un «dato personal» inventado:

    ```bash
    lsblk
    sudo mkfs.ext4 /dev/sdb
    sudo mount /dev/sdb /mnt
    echo "Ficha secreta de la clienta 4711" | sudo tee /mnt/clientes.txt
    sync
    sudo rm /mnt/clientes.txt
    sudo umount /mnt
    ```

2. **Busca lo borrado.** El fichero ya no está, pero mira el disco directamente:

    ```bash
    sudo grep -azc "Ficha secreta" /dev/sdb
    ```

    Si sale 1 o más, el dato sigue ahí. La opción `-z` separa por ceros, para no leer como una sola línea todo el espacio vacío del disco.
3. **Borra de verdad** y vuelve a buscar:

    ```bash
    sudo shred -v -n 1 -z /dev/sdb
    sudo grep -azc "Ficha secreta" /dev/sdb
    ```

    Ahora tiene que salir **0**.
4. **Decide el destino.** Marjal Digital retira 6 portátiles de 2017 que arrancan, 2 monitores rotos, 1 SAI con la batería hinchada y 1 servidor de 2012 que funciona. Usa el diagrama del [apartado 5](/ud05-actividad-sostenible/ud05-teoria/#5-retirar-equipos-bien) y rellena: equipo, ¿aparato usado o RAEE?, borrado que necesita, destino y justificante.
5. **Compara** con el modelo lineal: ¿qué habría pasado con esos diez equipos? Escribe dos beneficios de la forma circular.
6. **Busca un gestor** autorizado de {{< g "raee" "residuos electrónicos" >}} cercano y el ecoparque de tu municipio. Anota qué admite cada uno.
7. **Escribe el procedimiento** en diez líneas como máximo, para que otra persona lo pueda seguir.

{{% /steps %}}

#### Lista de comprobación

- [ ] Captura del dato encontrado después de `rm`.
- [ ] Captura con 0 resultados después de `shred`.
- [ ] Los diez equipos con destino y justificante.
- [ ] Gestor y ecoparque localizados.
- [ ] Procedimiento de diez líneas que cita la norma aplicada.

---

## Tarea del proyecto · Plan de reducción

{{< practica etiqueta="Proyecto" num="UD05" tipo="Proyecto" duracion="0,5 h" nivel="2" ra="RA5: d, f, h, i" entorno="Procesador de textos" entrega="informe_ud05.md" >}}

{{< teoria "5.P" >}}

Escribe el **apartado 5 del informe**: la huella de [Marjal Digital](/guia/proyecto-marjal/) por alcances (con el año, los factores y el método usados) y un **plan de reducción a cinco años**. Pon un objetivo en porcentaje sobre los alcances 1 y 2, las medidas que lo consiguen, quién se encarga y cuándo. Añade el procedimiento de retirada de equipos y la norma que cumple cada parte.
