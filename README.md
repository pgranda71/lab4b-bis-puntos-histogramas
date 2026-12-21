# Práctica guiada 4b-bis: Puntos e histogramas con datos del piloto Express

**Caso empresarial:** RetailAndina S.A., cadena ecuatoriana de tiendas de consumo masivo.

## El contexto

RetailAndina abrió un **piloto de cuatro tiendas de conveniencia** (RetailAndina Express) y gerencia quiere entender cómo se comportan las ventas diarias antes de decidir si escala el formato. Las diapositivas /95–/96 del curso mostraron dos herramientas para variables cuantitativas: el **gráfico de puntos** (un punto por observación) y el **histograma** (la forma de la distribución en intervalos). Esta práctica las reproduce con datos del piloto y las lleva un paso más allá: **el histograma general mezcla dos grupos —laborables y fines de semana— y hay que separarlos antes de interpretar**.

**Tu rol:** analista del equipo de BI. Construyes el gráfico de puntos, decides el número de intervalos del histograma con criterio, comparas los tipos de día e identificas los días atípicos. La pregunta que debes poder responder al final: **¿cómo se distribuyen las ventas diarias del piloto y qué días se salen del patrón?**

> Esta práctica **complementa** los Laboratorios 4b (histogramas y densidad) y 4c (cajas y puntos): trabaja la primera mitad de la sección 4.3 y se puede usar antes, durante o después de esos labs.

## Qué vas a practicar

- Un punto por observación: strip plot con jitter reproducible.
- Lectura de forma, centro, dispersión y valores extremos.
- Elección de intervalos (bins) con criterio, comparando 10, 20 y 40.
- La diferencia entre la distribución general y la distribución **por grupo**.
- Media vs. mediana cuando hay valores atípicos.
- El mismo análisis en **pandas/matplotlib** y en **R/ggplot2**.

## Archivos del repositorio

- `README.md`: este documento, con el contexto y las tareas.
- `informe.md`: el informe para gerencia (entregable; la plantilla indica qué secciones completar).
- `data/ventas_express.csv`: 120 registros = 4 tiendas × 30 días (24/10/2026–22/11/2026); datos sintéticos del piloto, semilla 2026.
- `scripts/practica_puntos_histogramas.py` y `.R`: scripts completos del análisis en Python y R.
- `EVALUACION.md`: la rúbrica con la que se evalúa la práctica.
- `figuras/`: se crea al ejecutar los scripts y no se versiona.

## Cómo ejecutar

Ejecuta los scripts desde la raíz del repositorio:

```bash
python scripts/practica_puntos_histogramas.py

Rscript scripts/practica_puntos_histogramas.R
```

Los scripts leen `data/ventas_express.csv` y deben guardar los seis gráficos en `figuras/`.

## Tareas

1. **Verificación:** comprobar que hay 120 registros (4 tiendas × 30 días), 80 días laborables y 40 de fin de semana; comprobar que no hay faltantes.
2. **Tabla resumen:** n, media, mediana, desviación estándar, mínimo y máximo por tienda y por tipo de día.
3. **Gráfico de puntos:** un punto por día de cada tienda, con jitter y mediana marcada. Ordenar las tiendas por mediana.
4. **Puntos por tipo de día:** los mismos puntos coloreados por `tipo_dia`; leer los dos grupos.
5. **Histogramas:** comparar 10, 20 y 40 intervalos; elegir uno y justificarlo con los conteos.
6. **Histograma por tipo de día:** dos paneles con los mismos bins y la misma escala; explicar la forma bimodal como mezcla de dos grupos.
7. **Días atípicos:** identificar al menos tres (el mínimo, el máximo y el laborable más alto), verificar la fecha y proponer una explicación plausible.
8. **Interpretación final:** 3–4 líneas con la respuesta a gerencia.

## Cómo entregar

1. Haz un **fork** de este repositorio a tu cuenta de GitHub.
2. Clona **tu fork** y trabaja ahí: completa `informe.md` y los scripts.
3. Haz un **commit por tarea**, con mensajes claros; la historia del repositorio se revisa.
4. Sube los cambios a tu fork con `git push`.
5. Entrega el **enlace de tu fork** en el aula virtual.

## Entregable

El informe `informe.md` con las tablas, los seis gráficos y las interpretaciones. Los criterios están en `EVALUACION.md`.

*Práctica guiada 4b-bis, IDSD422, Estadística y Programación para Ciencia de Datos I, 2026-B.*
