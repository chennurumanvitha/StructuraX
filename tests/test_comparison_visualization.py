
import sys
from pathlib import Path

import numpy as np

# Make the package importable when it uses a src/ layout.
project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "src"))

from structurax.building import Building  # type: ignore[reportMissingImports]
from structurax.earthquake import generate_synthetic_earthquake  # type: ignore[reportMissingImports]
from structurax.comparison import compare_buildings  # type: ignore[reportMissingImports]
from structurax.comparison_visualization import create_comparison_chart  # type: ignore[reportMissingImports]


def test_comparison_chart():
    building_a = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[
            20_000_000,
            18_000_000,
            16_000_000
        ]
    )

    building_b = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[
            25_000_000,
            22_000_000,
            20_000_000
        ]
    )

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    comparison = compare_buildings(
        building_a,
        building_b,
        ground_acceleration,
        0.01
    )

    fig = create_comparison_chart(comparison)

    # Two building traces for each of three metrics
    assert len(fig.data) == 6

    assert fig.data[0].name == "Building A"
    assert fig.data[1].name == "Building B"

    assert fig.data[0].yaxis == "y"
    assert fig.data[2].yaxis == "y2"
    assert fig.data[4].yaxis == "y3"

    for trace in fig.data:
        assert len(trace.y) == 1
        assert np.all(np.isfinite(trace.y))

    assert fig.layout.barmode == "group"
    assert fig.layout.height == 900
