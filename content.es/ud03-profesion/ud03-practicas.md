---
title: "UD03 · Prácticas"
weight: 2
bookToc: true
---

# UD03 · Prácticas

{{< ra "RA3" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [3.1 Los ODS de mi oficio](#práctica-31--los-ods-de-mi-oficio) | Guiada | ●○○ | 0,75 | RA3: a |
| [3.2 Matriz de riesgos y oportunidades](#práctica-32--matriz-de-riesgos-y-oportunidades) | Autónoma | ●●○ | 0,75 | RA3: b |
| [3.3 Mi puesto de trabajo, medido](#práctica-33--mi-puesto-de-trabajo-medido) | Guiada | ●○○ | 0,5 | RA3: c |
| [Tarea del proyecto · Los ODS de Marjal Digital](#tarea-del-proyecto--los-ods-de-marjal-digital) | Proyecto | ●●○ | 0,5 | RA3: a, b, c |
| **Total** | | | **2,5 h** | |

---

## Práctica 3.1 · Los ODS de mi oficio

{{< practica num="3.1" tipo="Guiada" duracion="0,75 h" nivel="1" ra="RA3: a" entorno="Navegador · InfoJobs, LinkedIn o similar" entrega="p3_1.md" >}}

{{< teoria "3.1" >}}

#### Objetivo

Elegir, con pruebas, los tres {{< g "ods" "ODS" >}} en los que más puedes influir en tu futuro puesto.

#### Desarrollo

{{% steps %}}

1. **Busca dos ofertas de empleo** reales de tu perfil (sistemas, multiplataforma o web). Copia las tareas, sin datos personales de nadie.
2. **Subraya** las tareas que gastan recursos, afectan a personas o manejan datos.
3. **Relaciona** cada tarea subrayada con un ODS. Escribe la relación en una frase: «Si hago bien *tarea*, mejora *ODS* porque…».
4. **Ordena** los ODS por la influencia que tendrías y quédate con **tres**.
5. **Comparte.** En una pizarra común, cada persona pone sus tres. ¿Coinciden quienes van a sistemas y quienes van a desarrollo? Explica una diferencia.

{{% /steps %}}

#### Lista de comprobación

- [ ] Dos ofertas con las tareas subrayadas.
- [ ] Una frase completa por cada relación.
- [ ] Tres ODS elegidos y ordenados.
- [ ] Una diferencia entre perfiles explicada.

---

## Práctica 3.2 · Matriz de riesgos y oportunidades

{{< practica num="3.2" tipo="Autónoma" duracion="0,75 h" nivel="2" ra="RA3: b" entorno="Hoja de cálculo" entrega="p3_2.ods" >}}

{{< teoria "3.2" >}}

#### Objetivo

Construir una {{< g "matrizriesgos" "matriz" >}} que ayude a decidir por dónde empezar.

#### Desarrollo

{{% steps %}}

1. **Prepara la hoja** con estas columnas: ODS, cambio que llega, riesgo, probabilidad (1-3), efecto (1-3), resultado, oportunidad, beneficio (1-3) y esfuerzo (1-3).
2. **Rellena seis filas** con tus tres ODS de la práctica 3.1: dos cambios por cada uno.
3. **Calcula** el resultado con una fórmula. Colorea con formato condicional: rojo de 6 a 9, amarillo de 3 a 4 y verde de 1 a 2.
4. **Elige.** Marca el riesgo más alto y la oportunidad con más beneficio y menos esfuerzo.
5. **Defiende** tu elección ante otra pareja en un minuto. Si te convencen de cambiar una nota, cámbiala y anota el motivo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Seis filas completas.
- [ ] Fórmula y formato condicional funcionando.
- [ ] Un riesgo y una oportunidad elegidos.
- [ ] Al menos una nota revisada tras el debate, o la razón para mantenerla.

---

## Práctica 3.3 · Mi puesto de trabajo, medido

{{< practica num="3.3" tipo="Guiada" duracion="0,5 h" nivel="1" ra="RA3: c" entorno="Enchufe medidor · calculadora de la teoría" entrega="p3_3.md" >}}

{{< teoria "3.3" >}}

#### Objetivo

Medir cuánto gasta tu puesto y encontrar la acción que más ahorra.

#### Desarrollo

{{% steps %}}

1. **Mide** con el enchufe medidor la potencia del equipo del aula y de su monitor: en reposo, navegando, compilando o reproduciendo un vídeo, suspendido y apagado. Anota los vatios de cada caso.
   {{< ilustra id="ud03-enchufe-medidor" alt="El medidor se conecta a la pared y el equipo se enchufa al medidor, que muestra 31,4 vatios en su pantalla." pie="El medidor va entre la pared y el equipo." >}}

2. **Sin medidor:** en un portátil con Linux, desconecta el cargador y ejecuta `upower -i $(upower -e | grep BAT)`. Mira la línea `energy-rate`, que está en vatios.
3. **Calcula** el año con la [calculadora de la teoría](/ud03-profesion/ud03-teoria/#31-calcula-tu-equipo): usa los vatios medios de una jornada.
4. **Compara tres acciones:** apagar el monitor en los descansos (1 hora al día), apagar el equipo por la noche si ahora se queda suspendido y usar el equipo dos años más. ¿Cuál ahorra más kg de {{< g "co2e" "CO₂e" >}} al año?
5. **Comprométete.** Escribe una acción {{< g "smart" "SMART" >}} para el aula y otra para casa.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla con los vatios de cada estado.
- [ ] Consumo y emisiones al año.
- [ ] Las tres acciones comparadas con números.
- [ ] Dos acciones SMART.

---

## Tarea del proyecto · Los ODS de Marjal Digital

{{< practica etiqueta="Proyecto" num="UD03" tipo="Proyecto" duracion="0,5 h" nivel="2" ra="RA3: a, b, c" entorno="Procesador de textos" entrega="informe_ud03.md" >}}

{{< teoria "3.P" >}}

Escribe el **apartado 3 del informe**. Elige los **tres ODS prioritarios** de [Marjal Digital](/guia/proyecto-marjal/) y descarta uno que parezca importante pero no lo sea para esta empresa, con su motivo. Para cada ODS elegido añade un riesgo, una oportunidad y una acción {{< g "smart" "SMART" >}} con responsable y fecha.
