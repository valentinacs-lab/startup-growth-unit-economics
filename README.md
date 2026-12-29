# Startup Growth & Unit Economics

> **Crecer no basta: qué canales de adquisición crean valor en una startup de suscripción**
> ⚠️ **Proyecto de portafolio demostrativo.** Todos los datos son **sintéticos** (generados con `data/generate_data.py`, semilla fija). No hay clientes, pacientes, casos ni empresas reales.

![Dashboard](dashboard/startup_dashboard.png)

## Problema de negocio
Una startup de suscripción crece rápido, pero su crecimiento depende de cuatro canales con costos y retención muy distintos. El objetivo es medir el MRR, el churn y la rentabilidad por canal (LTV/CAC y payback) para decidir dónde invertir.

## Datos y origen
2024–2025, 3.627 clientes activos al cierre (`data/suscripciones.csv`): canal, plan (USD 19, 29 o 49), CAC, mes de alta y de baja. La startup ("Kuri") es **ficticia**. CAC y churn por canal, y un margen bruto de 80%, son **supuestos declarados** en `generate_data.py` y `analysis.py`.

## Herramientas y metodología
Python (pandas, numpy, matplotlib), SQL (sqlite) para verificar y medidas DAX para Power BI. MRR mensual, churn como bajas sobre cliente-meses, LTV = ARPU × margen / churn, LTV/CAC y payback por canal.

## Hallazgos
- MRR de $108 K en dic-2025, +136% frente a dic-2024.
- Churn mensual de 4,9% (vida media ≈ 21 meses); el LTV/CAC total de 5,8× oculta diferencias entre canales.
- La pauta digital absorbe el 79% del gasto de adquisición, aporta el 41% de los clientes y devuelve solo 1,8× (payback de 7 meses con vida media de 12).
- Orgánico (60,7×) y Referidos (41,2×) son los canales más rentables; Alianzas devuelve 7,9×.

## Recomendaciones
1. Recortar o rediseñar la pauta digital.
2. Reasignar presupuesto a referidos y alianzas.
3. Atacar el churn para ampliar la vida media del cliente.

## Límites
- Datos sintéticos: los resultados dependen de los supuestos del generador.
- El CAC orgánico representa un costo de contenido supuesto; el LTV asume churn constante.

## Estructura
```
data/        generador y dataset sintético
analysis/    analysis.py + tablas resultado
sql/         consultas de verificación
powerbi/     medidas DAX
dashboard/   build_dashboard.py + style.py + PNG
```

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```
El análisis incluye una verificación cruzada (pandas contra SQL) y medidas DAX listas para Power BI en `powerbi/`.

*Autora: Valentina Castelar Saavedra · [LinkedIn](https://www.linkedin.com/in/valecastelarsaavedra/)*
