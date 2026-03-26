import argparse
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def cargar_datos(ruta_csv: Path) -> pd.DataFrame:
    df = pd.read_csv(ruta_csv)

    # Si el CSV trae encabezados esperados, los usamos; si no, asumimos las 2 primeras columnas.
    if "col1" in df.columns and "col2" in df.columns:
        df = df[["col1", "col2"]].copy()
    else:
        if df.shape[1] < 2:
            raise ValueError("El CSV debe tener al menos 2 columnas numéricas.")
        df = df.iloc[:, :2].copy()
        df.columns = ["col1", "col2"]

    # Forzamos a numérico por si hay strings.
    df["col1"] = pd.to_numeric(df["col1"], errors="raise")
    df["col2"] = pd.to_numeric(df["col2"], errors="raise")
    return df


def estadisticas(df: pd.DataFrame) -> pd.DataFrame:
    # pandas: std por defecto usa ddof=1 (desviación estándar muestral).
    return df[["col1", "col2"]].agg(["mean", "median", "std"])


def graficar_scatter(
    df: pd.DataFrame,
    salida_png: Path,
    show: bool,
) -> None:
    plt.figure(figsize=(7, 5))
    plt.scatter(df["col1"], df["col2"], alpha=0.85)
    plt.xlabel("col1")
    plt.ylabel("col2")
    plt.title("Scatter: col1 vs col2")
    plt.grid(True, linestyle="--", linewidth=0.5, alpha=0.7)

    plt.tight_layout()
    plt.savefig(salida_png, dpi=150)

    if show:
        plt.show()
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Mini análisis de datos con CSV.")
    parser.add_argument("--csv", default="datos.csv", help="Ruta del CSV de entrada.")
    parser.add_argument("--output", default="scatter.png", help="Archivo PNG de salida.")
    parser.add_argument("--show", action="store_true", help="Mostrar la gráfica en una ventana.")
    args = parser.parse_args()

    ruta_csv = Path(args.csv)
    salida_png = Path(args.output)

    df = cargar_datos(ruta_csv)
    stats = estadisticas(df)

    # Notas: en Windows el terminal a veces muestra mal los acentos si no usa UTF-8.
    print("\nEstadisticas por columna (media, mediana, desviacion estandar):")
    print(stats.to_string())

    graficar_scatter(df, salida_png=salida_png, show=args.show)
    print(f"\nGrafica guardada en: {salida_png.resolve()}")


if __name__ == "__main__":
    main()

