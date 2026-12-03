
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def create_comparison_chart(comparison):
    """
    Compare two building configurations using separate
    panels for metrics with different physical units.

    Educational comparison only; not a safety assessment.
    """

    metrics_a = comparison["building_a"]["metrics"]
    metrics_b = comparison["building_b"]["metrics"]

    categories = [
        {
            "title": "Peak Floor Displacement",
            "unit": "Displacement (m)",
            "a": float(max(metrics_a["peak_floor_displacement_m"])),
            "b": float(max(metrics_b["peak_floor_displacement_m"]))
        },
        {
            "title": "Peak Floor Acceleration",
            "unit": "Acceleration (m/s²)",
            "a": float(max(metrics_a["peak_floor_acceleration_m_s2"])),
            "b": float(max(metrics_b["peak_floor_acceleration_m_s2"]))
        },
        {
            "title": "Peak Base Shear",
            "unit": "Base Shear (N)",
            "a": float(metrics_a["peak_base_shear_n"]),
            "b": float(metrics_b["peak_base_shear_n"])
        }
    ]

    fig = make_subplots(
        rows=3,
        cols=1,
        subplot_titles=[item["title"] for item in categories],
        vertical_spacing=0.15
    )

    for row, item in enumerate(categories, start=1):
        fig.add_trace(
            go.Bar(
                name="Building A",
                x=["Building A"],
                y=[item["a"]],
                showlegend=(row == 1)
            ),
            row=row,
            col=1
        )

        fig.add_trace(
            go.Bar(
                name="Building B",
                x=["Building B"],
                y=[item["b"]],
                showlegend=(row == 1)
            ),
            row=row,
            col=1
        )

        fig.update_yaxes(
            title_text=item["unit"],
            row=row,
            col=1
        )

    fig.update_layout(
        title="StructuraX - Building Response Comparison",
        barmode="group",
        template="plotly_white",
        height=900
    )

    return fig
