---
title: "Entorno de trabajo"
weight: 4
bookToc: true
---

# Entorno de trabajo

Todo el módulo se puede hacer con un ordenador normal y programas libres o gratuitos.

## Software

| Herramienta | Para qué | Dónde se consigue |
|---|---|---|
| **LibreOffice Calc** u otra hoja de cálculo | Huella, ciclo de vida, matrices e indicadores | [libreoffice.org](https://es.libreoffice.org/) · en Debian ya viene |
| **Python 3** | Los programas de las prácticas 4.3, 5.1 y 5.2. No necesitan instalar nada más | [python.org](https://www.python.org/) · en Debian ya viene |
| **Navegador** | Herramientas de desarrollo (F12) para medir el peso de una web | Firefox, Chromium u otro |
| **Squoosh** o **GIMP** | Convertir imágenes a formatos ligeros | [squoosh.app](https://squoosh.app/) · [gimp.org](https://www.gimp.org/) |
| **diagrams.net** | Dibujar ciclos de vida y cadenas de impacto | [app.diagrams.net](https://app.diagrams.net/) (sin cuenta) |
| **Debian 13** en máquina virtual | Borrado seguro (práctica 5.3), con un **disco extra de 1 GB** | VirtualBox o el Proxmox del aula |

## Material del aula

- **Enchufes medidores de consumo**, uno por grupo si es posible. Sin ellos, la práctica 3.3 se puede hacer con un portátil.
- **Equipos averiados** para la práctica 4.1, con destornilladores de precisión y un recipiente para los tornillos.

> [!CAUTION]
> Los equipos se desmontan **desenchufados y sin batería**. Las fuentes de alimentación y los monitores antiguos **no se abren**.

## Ficheros de datos

Los datos de Marjal Digital son **inventados**, salvo los factores de emisión, que llevan su fuente. Descarga los cuatro ficheros en la [práctica 5.1](/ud05-actividad-sostenible/ud05-practicas/#práctica-51--la-huella-de-una-empresa) y guárdalos juntos:

- **`consumos.csv`**: electricidad, gas, combustible y compras de 2025.
- **`factores.csv`**: kilos de CO₂e por unidad.
- **`inventario.csv`**: equipos, potencia y horas de uso.
- **`huella.py`**: suma las emisiones y simula mejoras.

## Convenciones de estos apuntes

- Las emisiones se dan en **kg o toneladas de CO₂e** y la energía en **kWh**.
- Cada dato del mundo real lleva **año y fuente**. Los datos cambian: comprueba si hay uno más reciente antes de usarlo.
- La normativa está revisada en **diciembre de 2026**.
