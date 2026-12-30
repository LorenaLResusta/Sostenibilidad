---
title: "UD04 · Teoría"
weight: 1
bookToc: true
---

# UD04 · Economía circular y ecodiseño

## Resumen del tema

Hoy casi todo se fabrica, se usa y se tira. La **{{< g "circular" "economía circular" >}}** propone otra cosa: que los materiales den muchas vueltas antes de ser basura. En esta unidad comparas los dos modelos, sigues un producto desde la mina hasta el residuo con el **{{< g "acv" "análisis de ciclo de vida" >}}** y aprendes a diseñar mejor, tanto un equipo como una página web, con criterios de **{{< g "ecodiseno" "ecodiseño" >}}**.

{{< ra "RA4" >}}

> [!TIP]
> **Desde cero.** Una función que se puede reutilizar en diez programas vale más que copiar y pegar diez veces. La economía circular aplica esa idea a los objetos: diseñar piezas que sirvan otra vez.

### Objetivos de aprendizaje

- Describir el modelo lineal y sus problemas.
- Explicar los principios de la economía verde y de la circular.
- Comparar los dos modelos con datos.
- Leer y calcular un ciclo de vida sencillo.
- Aplicar ecodiseño a un producto físico y a uno digital.

---

## 1. El modelo actual: usar y tirar

El modelo **{{< g "lineal" "lineal" >}}** sigue una línea recta: **extraer → fabricar → usar → tirar**. Funciona mientras los materiales sean baratos y haya sitio para los residuos. Tiene tres problemas:

- **Agota recursos.** Los metales de un móvil salen de minas de varios continentes.
- **Genera residuos** a la vez que desperdicia lo que contienen. Los metales de la basura electrónica de 2022 valían unos 91 000 millones de dólares, según la ONU.
- **Necesita vender sin parar.** Por eso le interesa que las cosas duren poco.

### 1.1 Obsolescencia

La **{{< g "obsolescencia" "obsolescencia" >}}** es la pérdida de utilidad de un producto. No siempre está roto:

| Tipo | Qué pasa | Ejemplo |
|---|---|---|
| **Técnica** | Se rompe y no se puede reparar | Memoria soldada a la placa |
| **De software** | Funciona, pero ya no recibe actualizaciones | Un móvil sin parches de seguridad |
| **Percibida** | Funciona, pero parece viejo | Cambiar de modelo cada año |
| **Programada** | Se diseña a propósito para que dure menos | Está perseguida: es una práctica engañosa |

> [!IMPORTANT]
> En informática, el **software** decide muchas veces la fecha de caducidad del hardware. Quien programa también alarga o acorta la vida de los equipos.

{{< practicas "ud04-economia-circular/ud04-teoria#1" >}}

## 2. Economía verde y economía circular

| | Economía verde | Economía circular |
|---|---|---|
| **Pregunta** | ¿Cómo prosperar sin dañar el entorno y sin dejar a nadie atrás? | ¿Cómo mantener los materiales en uso? |
| **Alcance** | Toda la economía: energía, transporte, empleo | Los productos y sus materiales |
| **Ejemplo** | Alimentar un centro de datos con renovables | Montar servidores con piezas recuperadas |

{{< ilustra id="ud04-lineal-circular" alt="Arriba, el modelo lineal: extraer, fabricar, usar y tirar. Abajo, el circular: diseñar, fabricar, usar, recoger y recuperar materiales, que vuelven al diseño. Desde usar sale un atajo que vuelve a usar: reparar y reutilizar." pie="El atajo azul es el que menos gasta: el producto sigue en uso sin volver a la fábrica." >}}

La circular es una parte de la verde. Sus principios, según la Fundación Ellen MacArthur, son tres: **eliminar** residuos y contaminación desde el diseño, **hacer circular** los productos y materiales con su máximo valor y **regenerar** la naturaleza.

### 2.1 Las R, por orden

```mermaid
flowchart TB
    R1[1 Rechazar y reducir<br/>¿De verdad hace falta?] --> R2[2 Reutilizar<br/>otra persona lo usa]
    R2 --> R3[3 Reparar<br/>cambiar la pieza]
    R3 --> R4[4 Reacondicionar<br/>revisar, limpiar, ampliar]
    R4 --> R5[5 Recuperar piezas]
    R5 --> R6[6 Reciclar<br/>volver a material]
```

Cuanto más arriba, más valor se conserva. Reciclar está **al final**, porque destruye el producto y gasta energía para recuperar solo una parte de los materiales.

La **[Ley 7/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809)** de residuos fija un orden parecido en su artículo 8: prevención, preparación para la reutilización, reciclado, otra valorización y eliminación.

{{< practicas "ud04-economia-circular/ud04-teoria#2" >}}

## 3. Por qué compensa

| | Lineal | Circular |
|---|---|---|
| **Materiales** | Siempre nuevos | Recuperados, con menos dependencia de otros países |
| **Coste a corto plazo** | Compra barata | A veces mayor: mejor calidad o reparación |
| **Coste a largo plazo** | Se vuelve a comprar pronto | Menor por año de uso |
| **Empleo** | En la fábrica, a menudo lejos | En el barrio: taller, logística, revisión |
| **Negocio** | Vender unidades | Vender servicio: alquiler, mantenimiento, recompra |

También hay límites. No todo se puede reciclar, un equipo muy antiguo puede gastar demasiado y lo circular no es bueno por sí mismo si hace falta mucho transporte. Por eso hay que **calcular**.

{{< practicas "ud04-economia-circular/ud04-teoria#3" >}}

## 4. El ciclo de vida de un producto

El **análisis de ciclo de vida** (ACV) suma los impactos de todas las etapas, «de la cuna a la tumba». Está normalizado en las normas **ISO 14040 y 14044**.

| Etapa | Qué se cuenta | En un portátil |
|---|---|---|
| 1. Materias primas | Minas, plásticos, agua | Aluminio, cobre, litio |
| 2. Fabricación | Energía y químicos | Chips, placa y pantalla |
| 3. Distribución | Transporte y embalaje | Avión o barco |
| 4. Uso | Electricidad y consumibles | Cargas durante años |
| 5. Fin de vida | Recogida, reciclado | Reutilizar, piezas o residuo |

Pasos de un ACV: definir **qué se compara**, hacer el **inventario** de entradas y salidas, **calcular** los impactos e **interpretar** el resultado. Lo más delicado es el primero. Hay que comparar la misma **{{< g "unidadfuncional" "unidad funcional" >}}**: no «un portátil contra otro», sino «un año de trabajo de oficina».

### 4.1 Un ejemplo con números

Un portátil medio tiene una huella de unos 286 kg de CO₂e y más del 75 % es de producción. Tomamos **215 kg** de fabricación. En uso, con 30 W, 8 horas y 215 días, consume 51,6 kWh al año. Con un factor de 0,258 kg/kWh son **13,3 kg** al año.

| Vida útil | Fabricación por año | Uso por año | Total por año |
|--:|--:|--:|--:|
| 4 años | 53,8 kg | 13,3 kg | **67,1 kg** |
| 6 años | 35,8 kg | 13,3 kg | **49,1 kg** |
| 8 años | 26,9 kg | 13,3 kg | **40,2 kg** |

Doblar la vida del equipo reduce su huella anual un **40 %**.

{{< ilustra id="ud04-vida-util" alt="Barras de la huella anual de un portátil. Con 4 años de vida, 67,1 kg; con 6 años, 49,1 kg; con 8 años, 40,2 kg. El uso no cambia, 13,3 kg; baja la parte de fabricarlo." pie="El uso pesa lo mismo cada año. Lo que baja es la parte de fabricarlo." >}}

> [!WARNING]
> **Error típico:** cambiar un equipo que funciona «porque el nuevo gasta menos». Antes calcula cuántos años tarda el ahorro en pagar la fabricación del nuevo. Lo harás en la práctica 4.2.

{{< practicas "ud04-economia-circular/ud04-teoria#4" >}}

## 5. Ecodiseño de productos

El **ecodiseño** incluye el entorno entre los requisitos desde el primer boceto. Se calcula mejor pronto que tarde: cuando el producto está en la calle, ya casi no se puede cambiar.

| Principio | Pregunta | Buena señal |
|---|---|---|
| **Durar** | ¿Aguantará el uso y las actualizaciones? | Años de soporte publicados |
| **Reparar** | ¿Se abre con herramientas normales? | Tornillos en lugar de pegamento, manual y piezas a la venta |
| **Ampliar** | ¿Se le puede poner más memoria? | Ranuras y componentes estándar |
| **Gastar poco** | ¿Cuánto consume en reposo? | Etiqueta energética, modo de suspensión |
| **Separar** | ¿Se pueden recuperar los materiales? | Piezas marcadas y sin mezclas |

### 5.1 Lo que ya exige Europa

| Norma | Qué pide | Desde cuándo |
|---|---|---|
| **[Reglamento (UE) 2023/1670](https://energy-efficient-products.ec.europa.eu/product-list/smartphones-and-tablets_en)**, móviles y tabletas | Baterías que conserven el 80 % tras 800 ciclos, piezas durante 7 años y actualizaciones del sistema al menos 5 años | 20 de junio de 2025 |
| **Reglamento (UE) 2024/1781**, ecodiseño | Marco para fijar requisitos a casi todos los productos y crear el **pasaporte digital de producto** | Se aplica por fases, según el producto |
| **Directiva (UE) 2024/1799**, derecho a reparar | El fabricante tiene que reparar ciertos productos también fuera de la garantía | 31 de julio de 2026. En España falta la ley que la incorpora |
| **[Reglamento (UE) 2023/1542](https://www.boe.es/buscar/doc.php?id=DOUE-L-2023-81096)**, baterías | Baterías portátiles que se puedan quitar y cambiar | 18 de febrero de 2027, con excepciones |

{{< practicas "ud04-economia-circular/ud04-teoria#5" >}}

## 6. Ecodiseño de software

El software no pesa, pero hace trabajar a equipos que sí. Sus principios:

| Principio | Qué se hace |
|---|---|
| **Hacer solo lo necesario** | Quitar funciones que nadie usa, no cargar lo que no se ve |
| **Enviar menos** | Imágenes modernas y del tamaño justo, compresión, caché |
| **Calcular menos** | Mejores algoritmos, índices, resultados guardados |
| **Guardar menos** | Caducidad para registros y copias, sin duplicados |
| **Funcionar en equipos viejos** | Probar con un móvil de hace cinco años |

En 2025, la portada mediana de una web pesaba **2,86 MB** en ordenador y **2,56 MB** en móvil, según el [Web Almanac](https://almanac.httparchive.org/en/2025/page-weight). Más de un tercio son imágenes y casi una cuarta parte, JavaScript.

### 6.1 Una página que adelgaza

```html
<!-- Antes: 6 MB para una foto que se ve a 640 píxeles -->
<img src="portada.bmp" width="640">

<!-- Después: formato moderno, tamaño justo y carga cuando se necesita -->
<img src="portada.webp" width="640" height="360" loading="lazy"
     alt="Taller de reparación con tres portátiles abiertos">
```

El texto alternativo no ahorra bytes, pero permite que la foto la entienda quien usa un lector de pantalla. Un buen diseño suma: **ligero y accesible**.

> [!TIP]
> **Ligero también es rápido y barato.** Una página que pesa menos carga antes, posiciona mejor en buscadores y gasta menos datos a quien paga por ellos.

{{< practicas "ud04-economia-circular/ud04-teoria#6" >}}

## 7. Leer un proceso de producción

Para saber si un producto es responsable, pregunta por su proceso:

1. **De dónde** salen los materiales y si son reciclados.
2. **Con qué energía** se fabrica.
3. **En qué condiciones** trabaja la gente.
4. **Cuánto dura** y quién lo repara.
5. **Quién lo recoge** al final.

Las respuestas fiables llevan datos y un sello externo. La **etiqueta ecológica europea** (Ecolabel), **TCO Certified** o **EPEAT** revisan estos criterios. La última, muy usada en compras de equipos informáticos, ordena los productos por niveles.

> [!CAUTION]
> Una hoja verde en la caja no es un certificado. Si no dice quién lo comprueba y con qué criterios, es publicidad. En la UD06 aprenderás a detectarlo.

{{< recurso tipo="Interactivo" titulo="Squoosh" autor="Google Chrome Labs" url="https://squoosh.app/" desc="Compara formatos y calidades de imagen en el navegador, sin subir el fichero a ningún servidor." >}}

{{< practicas "ud04-economia-circular/ud04-teoria#7" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué opción conserva más valor de un portátil que funciona?"
  options: ["Reciclarlo", "Recuperar sus piezas", "Que lo use otra persona", "Guardarlo en un cajón"]
  answer: 2
  explain: "Reutilizar va antes que recuperar piezas y reciclar. En el cajón, además, pierde valor cada año."
- q: "Un móvil funciona, pero no recibe parches de seguridad. ¿Qué obsolescencia es?"
  options: ["Técnica", "De software", "Percibida", "Ninguna"]
  answer: 1
  explain: "El hardware va bien: es el software lo que lo deja fuera."
- q: "Comparas dos servidores. ¿Cuál es una buena unidad funcional?"
  options: ["Un servidor", "Un kilo de equipo", "Atender un millón de peticiones", "Un euro"]
  answer: 2
  explain: "Mide el servicio que prestan los dos y permite compararlos."
- q: "Fabricar un equipo emite 215 kg y usarlo 13 kg al año. ¿Cuál es la huella anual si dura cinco años?"
  options: ["228 kg", "56 kg", "43 kg", "13 kg"]
  answer: 1
  explain: "215 / 5 + 13 = 56 kg al año."
- q: "¿Qué cambio reduce más el peso de una página con una foto BMP de 6 MB?"
  options: ["Minificar el CSS", "Pasar la foto a WebP al tamaño en que se ve", "Quitar los comentarios del HTML", "Cambiar el color de fondo"]
  answer: 1
  explain: "Empieza siempre por lo que más pesa: la foto pasa de megas a unas decenas de kilobytes."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud04-economia-circular/ud04-juego/): quiz, parejas y caza de errores.
