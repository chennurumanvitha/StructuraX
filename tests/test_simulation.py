
import sys
from pathlib import Path

import numpy as np

project_root = Path(__file__).resolve().parents[1]
src_directory = project_root / "src"
if src_directory.is_dir():
    sys.path.insert(0, str(src_directory))

from structurax.building import Building  # type: ignore[reportMissingImports]
from structurax.earthquake import generate_synthetic_earthquake  # type: ignore[reportMissingImports]
from structurax.simulation import run_simulation  # type: ignore[reportMissingImports]


def test_earthquake_simulation():

    building = Building(
        masses=[10000, 10000, 10000],
        storey_stiffness=[20_000_000, 18_000_000, 16_000_000],
        damping_ratio=0.05
    )

    time, ground_acceleration = generate_synthetic_earthquake(
        duration=10,
        dt=0.01,
        amplitude=1.0
    )

    result = run_simulation(
        building,
        ground_acceleration,
        dt=0.01
    )

    assert result.displacement.shape == (len(time), 3)
    assert result.velocity.shape == (len(time), 3)
    assert result.acceleration.shape == (len(time), 3)

    assert np.all(np.isfinite(result.displacement))
    assert np.all(np.isfinite(result.velocity))
    assert np.all(np.isfinite(result.acceleration))

    assert np.max(np.abs(result.displacement)) > 0


if __name__ == "__main__":
    test_earthquake_simulation()

    print("Earthquake simulation completed successfully!")
    print("Maximum floor displacement:")

    print(
        np.max(np.abs(
            run_simulation(
                Building(
                    masses=[10000, 10000, 10000],
                    storey_stiffness=[
                        20_000_000, 18_000_000, 16_000_000
                    ]
                ),
                generate_synthetic_earthquake(
                    duration=10, dt=0.01, amplitude=1.0
                )[1],
                0.01
            ).displacement
        )),
        "metres"
    )
