---
title: "UD04 · Prácticas"
weight: 2
bookToc: true
---

# UD04 · Prácticas

{{< ra "RA4" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [4.1 Autopsia de un equipo](#práctica-41--autopsia-de-un-equipo) | Guiada | ●○○ | 1 | RA4: a, b, c, f |
| [4.2 ¿Lo cambio o lo alargo?](#práctica-42--lo-cambio-o-lo-alargo) | Autónoma | ●●○ | 1 | RA4: c, e |
| [4.3 Adelgaza una web](#práctica-43--adelgaza-una-web) | Guiada | ●●○ | 1,5 | RA4: d, f |
| [Tarea del proyecto · Un servicio circular](#tarea-del-proyecto--un-servicio-circular) | Proyecto | ●●○ | 0,5 | RA4: b, c, d, e, f |
| **Total** | | | **4 h** | |

---

## Práctica 4.1 · Autopsia de un equipo

{{< practica num="4.1" tipo="Guiada" duracion="1 h" nivel="1" ra="RA4: a, b, c, f" entorno="Equipo averiado del taller · destornilladores" entrega="p4_1.md + fotos" >}}

{{< teoria "4.1" >}}

#### Objetivo

Descubrir si un equipo está pensado para usar y tirar o para durar, y decidir su mejor destino.

> [!CAUTION]
> Trabaja con el equipo **apagado, desenchufado y sin batería**. No abras fuentes de alimentación ni monitores antiguos: guardan tensión. No perfores ni dobles baterías de litio.

#### Desarrollo

{{% steps %}}

1. **Identifica** marca, modelo, año y avería conocida.
2. **Desmonta** en orden y cronometra. Anota las herramientas, los tornillos distintos y si hay pegamento.
   {{< ilustra id="ud04-portatil-piezas" alt="Portátil abierto con cinco partes: ventilador, placa base, memoria, disco SSD y batería. La memoria con ranura se amplía y la soldada no; el disco se cambia y se borra aparte; la batería con tornillos se cambia y la pegada es un riesgo." pie="Busca estas piezas y apunta cómo están sujetas. La posición cambia de un modelo a otro." >}}

3. **Puntúa de 0 a 2** estos cinco puntos: se abre sin romper nada, la batería se cambia, la memoria y el disco se amplían, hay manual de reparación en Internet y hay piezas a la venta. Suma sobre 10.
4. **Separa** en una tabla lo que has sacado: pieza, si funciona, y su mejor destino (reutilizar, reparar, recuperar la pieza o reciclar).
5. **Compara** los dos modelos. ¿Qué ha pasado con este equipo en el modelo {{< g "lineal" "lineal" >}}? ¿Qué pasaría en uno {{< g "circular" "circular" >}}? Escribe un beneficio económico y uno ambiental.
6. **Propón un cambio** de diseño que habría subido la nota de reparación.

{{% /steps %}}

#### Lista de comprobación

- [ ] Fotos del desmontaje y tiempo empleado.
- [ ] Nota de reparación sobre 10, explicada.
- [ ] Destino elegido para cada pieza.
- [ ] Comparación entre los dos modelos.
- [ ] Un cambio de diseño propuesto.

---

## Práctica 4.2 · ¿Lo cambio o lo alargo?

{{< practica num="4.2" tipo="Autónoma" duracion="1 h" nivel="2" ra="RA4: c, e" entorno="Hoja de cálculo" entrega="p4_2.ods" >}}

{{< teoria "4.2" >}}

#### Objetivo

Usar un {{< g "acv" "ciclo de vida" >}} sencillo para decidir si conviene renovar un equipo.

#### Desarrollo

{{% steps %}}

1. **La situación.** El taller de Marjal Digital tiene un ordenador de sobremesa de 120 W que se usa 8 horas al día, 215 días al año. Alguien propone cambiarlo por un portátil de 30 W «para contaminar menos». Fabricar el portátil emite 215 kg de {{< g "co2e" "CO₂e" >}}. Factor de la electricidad: 0,258 kg/kWh.
2. **Calcula** el consumo y las emisiones anuales de cada uno.
3. **Averigua** cuántos años tarda el ahorro en compensar la fabricación del portátil.
4. **Cambia las condiciones** y repite: ¿y si el sobremesa estuviera encendido las 24 horas todos los días?, ¿y si el portátil fuera reacondicionado y su fabricación ya estuviera amortizada?
5. **Decide** para cada caso y escribe la regla general que has aprendido.
6. **Investiga.** Busca la ficha de huella (*product carbon footprint*) de un modelo real de Dell, HP o Lenovo. Anota el total, los años de vida que supone y el porcentaje de fabricación.

{{% /steps %}}

<details>
<summary>Comprueba tus cuentas</summary>

- Sobremesa: 206,4 kWh y 53,3 kg al año. Portátil: 51,6 kWh y 13,3 kg. Ahorro: 39,9 kg al año.
- 215 / 39,9 = **5,4 años** para compensar la fabricación.
- Encendido las 24 horas todo el año (los dos equipos): el sobremesa gasta 1051,2 kWh y el portátil 262,8 kWh. Se ahorran 203,4 kg al año y se compensa en poco más de **un año**.
- Con un reacondicionado, el ahorro empieza casi desde el primer día.

</details>

#### Lista de comprobación

- [ ] Los tres casos calculados con fórmulas.
- [ ] Una decisión razonada para cada caso.
- [ ] La regla general escrita con tus palabras.
- [ ] Ficha de un modelo real con su fuente.

---

## Práctica 4.3 · Adelgaza una web

{{< practica num="4.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: d, f" entorno="Python 3 · navegador · Squoosh o GIMP" entrega="carpeta web-ligera + p4_3.md" >}}

{{< teoria "4.3" >}}

#### Objetivo

Aplicar {{< g "ecodiseno" "ecodiseño" >}} a un producto digital y demostrar la mejora con medidas.

{{< descarga "recursos/web/crea_web.py" >}}

{{< descarga "recursos/web/peso.py" >}}

#### Desarrollo

{{% steps %}}

1. **Crea la web pesada** y mídela:

    ```bash
    python3 crea_web.py
    python3 peso.py web-pesada
    ```

    Debe salir un peso por visita de unos **8172 kB**.
2. **Mírala como la ve el navegador.** Ejecuta `python3 -m http.server --directory web-pesada`, abre `http://localhost:8000` con las herramientas de desarrollo (F12), pestaña **Red**. Ordena por tamaño. ¿Qué dos ficheros suman casi todo?
3. **Copia** la carpeta como `web-ligera` y trabaja sobre la copia.
4. **Imágenes.** Convierte las dos a WebP con [Squoosh](https://squoosh.app/) o GIMP. La portada se ve a 640 píxeles de ancho y el logo a 80: guárdalas como mucho al doble de ese tamaño, para pantallas de alta densidad.
5. **Código.** La web solo usa una línea de `biblioteca.js` y una regla de `estilos.css`. Busca cuáles son y quita el resto.
6. **HTML.** Añade el idioma, un título que diga algo, `width`, `height` y un `alt` útil. Pon `loading="lazy"` en la imagen que no se ve al abrir la página.
7. **Mide otra vez** con `peso.py` y rellena una tabla de antes y después. Objetivo: menos de **100 kB**.
8. **Compruébalo.** La página tiene que verse igual que al principio.

{{% /steps %}}

> [!NOTE]
> `peso.py` estima las emisiones con 0,5 kWh por GB, un valor orientativo que cambia mucho según la red. Sirve para **comparar** tus dos versiones, no para publicar una cifra exacta.

#### Lista de comprobación

- [ ] La web ligera pesa menos de 100 kB.
- [ ] Se ve igual que la original.
- [ ] Tabla de antes y después, por fichero.
- [ ] Imágenes con `alt`, `width` y `height`.
- [ ] Explicas qué cambio ha ahorrado más.

---

## Tarea del proyecto · Un servicio circular

{{< practica etiqueta="Proyecto" num="UD04" tipo="Proyecto" duracion="0,5 h" nivel="2" ra="RA4: b, c, d, e, f" entorno="Procesador de textos" entrega="informe_ud04.md" >}}

{{< teoria "4.P" >}}

Escribe el **apartado 4 del informe**: propón a [Marjal Digital](/guia/proyecto-marjal/) **un producto o servicio responsable** que pueda vender. Por ejemplo, portátiles reacondicionados con garantía, alquiler de equipos o auditoría de webs ligeras. Incluye qué «R» aplica, las etapas de su ciclo de vida, dos decisiones de ecodiseño y qué ganan la empresa, la clientela y el entorno frente al modelo de siempre.
