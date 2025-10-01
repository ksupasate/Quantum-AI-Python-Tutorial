"""Utilities for Quantum vs Classical AI comparison project."""

from .data_generator import (
    generate_concentric_circles,
    generate_moons,
    generate_custom_dataset,
    get_mesh_grid
)

from .visualization import (
    plot_decision_boundary,
    plot_training_curves,
    plot_comparison,
    plot_benchmark_results,
    plot_dataset
)

__all__ = [
    'generate_concentric_circles',
    'generate_moons',
    'generate_custom_dataset',
    'get_mesh_grid',
    'plot_decision_boundary',
    'plot_training_curves',
    'plot_comparison',
    'plot_benchmark_results',
    'plot_dataset'
]
