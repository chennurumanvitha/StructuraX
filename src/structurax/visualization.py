
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def create_response_dashboard(result):
    """
    Create interactive earthquake-response graphs.
    """

    num_floors = result.displacement.shape[1]

    fig = make_subplots(
        rows=3,
        cols=1,
        subplot_titles=(
            "Floor Displacement Response",
            "Floor Acceleration Response",
            "Base Shear Response"
        ),
        vertical_spacing=0.12
    )

    # Floor displacement
    for floor in range(num_floors):
        fig.add_trace(
            go.Scatter(
                x=result.time,
                y=result.displacement[:, floor],
                mode="lines",
                name=f"Floor {floor + 1}"
            ),
            row=1,
            col=1
        )

    # Floor acceleration
    for floor in range(num_floors):
        fig.add_trace(
            go.Scatter(
                x=result.time,
                y=result.acceleration[:, floor],
                mode="lines",
                name=f"Floor {floor + 1}",
                showlegend=False
            ),
            row=2,
            col=1
        )

    # Base shear
    fig.add_trace(
        go.Scatter(
            x=result.time,
            y=result.base_shear,
            mode="lines",
            name="Base Shear"
        ),
        row=3,
        col=1
    )

    fig.update_xaxes(title_text="Time (seconds)", row=1, col=1)
    fig.update_xaxes(title_text="Time (seconds)", row=2, col=1)
    fig.update_xaxes(title_text="Time (seconds)", row=3, col=1)

    fig.update_yaxes(title_text="Displacement (m)", row=1, col=1)
    fig.update_yaxes(title_text="Acceleration (m/s²)", row=2, col=1)
    fig.update_yaxes(title_text="Base Shear (N)", row=3, col=1)

    fig.update_layout(
        title="StructuraX - Earthquake Response Analysis",
        height=900,
        template="plotly_white",
        hovermode="x unified"
    )

    return fig


def create_mode_shape_chart(mode_shapes, storey_heights):
    """
    Visualize natural vibration mode shapes
    of the simplified building model.
    """

    num_floors = len(storey_heights)

    floor_levels = np.cumsum(
        np.asarray(storey_heights, dtype=float)
    )

    fig = go.Figure()

    for mode in range(mode_shapes.shape[1]):

        shape = mode_shapes[:, mode]

        max_value = np.max(np.abs(shape))

        if max_value > 0:
            shape = shape / max_value

        x_values = np.concatenate(([0], shape))
        y_values = np.concatenate(([0], floor_levels))

        fig.add_trace(
            go.Scatter(
                x=x_values,
                y=y_values,
                mode="lines+markers",
                name=f"Mode {mode + 1}"
            )
        )

    fig.update_layout(
        title="StructuraX - Natural Vibration Mode Shapes",
        xaxis_title="Normalized Horizontal Displacement",
        yaxis_title="Building Height (m)",
        template="plotly_white",
        height=600,
        hovermode="closest"
    )

    return fig
