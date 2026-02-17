# U1A4 - Evaluacion de Metodos de Ordenamiento (Burbuja vs Quicksort)
## Objetivo
Implementar en Python Bubble Sort y Quicksort, medir su rendimiento con timeit en distintos tama
nos de entrada
    y escenarios,
y documentar resultados y analisis con evidencias en GitHub.
## Requisitos- Python 3.10+ (recomendado)- VS Code + extension Python (Microsoft)
## Como ejecutar
1) Abre una terminal en la carpeta del proyecto.
2) Ejecuta:
```bash
cd src
python benchmark.py
```
3) Revisa `evidencias/resultados.txt`.
## Estructura del repositorio- `src/` codigo fuente (sorting.py, benchmark.py)- `evidencias/` resultados.txt y capturas- `reporte/` PDF final
## Resumen corto de resultados
conforme crece n
En general, Quicksort escala mejor (O(n log n) promedio) que Bubble Sort (O(n^2)), especialmente
notable
y en el escenario de lista invertida.