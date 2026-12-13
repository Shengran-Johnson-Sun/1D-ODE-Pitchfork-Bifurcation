# 1D ODE Visualization: Supercritical Pitchfork Bifurcation

An interactive web-based visualization of a one-dimensional (scalar) dynamical system, developed as part of my Directed Reading Program (DRP) on Perturbations and Stability of Differential Equations at Imperial College London.

This project is built using an AI-agent-driven workflow (Copilot). The mathematical model and system constraints were provided by me, while the agent generated the boilerplate code. I conducted the mathematical review and debugging.

![Demo](demo_1d_pitchfork.png)

## Mathematical Background

This project visualizes the 1D scalar ordinary differential equation:
$$\dot{x} = f(x) = ax - x^3$$

Because this is a 1D system, stability is determined purely by the sign of the linearization rate at the equilibrium $x^\*\$:
$$\lambda = f'(x^\*\) = a - 3(x^\*\)^2$$

- For $a \le 0$, $x^* = 0$ is the only equilibrium and is asymptotically stable $\lambda \le 0$.
- For $a > 0$, the origin becomes unstable $\lambda \ge 0$, and two new stable equilibria emerge at $x^* = \pm\sqrt{a}$. This is the exact point of a supercritical pitchfork bifurcation.

## Interactive Features
- **Parameter Slider**: Vary $a$ from -2.0 to 2.0 to observe the vector field and equilibria shift dynamically.
- **Dynamic MathJax Title**: The title updates in real-time to display the exact numerical equilibria and their stability states.
- **Detailed Hover Info**: Hover over the red/green dots to see the exact coordinates and linearization rates $\lambda$ at each equilibrium.

## Requirements & Usage

1. Install dependencies:
   ```bash
   pip install numpy plotly
