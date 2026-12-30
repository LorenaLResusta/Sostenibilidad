---
title: "UD03 · Teoría"
weight: 1
bookToc: true
---

# UD03 · Sostenibilidad en tu profesión

## Resumen del tema

Ya sabes qué son los {{< g "ods" "ODS" >}}. Ahora toca bajarlos a tu mesa de trabajo: qué objetivos dependen de quien administra sistemas o programa, qué **riesgos y oportunidades** traen y qué puedes hacer tú, en la empresa y en casa. La clave es elegir pocas acciones, las que más cambian las cosas, y convertirlas en hábitos.

{{< ra "RA3" >}}

> [!TIP]
> **Desde cero.** Optimizar un programa empieza por medir dónde tarda más, no por retocar líneas al azar. Con tus hábitos pasa lo mismo: primero encuentra lo que más pesa y después cambia eso.

### Objetivos de aprendizaje

- Elegir los ODS más relevantes para tu perfil profesional y justificarlo.
- Analizar los riesgos y las oportunidades de cada uno.
- Proponer acciones profesionales y personales que se puedan comprobar.

---

## 1. Los ODS de quien trabaja en informática

No todos los objetivos dependen igual de ti. Para elegir, pregunta: **¿mi trabajo diario puede mejorarlo o empeorarlo?**

| ODS | Qué puedes hacer desde sistemas (ASIR) | Qué puedes hacer desde desarrollo (DAM y DAW) |
|---|---|---|
| **4** Educación de calidad | Mantener los equipos de un centro educativo | Crear aplicaciones para aprender, sin anuncios ni rastreo |
| **5** Igualdad de género | Equipos y turnos sin sesgos | Revisar textos, imágenes y datos de entrenamiento |
| **7** Energía asequible y limpia | Apagar lo que no se usa y elegir alojamiento renovable | Programar para que el equipo descanse antes |
| **8** Trabajo decente | Guardias repartidas y pagadas | Plazos realistas y derecho a la desconexión |
| **9** Industria e innovación | Infraestructura que aguanta fallos | Software mantenible y abierto |
| **10** Reducir las desigualdades | Dar acceso a quien no tiene equipo | **{{< g "accesibilidad" "Accesibilidad" >}}** desde el diseño |
| **12** Producción y consumo responsables | Alargar la vida de los equipos y gestionar los residuos | Aplicaciones que funcionan en equipos antiguos |
| **13** Acción por el clima | Medir y reducir la huella de la sala de servidores | Páginas ligeras y menos tráfico |
| **16** Instituciones sólidas | Registros, copias y control de acceso | Privacidad desde el diseño |

> [!NOTE]
> En las otras asignaturas ya trabajas estos objetivos sin llamarlos así. Las copias de seguridad de **Seguridad** protegen derechos (ODS 16) y una consulta con índice de **Bases de datos** gasta menos energía (ODS 7).

{{< practicas "ud03-profesion/ud03-teoria#1" >}}

## 2. Riesgos y oportunidades

Cada ODS se puede mirar por las dos caras:

| Cambio que llega | Riesgo para quien no se mueve | Oportunidad para quien se adelanta |
|---|---|---|
| Normas de reparación y de baterías cambiables | Quedarse con equipos que nadie quiere | Taller de reparación y equipos reacondicionados |
| Requisitos de accesibilidad | Rehacer aplicaciones con prisa | Especializarse en auditorías |
| Clientes que piden datos de huella | Perder contratos | Vender alojamiento con informe de consumo |
| Más calor en verano | Averías por temperatura | Rediseñar la refrigeración y ahorrar |
| Desconfianza hacia la IA | Rechazo de la clientela | Explicar qué datos se usan y para qué |

Para decidir por dónde empezar se usa una **{{< g "matrizriesgos" "matriz de riesgos" >}}**: puntúa la **probabilidad** (1 a 3) y el **efecto** (1 a 3) y multiplica.

| Resultado | Qué hacer |
|---|---|
| 6 a 9 | Actuar ya |
| 3 a 4 | Planificar |
| 1 a 2 | Vigilar |

{{< ilustra id="ud03-matriz-riesgos" alt="Matriz de tres por tres con la probabilidad en horizontal y el efecto en vertical. Los resultados 6 y 9 piden actuar ya, 3 y 4 planificar, y 1 y 2 vigilar." pie="Busca la columna de la probabilidad y la fila del efecto: el número es su producto." >}}

```mermaid
flowchart LR
    A[Elige un ODS] --> B[¿Qué puede ir mal?<br/>probabilidad × efecto]
    A --> C[¿Qué se puede ganar?<br/>beneficio y esfuerzo]
    B --> D[Prioriza]
    C --> D
    D --> E[Acción con<br/>responsable y fecha]
```

{{< practicas "ud03-profesion/ud03-teoria#2" >}}

## 3. Lo que sí cambia las cosas

Muchos consejos populares apenas se notan. Estos son los que pesan de verdad en un puesto informático, de más a menos:

| Acción | Por qué funciona |
|---|---|
| **Alargar la vida de los equipos** | Más del 75 % de la huella de un portátil se produce al **fabricarlo** ([Universidad de Michigan](https://css.umich.edu/factsheets/green-it-factsheet)) |
| **Apagar servidores olvidados** | Un servidor consume las 24 horas, todos los días, aunque no haga nada |
| **Ajustar la climatización** | Enfriar una sala mal aislada puede gastar más de la mitad que los propios equipos |
| **Ir a trabajar sin coche** | Los desplazamientos de la plantilla pueden superar a la electricidad de la oficina |
| **Suspender y apagar los puestos** | El monitor encendido de noche no aporta nada |
| **Aligerar vídeos, copias y páginas** | Cada byte se guarda, se copia y se envía muchas veces |

> [!WARNING]
> **Error típico:** centrarse en borrar correos. Su efecto es muy pequeño. Cambiar el portátil dos años más tarde ahorra muchísimo más.

### 3.1 Calcula tu equipo

Cambia los valores y mira qué pesa más, el uso o la fabricación. Los datos de partida son los de un portátil medio de oficina.

{{< huella vatios="30" horas="8" dias="215" fabricacion="215" vida="4" >}}

Prueba a subir la **vida útil** de 4 a 8 años. Después, pon el factor de la electricidad a la mitad. ¿Qué cambio ahorra más?

{{< practicas "ud03-profesion/ud03-teoria#3" >}}

## 4. De la intención al hábito

Una buena intención («gastar menos») se olvida. Una acción **{{< g "smart" "SMART" >}}** se cumple porque es específica, medible, alcanzable, relevante y con fecha.

| Intención | Acción SMART |
|---|---|
| Gastar menos luz | Programar el apagado automático de los 26 puestos a las 20:00 desde el 1 de febrero y comparar la factura de marzo con la del año anterior |
| Reciclar más | Poner un contenedor de residuos electrónicos en el taller y registrar los kilos cada mes |
| Hacer webs ligeras | No publicar ninguna página de más de 1 MB sin justificarlo |

**En la empresa** funciona lo que se hace solo: automatiza el apagado, fija límites de peso en la integración continua y pon la opción sostenible por defecto. **En casa** funciona empezar por una cosa: reparar antes de comprar, elegir segunda mano o llevar los aparatos viejos al ecoparque.

> [!IMPORTANT]
> No cargues todo sobre tus hombros. Los hábitos personales ayudan, pero las decisiones que más pesan son colectivas: qué se compra, qué se fabrica y qué se permite. Tu voto, tu trabajo y tus propuestas también cuentan.

{{< practicas "ud03-profesion/ud03-teoria#4" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué ODS está más relacionado con alargar la vida de los equipos?"
  options: ["ODS 4", "ODS 12", "ODS 14", "ODS 2"]
  answer: 1
  explain: "Producción y consumo responsables."
- q: "Un riesgo tiene probabilidad 3 y efecto 2. ¿Qué haces?"
  options: ["Vigilar", "Planificar", "Actuar ya", "Nada"]
  answer: 2
  explain: "3 × 2 = 6: está en la franja más alta."
- q: "¿Qué ahorra más emisiones con un portátil de oficina en España?"
  options: ["Usar el modo oscuro", "Borrar correos", "Usarlo ocho años en lugar de cuatro", "Cambiarlo cada dos años por uno más eficiente"]
  answer: 2
  explain: "La mayor parte de su huella está en la fabricación, así que conviene repartirla entre más años."
- q: "¿Cuál es una acción SMART?"
  options: ["Ser más verdes", "Reducir el papel", "Bajar un 10 % los kWh de la oficina antes de junio respecto al año anterior", "Concienciar a la plantilla"]
  answer: 2
  explain: "Dice qué, cuánto, cuándo y con qué se compara."
- q: "Una web de trámites que funciona con lector de pantalla contribuye sobre todo a…"
  options: ["ODS 10, reducir las desigualdades", "ODS 13, acción por el clima", "ODS 15, vida terrestre", "ODS 6, agua limpia"]
  answer: 0
  explain: "La accesibilidad permite que nadie se quede fuera."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud03-profesion/ud03-juego/): quiz, parejas y caza de errores.
