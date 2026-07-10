# PharmaDemand Intelligence

## Objetivo

Construir una demostración profesional para Grupo Hefame capaz de predecir demanda, detectar anomalías y estimar riesgo de rotura de stock mediante datos públicos o sintéticos.

El proyecto debe demostrar competencias junior reales en Python, SQL, análisis de datos, backend y comunicación de resultados empresariales.

## Alcance del MVP

- Dos años de datos diarios sintéticos de la Región de Murcia.
- Veinte productos ficticios distribuidos en cinco categorías.
- Veinticinco farmacias ficticias y un almacén simulado.
- Variables de clima, estacionalidad, festivos, promociones y zona.
- Predicción de demanda a siete días.
- Detección de anomalías y riesgo de rotura de stock.
- Recomendación orientativa de reposición.
- Persistencia inicial en SQLite.
- Dashboard en Streamlit y API REST en Flask.

## Reglas de datos

- No utilizar datos personales, sanitarios ni confidenciales.
- No afirmar que los datos o procesos simulados pertenecen a Hefame.
- Los productos y farmacias serán ficticios.
- Toda suposición debe quedar documentada.
- Los datos raw no se modificarán manualmente.
- La generación sintética debe ser reproducible mediante una semilla fija.

## Reglas técnicas

- Python 3.12 o compatible.
- Código formateado y validado con Ruff.
- Pruebas automatizadas con pytest.
- Funciones pequeñas, tipadas y documentadas cuando la intención no sea evidente.
- Ningún secreto, token o credencial en el repositorio.
- Toda funcionalidad debe incluir pruebas proporcionales a su riesgo.
- Antes de integrar cambios deben pasar las pruebas y controles de calidad.

## Supervisión cruzada

1. Ningún agente aprueba su propia implementación.
2. El implementador trabaja en una rama independiente.
3. El revisor inspecciona requisitos, diff, pruebas y resultados.
4. El revisor informa primero; no reescribe silenciosamente el trabajo.
5. El implementador corrige los problemas confirmados.
6. El revisor realiza la verificación final.
7. Las discrepancias de diseño se elevan a Miguel con opciones y consecuencias.
8. No se modifican simultáneamente los mismos archivos.

## Definición de terminado

Una tarea está terminada cuando cumple sus criterios de aceptación, incluye pruebas, supera pytest y Ruff, actualiza la documentación afectada y obtiene revisión del agente que no la implementó.
