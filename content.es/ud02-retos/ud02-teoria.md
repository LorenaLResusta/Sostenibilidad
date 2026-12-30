---
title: "UD02 · Teoría"
weight: 1
bookToc: true
---

# UD02 · Retos ambientales y sociales

## Resumen del tema

El planeta tiene límites y las personas tienen derechos. Cuando una actividad económica supera los primeros o ignora los segundos, aparece un **reto**. En esta unidad conoces los principales retos ambientales y sociales, ves qué parte causa la informática, sigues el camino de un **{{< g "impacto" "impacto" >}}** hasta la persona o el sector que lo sufre y aprendes a elegir medidas que funcionan, solo y en **alianza** con otros.

{{< ra "RA2" >}}

> [!TIP]
> **Desde cero.** Un impacto es como un error en producción. Lo que se ve es el síntoma (la web va lenta), pero hay que seguir la cadena hasta la causa. Con la sostenibilidad se hace igual: del síntoma (falta agua) a la actividad que lo provoca.

### Objetivos de aprendizaje

- Enumerar los principales retos ambientales y sociales.
- Explicar cómo se relacionan con la actividad económica y con la informática.
- Seguir la cadena desde una actividad hasta las personas afectadas.
- Elegir medidas en el orden correcto: evitar, reducir y compensar.
- Justificar por qué hacen falta alianzas.

---

## 1. Los retos ambientales

La ciencia ha definido nueve **{{< g "limites" "límites planetarios" >}}**: zonas seguras para que la Tierra siga siendo estable. Según la [revisión de 2025](https://www.stockholmresilience.org/news--events/general-news/2025-09-24-seven-of-nine-planetary-boundaries-now-breached), ya hemos superado **siete**.

| Límite | ¿Superado? | Relación con la informática |
|---|---|---|
| Cambio climático | Sí | Electricidad de centros de datos y equipos |
| Integridad de la biosfera | Sí | Minas y suelo ocupado |
| Cambios de uso del suelo | Sí | Minas y grandes instalaciones |
| Agua dulce | Sí | Refrigeración y fabricación de chips |
| Nitrógeno y fósforo | Sí | Casi ninguna |
| Sustancias nuevas (plásticos, químicos) | Sí | Residuos electrónicos y plásticos |
| Acidificación del océano | Sí, desde 2025 | Llega con el CO₂ |
| Capa de ozono | No | Se recupera gracias a un acuerdo internacional |
| Aerosoles | No | Humo de centrales y transporte |

> [!NOTE]
> El **ozono** es la prueba de que se puede. El Protocolo de Montreal (1987) prohibió los gases que lo destruían y la capa se está recuperando.

### 1.1 El cambio climático en cuatro ideas

1. Algunos gases, como el CO₂ o el metano, retienen calor. Son los **{{< g "gei" "gases de efecto invernadero" >}}** (GEI).
2. Al quemar carbón, petróleo y gas añadimos más de los que el planeta absorbe.
3. Para sumar gases distintos se usa una unidad común: el **{{< g "co2e" "CO₂ equivalente" >}}** (CO₂e).
4. Hay dos respuestas: **mitigar** (emitir menos) y **adaptarse** (prepararse para las olas de calor, las sequías y las lluvias torrenciales).

{{< practicas "ud02-retos/ud02-teoria#1" >}}

## 2. Los retos sociales

| Reto | Qué significa | Cómo aparece en la informática |
|---|---|---|
| **Pobreza y desigualdad** | Unos 826 millones de personas viven en pobreza extrema (ONU, 2026) | Quién puede pagar un equipo y una conexión |
| **{{< g "brecha" "Brecha digital" >}}** | Personas sin acceso, sin equipo o sin formación | Trámites que solo se hacen por Internet |
| **Trabajo decente** | Salario justo, seguridad y horarios razonables | Fábricas de componentes, moderación de contenidos, guardias |
| **Igualdad** | Las mismas oportunidades para todas las personas | Pocas mujeres en los estudios y puestos técnicos |
| **Salud** | Física y mental | Vida sedentaria, vista, estrés y exceso de avisos |
| **Derechos y privacidad** | Control de los propios datos | Vigilancia y algoritmos que discriminan |

**Detrás de la batería.** El cobalto y el litio de las baterías salen de minas. En algunas se han documentado trabajo infantil y condiciones peligrosas. Por eso el reglamento europeo de baterías incluye la obligación, para las grandes empresas, de investigar de dónde vienen sus materiales.

{{< practicas "ud02-retos/ud02-teoria#2" >}}

## 3. Qué parte es cosa nuestra

La informática ayuda a ahorrar, pero también gasta. Datos para situarse:

| Dato | Valor | Fuente |
|---|--:|---|
| Electricidad de los centros de datos del mundo, 2025 | 485 TWh, cerca del 1,5 % del total | [AIE, citada por Our World in Data](https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use) |
| Previsión para 2030 | Unos 945 TWh, cerca del 3 % | La misma |
| Residuos electrónicos en 2022 | 62 millones de toneladas | [UIT y UNITAR, 2024](https://www.itu.int/en/mediacentre/pages/pr-2024-03-20-e-waste-recycling.aspx) |
| Recogidos y reciclados con registro | 22,3 % | La misma |
| Previsión de residuos para 2030 | 82 millones de toneladas | La misma |

```mermaid
flowchart LR
    M[Minas<br/>metales y agua] --> F[Fábrica<br/>energía y químicos]
    F --> T[Transporte]
    T --> U[Uso<br/>electricidad]
    U --> R[Residuo]
    R -->|si se recupera| F
    R -->|si se tira| V[Vertedero<br/>suelo y agua]
```

### 3.1 El efecto rebote

Cuando algo gasta menos, lo usamos más, y el ahorro desaparece. Es el **{{< g "rebote" "efecto rebote" >}}**. Ejemplo: el almacenamiento es más eficiente cada año, pero guardamos tantos vídeos que el consumo total sube. Por eso hay que mirar **el total**, no solo el gasto por unidad.

{{< practicas "ud02-retos/ud02-teoria#3" >}}

## 4. Del impacto a las personas

Para analizar un impacto, sigue la cadena completa:

**Actividad → aspecto → impacto → a quién afecta**

| Actividad | Aspecto | Impacto | Personas | Sector productivo |
|---|---|---|---|---|
| Refrigerar un centro de datos con agua | Consumo de agua | Menos agua en época de sequía | Vecindario | Agricultura |
| Tirar equipos sin gestionar | Metales pesados | Suelo y agua contaminados | Quienes desmontan sin protección | Pesca, agricultura |
| Quemar combustibles | Emisiones de CO₂ | Olas de calor más frecuentes | Personas mayores y que trabajan al aire libre | Turismo, construcción |
| Exigir disponibilidad total | Horas de trabajo | Estrés y bajas | Plantilla | La propia empresa |

> [!TIP]
> **Busca a quien no está en la reunión.** Casi siempre, quien sufre el impacto no participa en la decisión: vecindario, generaciones futuras o quien trabaja en otro país.

Los retos afectan a todos los sectores, también al nuestro. Una ola de calor hace trabajar más a la refrigeración de los servidores y una inundación puede dejar una sala de máquinas sin servicio.

{{< practicas "ud02-retos/ud02-teoria#4" >}}

## 5. Medidas: primero evitar

No todas las medidas valen lo mismo. El orden es la **{{< g "jerarquia" "jerarquía de mitigación" >}}**:

| Orden | Medida | Ejemplo |
|--:|---|---|
| 1 | **Evitar** | No comprar un servidor que no hace falta |
| 2 | **Reducir** | Consolidar tres servidores poco usados en uno |
| 3 | **Sustituir** | Contratar electricidad renovable |
| 4 | **Compensar** | Pagar un proyecto que absorba lo que no se ha podido evitar |

{{< ilustra id="ud02-jerarquia" alt="Cuatro escalones cada vez más estrechos, en este orden: evitar, reducir, sustituir y compensar." pie="Cuanto más arriba, más se gana. Compensar es siempre lo último." >}}

> [!WARNING]
> **Error típico:** empezar por el final. Plantar árboles para compensar y seguir gastando igual no arregla nada. La **{{< g "compensacion" "compensación" >}}** es para lo que queda después de reducir.

Una buena medida se escribe de forma que se pueda comprobar: **qué** se hará, **quién** se encarga, **cuándo** y **con qué dato** se verá que ha funcionado.

{{< practicas "ud02-retos/ud02-teoria#5" >}}

## 6. Alianzas: nadie puede solo

El **ODS 17** habla de alianzas porque los retos cruzan fronteras y oficios. Un taller puede reparar un portátil, pero necesita que el fabricante venda piezas, que la ley lo exija y que alguien quiera un equipo de segunda mano.

| Tipo de alianza | Ejemplo |
|---|---|
| Empresa y empresa | Varias pymes contratan juntas la recogida de sus residuos electrónicos |
| Empresa y entidad social | Una cooperativa dona equipos revisados a una asociación que forma en competencias digitales |
| Público y privado | Un ayuntamiento abre un taller de reparación con comercios del barrio |
| Dentro de la empresa | Compras, sistemas y administración acuerdan qué equipos se compran y cuándo se cambian |

Trabajar de forma **transversal** significa que la sostenibilidad no es tarea de un departamento. Si compras elige equipos que no se pueden abrir, el taller ya no puede repararlos.

{{< practicas "ud02-retos/ud02-teoria#6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Cuántos de los nueve límites planetarios se han superado según la revisión de 2025?"
  options: ["Dos", "Cinco", "Siete", "Los nueve"]
  answer: 2
  explain: "La acidificación del océano fue el séptimo. Quedan dentro de la zona segura el ozono y los aerosoles."
- q: "Una aplicación nueva gasta la mitad por usuario, pero ahora la usan cinco veces más personas. ¿Qué ha pasado?"
  options: ["Se ha reducido el consumo", "Efecto rebote: el total sube", "Compensación", "Adaptación"]
  answer: 1
  explain: "0,5 × 5 = 2,5 veces el consumo de antes."
- q: "¿Qué se debe hacer primero?"
  options: ["Compensar", "Evitar", "Sustituir", "Publicar un informe"]
  answer: 1
  explain: "Lo que no se consume no hay que reducirlo ni compensarlo."
- q: "Preparar la sala de servidores para una inundación es…"
  options: ["Mitigación", "Adaptación", "Compensación", "Efecto rebote"]
  answer: 1
  explain: "No reduce emisiones: prepara a la empresa para las consecuencias."
- q: "En 2022 se recicló con registro el 22,3 % de 62 millones de toneladas. ¿Cuánto fue, aproximadamente?"
  options: ["2,2 millones", "13,8 millones", "22,3 millones", "48 millones"]
  answer: 1
  explain: "62 × 0,223 = 13,8 millones de toneladas. Del resto no hay registro de un reciclaje adecuado."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud02-retos/ud02-juego/): quiz, parejas y caza de errores.
