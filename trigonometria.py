"""Herramienta sencilla para dibujar funciones trigonométricas."""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

import matplotlib
import matplotlib.pyplot as plt
import numpy as np


@dataclass
class PlotConfig:
    plot: str
    amplitude: float
    frequency: float
    phase: float
    samples: int
    start: float
    end: float
    output: str | None
    show: bool


def parse_args() -> PlotConfig:
    parser = argparse.ArgumentParser(
        description="Dibuja funciones trigonométricas o el círculo unitario."
    )
    parser.add_argument(
        "--plot",
        choices=["seno", "coseno", "tangente", "circulo"],
        default="seno",
        help="Tipo de gráfico a dibujar.",
    )
    parser.add_argument(
        "--amplitud",
        type=float,
        default=1.0,
        help="Amplitud de la función (no aplica al círculo).",
    )
    parser.add_argument(
        "--frecuencia",
        type=float,
        default=1.0,
        help="Frecuencia de la función (no aplica al círculo).",
    )
    parser.add_argument(
        "--fase",
        type=float,
        default=0.0,
        help="Desfase en radianes (no aplica al círculo).",
    )
    parser.add_argument(
        "--muestras",
        type=int,
        default=1000,
        help="Cantidad de puntos en el gráfico.",
    )
    parser.add_argument(
        "--inicio",
        type=float,
        default=0.0,
        help="Inicio del intervalo en radianes.",
    )
    parser.add_argument(
        "--fin",
        type=float,
        default=2 * math.pi,
        help="Fin del intervalo en radianes.",
    )
    parser.add_argument(
        "--salida",
        type=str,
        help="Ruta para guardar la imagen (ej. grafico.png).",
    )
    parser.add_argument(
        "--mostrar",
        action="store_true",
        help="Muestra el gráfico en una ventana.",
    )
    args = parser.parse_args()

    return PlotConfig(
        plot=args.plot,
        amplitude=args.amplitud,
        frequency=args.frecuencia,
        phase=args.fase,
        samples=args.muestras,
        start=args.inicio,
        end=args.fin,
        output=args.salida,
        show=args.mostrar,
    )


def setup_backend(config: PlotConfig) -> None:
    if config.output and not config.show:
        matplotlib.use("Agg")


def plot_function(config: PlotConfig) -> None:
    x = np.linspace(config.start, config.end, config.samples)
    angle = config.frequency * x + config.phase

    if config.plot == "seno":
        y = config.amplitude * np.sin(angle)
        title = "Función seno"
    elif config.plot == "coseno":
        y = config.amplitude * np.cos(angle)
        title = "Función coseno"
    else:
        y = config.amplitude * np.tan(angle)
        title = "Función tangente"

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(x, y, label=config.plot.capitalize(), color="#2a6f97")
    ax.set_title(title)
    ax.set_xlabel("Radianes")
    ax.set_ylabel("Valor")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()

    if config.output:
        fig.savefig(config.output, dpi=150)
    if config.show:
        plt.show()


def plot_unit_circle(config: PlotConfig) -> None:
    angles = np.linspace(0, 2 * math.pi, config.samples)
    x = np.cos(angles)
    y = np.sin(angles)

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(x, y, color="#2a6f97")
    ax.scatter([1, 0, -1, 0], [0, 1, 0, -1], color="#ef476f")
    ax.set_title("Círculo unitario")
    ax.set_aspect("equal", adjustable="box")
    ax.axhline(0, color="#333", linewidth=0.8)
    ax.axvline(0, color="#333", linewidth=0.8)
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()

    if config.output:
        fig.savefig(config.output, dpi=150)
    if config.show:
        plt.show()


def main() -> None:
    config = parse_args()
    setup_backend(config)

    if config.plot == "circulo":
        plot_unit_circle(config)
    else:
        plot_function(config)


if __name__ == "__main__":
    main()
