
import numpy as np

from structurax.simulation import run_simulation
from structurax.metrics import calculate_structural_metrics


def compare_buildings(
    building_a,
    building_b,
    ground_acceleration,
    dt
):
    """
    Compare two simplified building models under
    the same ground acceleration input.

    This is an educational comparison, not a
    certified structural safety assessment.
    """

    if building_a.num_floors != building_b.num_floors:
        raise ValueError(
            "Both buildings must have the same number of floors."
        )

    result_a = run_simulation(
        building_a,
        ground_acceleration,
        dt
    )

    result_b = run_simulation(
        building_b,
        ground_acceleration,
        dt
    )

    metrics_a = calculate_structural_metrics(
        building_a,
        result_a
    )

    metrics_b = calculate_structural_metrics(
        building_b,
        result_b
    )

    return {
        "building_a": {
            "result": result_a,
            "metrics": metrics_a
        },
        "building_b": {
            "result": result_b,
            "metrics": metrics_b
        }
    }
