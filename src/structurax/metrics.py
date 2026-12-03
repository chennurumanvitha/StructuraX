
import numpy as np
from scipy.linalg import eigh


def calculate_structural_metrics(building, result):
    """
    Calculate educational structural response metrics.
    These metrics are not a safety certification.
    """

    peak_displacement = np.max(
        np.abs(result.displacement), axis=0
    )

    peak_velocity = np.max(
        np.abs(result.velocity), axis=0
    )

    peak_acceleration = np.max(
        np.abs(result.acceleration), axis=0
    )

    interstorey_drift = np.zeros_like(result.displacement)

    interstorey_drift[:, 0] = result.displacement[:, 0]

    if building.num_floors > 1:
        interstorey_drift[:, 1:] = (
            result.displacement[:, 1:]
            - result.displacement[:, :-1]
        )

    storey_heights = np.asarray(
        building.storey_heights,
        dtype=float
    )

    drift_ratio = interstorey_drift / storey_heights

    return {
        "peak_floor_displacement_m": peak_displacement,
        "peak_floor_velocity_m_s": peak_velocity,
        "peak_floor_acceleration_m_s2": peak_acceleration,
        "peak_interstorey_drift_m": np.max(
            np.abs(interstorey_drift), axis=0
        ),
        "peak_drift_ratio": np.max(
            np.abs(drift_ratio), axis=0
        ),
        "peak_base_shear_n": float(
            np.max(np.abs(result.base_shear))
        )
    }


def calculate_modal_properties(building):
    """
    Calculate natural frequencies, vibration periods,
    and mode shapes for the simplified building model.
    """

    eigenvalues, eigenvectors = eigh(
        building.stiffness_matrix,
        building.mass_matrix
    )

    if np.any(eigenvalues <= 0):
        raise ValueError(
            "The building has invalid natural frequencies."
        )

    natural_angular_frequencies = np.sqrt(eigenvalues)

    natural_frequencies = (
        natural_angular_frequencies / (2 * np.pi)
    )

    natural_periods = 1.0 / natural_frequencies

    return {
        "natural_frequencies_hz": natural_frequencies,
        "natural_periods_s": natural_periods,
        "mode_shapes": eigenvectors
    }


def generate_response_summary(building, metrics, modal_results):
    """
    Generate a readable summary of educational
    earthquake simulation results.
    """

    peak_displacement = float(
        np.max(metrics["peak_floor_displacement_m"])
    )

    peak_acceleration = float(
        np.max(metrics["peak_floor_acceleration_m_s2"])
    )

    peak_drift_ratio = float(
        np.max(metrics["peak_drift_ratio"])
    )

    peak_base_shear = metrics["peak_base_shear_n"]

    fundamental_frequency = float(
        modal_results["natural_frequencies_hz"][0]
    )

    fundamental_period = float(
        modal_results["natural_periods_s"][0]
    )

    summary = f"""
STRUCTURAX - SIMULATION SUMMARY
================================

BUILDING INFORMATION
Number of floors: {building.num_floors}
Total building mass: {building.total_mass:.2f} kg
Total building height: {building.total_height:.2f} m

EARTHQUAKE RESPONSE
Peak floor displacement: {peak_displacement:.6f} m
Peak floor acceleration: {peak_acceleration:.6f} m/s²
Peak base shear: {peak_base_shear:.2f} N
Maximum interstorey drift ratio: {peak_drift_ratio:.6f}

MODAL ANALYSIS
Fundamental natural frequency: {fundamental_frequency:.4f} Hz
Fundamental vibration period: {fundamental_period:.4f} seconds

MODEL LIMITATIONS
This is an educational simulation using a simplified
linear shear-building model and synthetic ground motion.
It is not a certified structural design or safety assessment.
"""

    return summary
