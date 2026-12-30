# Sostenibilidad aplicada al sistema productivo (1708) · Apuntes

Apuntes y prácticas del módulo **1708 · Sostenibilidad aplicada al sistema productivo** (30 h, 2.º de DAM, DAW y ASIR), según el [Real Decreto 659/2023](https://www.boe.es/buscar/act.php?id=BOE-A-2023-16889), anexo VIII. Curso 2026/27. Sitio estático con [Hugo](https://gohugo.io/) y el tema [hugo-book](https://github.com/alex-shpak/hugo-book), con la misma estructura que el resto de asignaturas de la red de FP.

## Estructura

```text
content.es/
├── _index.md                     portada: unidades, RA y horas
├── guia/                         RA/CE, temporalización, entorno, proyecto Marjal Digital, evaluación y glosario
├── ud01-sostenibilidad-asg/      RA1 · Desarrollo sostenible, aspectos ASG, Agenda 2030, estándares, obligaciones legales e inversión responsable
├── ud02-retos/                   RA2 · Límites planetarios, retos sociales, impacto de la informática, jerarquía de medidas y alianzas
├── ud03-profesion/               RA3 · ODS del sector, matriz de riesgos, acciones que más pesan y objetivos SMART
├── ud04-economia-circular/       RA4 · Modelo lineal y circular, ciclo de vida, ecodiseño de equipos y de software
├── ud05-actividad-sostenible/    RA5 · Huella por alcances, PUE, carbono del software, borrado seguro, RAEE y normativa
├── ud06-plan-sostenibilidad/     RA6 · Grupos de interés, doble materialidad, acciones, indicadores, informe y greenwashing
data/curriculo.yaml               RA y CE literales del RD 659/2023
data/enlaces.json                 enlaces entre teoría y prácticas
data/misiones/                    juegos de cada unidad
data/fp_*.json                    datos comunes de la red de FP (no editar a mano: los genera el repositorio FP)
layouts/_shortcodes/huella.html   calculadora de la huella de un equipo
static/recursos/                  datos y programas de las prácticas
```

## Uso local

```bash
git submodule update --init --recursive
hugo server
```

Se publica en GitHub Pages con la Action de `.github/workflows/hugo.yaml` (Settings → Pages → Source: GitHub Actions).
