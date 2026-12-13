"""Interactive vector-field visualization for x_dot = a*x - x**3.

Run with: python3 pitchfork_bifurcation.py
Requires: numpy and plotly
"""

import numpy as np
import plotly.graph_objects as go


PARAMETERS = np.round(np.arange(-2.0, 2.0 + 0.1, 0.1), 1)
X = np.linspace(-2.0, 2.0, 401)


def equilibrium_data(a):
    """Return stable, unstable, and nonhyperbolic equilibrium locations."""
    if a < 0:
        return [0.0], [], []
    if a > 0:
        return [-np.sqrt(a), np.sqrt(a)], [0.0], []
    # At a=0, lambda=0; the cubic term makes the origin asymptotically stable.
    return [], [], [0.0]


def state_description(a):
    """Return LaTeX equilibrium descriptions for the current parameter."""
    if a > 0:
        root = np.sqrt(a)
        return (
            rf"\text{{Stable equilibrium}} \quad x^* = \pm {root:.2f}"
            r" \\ \text{Unstable equilibrium} \quad x^* = 0"
        )
    if a < 0:
        return r"\text{Stable equilibrium} \quad x^* = 0"
    return r"\text{Nonhyperbolic, asymptotically stable} \quad x^* = 0"


def title_text(a):
    return (
        r"$\begin{gathered}"
        rf"\text{{Supercritical pitchfork: }} a = {a:.1f}"
        r" \\ f(x) = ax - x^3"
        rf" \\ {state_description(a)}"
        r"\end{gathered}$"
    )


def slider_step(a):
    stable, unstable, neutral = equilibrium_data(a)
    return dict(
        method="update",
        label=f"{a:.1f}",
        args=[
            {
                "x": [X, stable, unstable, neutral],
                "y": [
                    a * X - X**3,
                    np.zeros(len(stable)),
                    np.zeros(len(unstable)),
                    np.zeros(len(neutral)),
                ],
            },
            {"title": {"text": title_text(a), "x": 0.5}},
        ],
    )


def build_figure():
    initial_a = float(PARAMETERS[0])
    stable, unstable, neutral = equilibrium_data(initial_a)

    figure = go.Figure(
        data=[
            go.Scatter(
                x=X,
                y=initial_a * X - X**3,
                mode="lines",
                name="Vector field",
                line=dict(color="#2563eb", width=2.5),
                hovertemplate="x = %{x:.2f}<br>f(x) = %{y:.2f}<extra></extra>",
            ),
            go.Scatter(
                x=stable,
                y=np.zeros(len(stable)),
                mode="markers",
                name="Stable (λ < 0)",
                marker=dict(color="green", size=11),
                hovertemplate="Equilibrium x* = %{x:.3f}<br>Stable (λ < 0)<extra></extra>",
            ),
            go.Scatter(
                x=unstable,
                y=np.zeros(len(unstable)),
                mode="markers",
                name="Unstable (λ > 0)",
                marker=dict(color="red", size=11),
                hovertemplate="Equilibrium x* = %{x:.3f}<br>Unstable (λ > 0)<extra></extra>",
            ),
            go.Scatter(
                x=neutral,
                y=np.zeros(len(neutral)),
                mode="markers",
                name="Nonhyperbolic (λ = 0)",
                marker=dict(color="gray", size=11),
                hovertemplate=(
                    "Equilibrium x* = %{x:.3f}<br>"
                    "Nonhyperbolic (λ = 0)<extra></extra>"
                ),
            ),
        ],
    )

    slider_steps = [slider_step(float(a)) for a in PARAMETERS]

    figure.update_layout(
        title=dict(
            text=title_text(initial_a),
            x=0.5,
        ),
        xaxis=dict(title="$x$", range=[-2, 2], zeroline=False),
        yaxis=dict(title="$f(x)$", range=[-6, 6], zeroline=False),
        shapes=[
            dict(
                type="line",
                xref="paper",
                x0=0,
                x1=1,
                yref="y",
                y0=0,
                y1=0,
                line=dict(color="black", width=1, dash="dash"),
            )
        ],
        sliders=[
            dict(
                active=0,
                currentvalue=dict(visible=False),
                pad=dict(t=35),
                steps=slider_steps,
            )
        ],
        template="plotly_white",
        hovermode="x",
        margin=dict(t=160, b=85),
    )
    return figure


if __name__ == "__main__":
    build_figure().show(renderer="browser")
