
import random
import statistics
import timeit
from typing import Callable, Dict, List, Tuple
from pathlib import Path

from sorting import bubble_sort, quicksort

Algorithm = Callable[[List[int]], List[int]]


def make_data(n: int, scenario: str, seed: int = 123) -> List[int]:
    """
    Genera datos controlados para comparar algoritmos.
    - aleatoria: numeros random
    - invertida: peor caso tipico para bubble
    """
    rng = random.Random(seed + n)

    if scenario == "aleatoria":
        return [rng.randint(0, 1_000_000) for _ in range(n)]

    if scenario == "invertida":
        return list(range(n, 0, -1))

    raise ValueError("scenario debe ser: aleatoria o invertida")


def time_algorithm(
    alg: Algorithm,
    base_data: List[int],
    repeats: int = 5,
    number: int = 1
) -> Tuple[float, float, List[float]]:
    """
    Mide tiempo con timeit repitiendo 'repeats' veces.
    Cada ejecucion usa una copia de base_data para pruebas justas.
    Retorna (mean, stdev, lista_de_tiempos).
    """

    def stmt():
        _ = alg(base_data[:])

    timer = timeit.Timer(stmt)
    times = timer.repeat(repeat=repeats, number=number)

    mean = statistics.mean(times)
    stdev = statistics.pstdev(times) if len(times) > 1 else 0.0

    return mean, stdev, times


def main():
    sizes = [100, 1000, 5000, 10000]
    scenarios = ["aleatoria", "invertida"]

    algorithms: Dict[str, Algorithm] = {
        "bubble": bubble_sort,
        "quicksort": quicksort
    }

    repeats = 5
    number = 1

    print("RESULTADOS (segundos)")
    print("n\tscenario\talgoritmo\treps\tmean(s)\tstdev(s)")

    results = []

    for scenario in scenarios:
        for n in sizes:
            base = make_data(n, scenario)

            for name, alg in algorithms.items():
                mean, stdev, _ = time_algorithm(
                    alg,
                    base,
                    repeats=repeats,
                    number=number
                )

                print(f"{n}\t{scenario}\t{name}\t{repeats}\t{mean:.6f}\t{stdev:.6f}")
                results.append((n, scenario, name, repeats, mean, stdev))

    # =====================================================
    # GUARDAR RESULTADOS (CORREGIDO DEFINITIVAMENTE)
    # =====================================================

    project_root = Path(__file__).resolve().parent.parent
    evid_dir = project_root / "evidencias"

    # Crea la carpeta si no existe
    evid_dir.mkdir(parents=True, exist_ok=True)

    out_path = evid_dir / "resultados.txt"

    with out_path.open("w", encoding="utf-8") as f:
        f.write("n\tscenario\talgoritmo\treps\tmean(s)\tstdev(s)\n")
        for r in results:
            f.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]:.6f}\t{r[5]:.6f}\n")

    print(f"\nEvidencia guardada correctamente en:\n{out_path}")


if __name__ == "__main__":
    main()