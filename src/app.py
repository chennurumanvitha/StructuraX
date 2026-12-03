
import streamlit as st
import numpy as np
import pandas as pd

from structurax.building import Building
from structurax.earthquake import (
    generate_synthetic_earthquake,
    calculate_peak_ground_acceleration
)
from structurax.simulation import run_simulation
from structurax.visualization import (
    create_response_dashboard,
    create_mode_shape_chart
)
from structurax.metrics import (
    calculate_structural_metrics,
    calculate_modal_properties,
    generate_response_summary
)
from structurax.comparison import compare_buildings
from structurax.comparison_visualization import (
    create_comparison_chart
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StructuraX",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 StructuraX")

st.subheader(
    "Earthquake-Resistant Structural Analysis and Simulation"
)

st.info(
    "Educational simulation using a simplified linear shear-building model. "
    "Not intended for certified structural design or safety assessment."
)


# --------------------------------------------------
# MAIN BUILDING CONFIGURATION
# --------------------------------------------------

st.sidebar.header("Building Configuration")

num_floors = st.sidebar.slider(
    "Number of floors",
    min_value=1,
    max_value=10,
    value=3
)

st.sidebar.subheader("Structural Properties")

masses = []
stiffness = []

for floor in range(num_floors):

    st.sidebar.markdown(f"**Floor {floor + 1}**")

    mass = st.sidebar.number_input(
        f"Mass (kg) - Floor {floor + 1}",
        min_value=1000.0,
        max_value=100000.0,
        value=10000.0,
        step=1000.0,
        key=f"mass_{floor}"
    )

    k = st.sidebar.number_input(
        f"Stiffness (N/m) - Floor {floor + 1}",
        min_value=100000.0,
        max_value=100000000.0,
        value=20000000.0,
        step=1000000.0,
        key=f"stiffness_{floor}"
    )

    masses.append(mass)
    stiffness.append(k)


damping = st.sidebar.slider(
    "Damping ratio",
    min_value=0.01,
    max_value=0.20,
    value=0.05,
    step=0.01
)


# --------------------------------------------------
# EARTHQUAKE CONFIGURATION
# --------------------------------------------------

st.sidebar.header("Earthquake Input")

duration = st.sidebar.slider(
    "Duration (seconds)",
    min_value=5,
    max_value=60,
    value=20
)

amplitude = st.sidebar.slider(
    "Signal amplitude (m/s²)",
    min_value=0.1,
    max_value=5.0,
    value=1.5,
    step=0.1
)

frequency = st.sidebar.slider(
    "Signal frequency (Hz)",
    min_value=0.5,
    max_value=10.0,
    value=2.0,
    step=0.5
)


# --------------------------------------------------
# INDIVIDUAL BUILDING ANALYSIS
# --------------------------------------------------

st.header("Individual Building Analysis")

if st.button("Run Earthquake Simulation", type="primary"):

    try:

        building = Building(
            masses=masses,
            storey_stiffness=stiffness,
            damping_ratio=damping
        )

        dt = 0.01

        time, ground_acceleration = generate_synthetic_earthquake(
            duration=float(duration),
            dt=dt,
            amplitude=amplitude,
            frequency=frequency
        )

        result = run_simulation(
            building,
            ground_acceleration,
            dt
        )

        metrics = calculate_structural_metrics(
            building,
            result
        )

        modal_results = calculate_modal_properties(
            building
        )

        summary = generate_response_summary(
            building,
            metrics,
            modal_results
        )

        st.success("Simulation completed successfully!")

        # Simulation overview

        st.subheader("Simulation Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Building Floors",
            building.num_floors
        )

        col2.metric(
            "Peak Floor Displacement",
            f"{np.max(metrics['peak_floor_displacement_m']):.5f} m"
        )

        col3.metric(
            "Peak Ground Acceleration",
            f"{calculate_peak_ground_acceleration(ground_acceleration):.3f} m/s²"
        )

        # Response graphs

        st.subheader("Earthquake Response Graphs")

        response_fig = create_response_dashboard(result)

        st.plotly_chart(
            response_fig,
            use_container_width=True
        )

        # Structural metrics

        st.subheader("Structural Performance Metrics")

        floor_names = [
            f"Floor {i + 1}"
            for i in range(building.num_floors)
        ]

        metric_col1, metric_col2 = st.columns(2)

        with metric_col1:

            st.markdown("**Peak Floor Displacement (m)**")

            st.dataframe(
                pd.DataFrame({
                    "Floor": floor_names,
                    "Peak Displacement (m)": (
                        metrics["peak_floor_displacement_m"]
                    )
                }),
                use_container_width=True
            )

            st.markdown("**Peak Floor Velocity (m/s)**")

            st.dataframe(
                pd.DataFrame({
                    "Floor": floor_names,
                    "Peak Velocity (m/s)": (
                        metrics["peak_floor_velocity_m_s"]
                    )
                }),
                use_container_width=True
            )

        with metric_col2:

            st.markdown("**Peak Floor Acceleration (m/s²)**")

            st.dataframe(
                pd.DataFrame({
                    "Floor": floor_names,
                    "Peak Acceleration (m/s²)": (
                        metrics["peak_floor_acceleration_m_s2"]
                    )
                }),
                use_container_width=True
            )

            st.markdown("**Peak Interstorey Drift Ratio**")

            st.dataframe(
                pd.DataFrame({
                    "Storey": floor_names,
                    "Peak Drift Ratio": metrics["peak_drift_ratio"]
                }),
                use_container_width=True
            )

        # Modal analysis

        st.subheader("Natural Frequency and Modal Analysis")

        modal_df = pd.DataFrame({
            "Mode": [
                f"Mode {i + 1}"
                for i in range(building.num_floors)
            ],
            "Natural Frequency (Hz)": (
                modal_results["natural_frequencies_hz"]
            ),
            "Natural Period (seconds)": (
                modal_results["natural_periods_s"]
            )
        })

        st.dataframe(
            modal_df,
            use_container_width=True
        )

        # Mode shape chart

        st.subheader("Building Vibration Mode Shapes")

        mode_fig = create_mode_shape_chart(
            modal_results["mode_shapes"],
            building.storey_heights
        )

        st.plotly_chart(
            mode_fig,
            use_container_width=True
        )

        # Base shear

        st.subheader("Base Shear")

        st.metric(
            "Maximum Base Shear",
            f"{metrics['peak_base_shear_n']:.2f} N"
        )

        # Simulation data

        st.subheader("Simulation Data")

        simulation_data = {
            "Time (s)": result.time,
            "Base Shear (N)": result.base_shear,
            "Maximum Floor Displacement (m)": np.max(
                np.abs(result.displacement),
                axis=1
            )
        }

        st.dataframe(
            pd.DataFrame(simulation_data),
            use_container_width=True
        )

        # CSV export

        csv_data = np.column_stack([
            result.time,
            result.displacement,
            result.velocity,
            result.acceleration,
            result.base_shear
        ])

        headers = (
            ["Time (s)"]
            + [
                f"Displacement_Floor_{i + 1}_m"
                for i in range(num_floors)
            ]
            + [
                f"Velocity_Floor_{i + 1}_m_s"
                for i in range(num_floors)
            ]
            + [
                f"Acceleration_Floor_{i + 1}_m_s2"
                for i in range(num_floors)
            ]
            + ["Base_Shear_N"]
        )

        df = pd.DataFrame(
            csv_data,
            columns=headers
        )

        st.download_button(
            "Download Simulation Results (CSV)",
            data=df.to_csv(index=False),
            file_name="structurax_results.csv",
            mime="text/csv"
        )

        # TXT report

        st.subheader("Simulation Report")

        st.text_area(
            "Generated Analysis Summary",
            summary,
            height=350
        )

        st.download_button(
            "Download Simulation Report (TXT)",
            data=summary,
            file_name="structurax_report.txt",
            mime="text/plain"
        )

        st.warning(
            "This application uses synthetic earthquake motion and "
            "a simplified linear structural model. Results are educational "
            "and must not be used to certify real-world building safety."
        )

    except Exception as error:

        st.error(f"Simulation failed: {error}")


else:

    st.info(
        "Configure your building and earthquake input in the sidebar, "
        "then click Run Earthquake Simulation."
    )


# --------------------------------------------------
# BUILDING CONFIGURATION COMPARISON
# --------------------------------------------------

st.divider()

st.header("Building Configuration Comparison")

st.write(
    "Compare two simplified building models under "
    "the same synthetic earthquake input."
)

comparison_floors = st.number_input(
    "Number of floors for comparison",
    min_value=1,
    max_value=10,
    value=3,
    step=1,
    key="comparison_floors"
)

comparison_damping = st.slider(
    "Comparison damping ratio",
    min_value=0.01,
    max_value=0.20,
    value=0.05,
    step=0.01,
    key="comparison_damping"
)

comparison_masses = []
stiffness_a = []
stiffness_b = []

for floor in range(int(comparison_floors)):

    st.markdown(f"**Comparison Floor {floor + 1}**")

    col1, col2, col3 = st.columns(3)

    with col1:

        mass_value = st.number_input(
            f"Mass (kg) - Floor {floor + 1}",
            min_value=1000.0,
            max_value=100000.0,
            value=10000.0,
            step=1000.0,
            key=f"comparison_mass_{floor}"
        )

    with col2:

        stiffness_value_a = st.number_input(
            f"Building A stiffness (N/m) - Floor {floor + 1}",
            min_value=100000.0,
            max_value=100000000.0,
            value=20000000.0,
            step=1000000.0,
            key=f"comparison_a_{floor}"
        )

    with col3:

        stiffness_value_b = st.number_input(
            f"Building B stiffness (N/m) - Floor {floor + 1}",
            min_value=100000.0,
            max_value=100000000.0,
            value=25000000.0,
            step=1000000.0,
            key=f"comparison_b_{floor}"
        )

    comparison_masses.append(mass_value)
    stiffness_a.append(stiffness_value_a)
    stiffness_b.append(stiffness_value_b)


if st.button("Compare Building Responses"):

    try:

        building_a = Building(
            masses=comparison_masses,
            storey_stiffness=stiffness_a,
            damping_ratio=comparison_damping
        )

        building_b = Building(
            masses=comparison_masses,
            storey_stiffness=stiffness_b,
            damping_ratio=comparison_damping
        )

        dt = 0.01

        _, comparison_ground_acceleration = (
            generate_synthetic_earthquake(
                duration=float(duration),
                dt=dt,
                amplitude=amplitude,
                frequency=frequency
            )
        )

        comparison = compare_buildings(
            building_a,
            building_b,
            comparison_ground_acceleration,
            dt
        )

        metrics_a = comparison["building_a"]["metrics"]
        metrics_b = comparison["building_b"]["metrics"]

        st.success("Building comparison completed!")

        # Comparison table

        comparison_df = pd.DataFrame({
            "Metric": [
                "Peak floor displacement (m)",
                "Peak floor acceleration (m/s²)",
                "Peak base shear (N)"
            ],
            "Building A": [
                np.max(metrics_a["peak_floor_displacement_m"]),
                np.max(metrics_a["peak_floor_acceleration_m_s2"]),
                metrics_a["peak_base_shear_n"]
            ],
            "Building B": [
                np.max(metrics_b["peak_floor_displacement_m"]),
                np.max(metrics_b["peak_floor_acceleration_m_s2"]),
                metrics_b["peak_base_shear_n"]
            ]
        })

        st.subheader("Comparison Results")

        st.dataframe(
            comparison_df,
            use_container_width=True
        )

        # Comparison chart

        st.subheader("Visual Building Comparison")

        comparison_fig = create_comparison_chart(comparison)

        st.plotly_chart(
            comparison_fig,
            use_container_width=True
        )

        st.caption(
            "Differences reflect the selected model parameters and "
            "synthetic input. They are not proof of real-world safety."
        )

    except Exception as error:

        st.error(f"Comparison failed: {error}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "StructuraX is an educational structural dynamics project. "
    "It does not replace professional engineering analysis or "
    "certified structural design."
)
