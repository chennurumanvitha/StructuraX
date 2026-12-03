
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from structurax.building import Building  # type: ignore[reportMissingImports]
from structurax.earthquake import generate_synthetic_earthquake  # type: ignore[reportMissingImports]
from structurax.simulation import run_simulation  # type: ignore[reportMissingImports]
from structurax.metrics import calculate_modal_properties  # type: ignore[reportMissingImports]
from structurax.visualization import (  # type: ignore[reportMissingImports]
    create_response_dashboard,
    create_mode_shape_chart
)  # type: ignore[reportMissingImports]


def test_response_dashboard():

    building = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[
            20_000_000,
            18_000_000,
            16_000_000
        ]
    )

    _, ground_acceleration = generate_synthetic_earthquake(
        duration=5,
        dt=0.01
    )

    result = run_simulation(
        building,
        ground_acceleration,
        0.01
    )

    fig = create_response_dashboard(result)

    assert len(fig.data) == 7
    assert len(fig.layout.annotations) == 3


def test_mode_shape_chart():

    building = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[
            20_000_000,
            18_000_000,
            16_000_000
        ]
    )

    modal_results = calculate_modal_properties(building)

    fig = create_mode_shape_chart(
        modal_results["mode_shapes"],
        building.storey_heights
    )

    assert len(fig.data) == 3

    for trace in fig.data:
        assert len(trace.x) == 4
        assert len(trace.y) == 4
        assert np.all(np.isfinite(trace.x))
        assert np.all(np.isfinite(trace.y))
