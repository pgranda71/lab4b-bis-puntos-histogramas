# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 15/12/2026

## Resumen ejecutivo

Las ventas diarias tienen una distribución asimétrica y presentan dos comportamientos claramente diferenciados: los fines de semana venden en promedio alrededor de USD 856 más que los días laborables. La mediana general es USD 1.731,50 y el máximo de USD 3.781 pertenece a Samborondón el 21 de noviembre de 2026. Antes de escalar el formato, la gerencia debería comparar tiendas dentro de cada tipo de día y revisar los registros extremos, ya que un cierre operativo o una promoción pueden explicar diferencias que no son representativas del patrón normal.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Las comprobaciones cierran en 4 tiendas × 30 días = 120 registros, y 80 días laborables + 40 fines de semana = 120. La cobertura uniforme permite comparar las tiendas sin que la cantidad de observaciones distorsione los resultados.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2115.3 | 1858.0 | 547.5 | 1566 | 3781 |
| Cumbayá | 30 | 1999.3 | 1780.0 | 456.5 | 1445 | 2738 |
| El Inca | 30 | 1789.0 | 1589.5 | 440.4 | 1274 | 2558 |
| El Batán | 30 | 1569.7 | 1482.0 | 503.4 | 320 | 2472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1583.1 | 1573.5 | 242.7 | 1025 | 2534 |
| Fin de semana | 40 | 2438.8 | 2470.5 | 473.3 | 320 | 3781 |
| **Todos** | 120 | 1868.3 | 1731.5 | 525.9 | 320 | 3781 |

Samborondón tiene la mediana más alta, USD 1.858, y El Batán la más baja, USD 1.482. Las medianas de fin de semana y laborables se separan por USD 897. La mediana es más estable frente a los extremos; por ejemplo, el mínimo de El Batán reduce la media de esa tienda y el máximo de Samborondón eleva su media.

## 3. Gráfico de puntos

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

El gráfico muestra que Samborondón presenta la ubicación central más alta y El Batán la más baja. La mayoría de los puntos se concentra entre aproximadamente USD 1.000 y USD 2.700, aunque USD 320 en El Batán y USD 3.781 en Samborondón se separan del resto.

**Reglas que debes aplicar:** un punto por observación · jitter reproducible · transparencia · tiendas ordenadas por mediana · título que diga qué se muestra · ejes con unidades.

![Ventas diarias por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

Al colorear por tipo de día se observa que la mayoría de los puntos dorados corresponde a ventas entre USD 2.000 y USD 3.000, mientras que los laborables se concentran cerca de USD 1.500. Los dos tipos se distinguen claramente, con poca mezcla entre sus regiones centrales.

## 4. Histogramas y elección de intervalos

![Histograma con 10 intervalos](figuras/hist_bins10.png)

![Histograma con 20 intervalos](figuras/hist_bins20.png)

![Histograma con 40 intervalos](figuras/hist_bins40.png)

Los tres histogramas usan la misma variable y escala visual. La comparación ayuda a evitar una lectura basada en el primer gráfico disponible.

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Resume el patrón central y muestra un primer grupo alrededor de USD 1.500 y otro alrededor de USD 2.400. | Puede ocultar detalles y concentra varios valores en intervalos amplios. |
| 20 | Diferencia mejor los dos grupos y conserva los extremos sin producir huecos artificiales excesivos. | Requiere interpretar la mezcla de tipos de día con cuidado. |
| 40 | Muestra muchos conteos pequeños y señala con detalle los intervalos extremos. | Es fragmentado y dificulta reconocer la forma global. |

Para el rango observado entre USD 320 y USD 3.781, los conteos en 20 intervalos fueron:

`1, 0, 0, 0, 4, 12, 16, 26, 13, 10, 4, 7, 15, 10, 0, 0, 0, 1, 0, 1`

**Bins elegidos:** 20 · **Justificación con conteos:** Los intervalos conservan suficiente resolución para mostrar los dos grupos principales y los extremos, sin quedar tan fragmentados como los 40 intervalos.

La media general es USD 1.868,3 y la mediana USD 1.731,5. La media queda a la derecha de la mediana porque los máximos de Samborondón y el resto de valores altos tiran el promedio hacia arriba.

## 5. Histograma por tipo de día

![Ventas por tipo de día](figuras/hist_por_tipo_dia.png)

Los días laborables presentan una distribución concentrada alrededor de USD 1.573,5 de mediana y una dispersión menor. Los fines de semana tienen mayor dispersión y su mediana es USD 2.470,5. Al separar los grupos, cada panel se ve más sencillo que el histograma general. Por tanto, la forma bimodal aparente del total es principalmente el resultado de mezclar dos grupos con centros diferentes, no una propiedad separada de cada tipo de día.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Dom | El Batán | Fin de semana | 320 | Posible cierre parcial, falla operativa o error de registro; requiere validación. |
| 2026-11-21 | Sáb | Samborondón | Fin de semana | 3781 | Posible promoción o evento comercial que concentró compras ese sábado. |
| 2026-11-06 | Vie | Cumbayá | Laborable | 2534 | Posible promoción, anexo de inventario o mayor afluencia de fin de mes. |

El período comienza el 24 de octubre y termina el 22 de noviembre de 2026, por lo que las tres fechas pertenecen al piloto. Dentro del total, el máximo puede parecer parte de la cola alta general; dentro de su grupo de fin de semana es también excepcional, mientras que USD 320 es atípico tanto en el total como dentro de fines de semana. El laborable más alto parece elevado frente a USD 1.573,5 de mediana general de laborables, por lo que conviene contrastarlo con campañas reales.

## 7. Interpretación para gerencia

Las ventas se distribuyen con un centro alrededor de USD 1.732 y una cola alta considerable. Las ventas típicas son mayores los fines de semana, pero existe variabilidad y extremos que deben validarse antes de concluir sobre rentabilidad. Samborondón lidera, mientras El Batán concentra el mínimo de USD 320 y puede requerir revisión operativa. Para decidir una ampliación, gerencia debería verificar promociones, cierres y errores de registro y comparar la rentabilidad por tienda antes de escalar el formato.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
