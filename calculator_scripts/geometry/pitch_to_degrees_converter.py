"""
Converts a pitch expressed as vertical rise in inches per horizontal foot (in/ft)
into an inclination angle in degrees (°).
"""

import math

from core.calculator_model import Calculation


def calculate_pitch_to_degrees(inputs: dict, precisions: dict) -> dict:
    """Calculate the inclination angle in degrees from pitch in in/ft."""
    p = float(inputs["p"])

    # Step 1: Convert pitch to a dimensionless slope ratio
    s = p / 12.0

    # Step 2: Calculate the inclination angle in radians
    theta_rad = math.atan(s)

    # Step 3: Convert the inclination angle from radians to degrees
    theta = theta_rad * (180.0 / math.pi)

    # Precisions
    p_p = precisions.get("p", 2)
    p_s = precisions.get("s", 2)
    p_theta_rad = precisions.get("theta_rad", 4)
    p_theta = precisions.get("theta", 2)

    return {
        "main_result_latex": rf"$$\theta = {theta:.{p_theta}f}^\circ$$",
        "results": {
            "s": s,
            "theta_rad": theta_rad,
            "theta": theta,
        },
        "steps": [
            {
                "step": 1,
                "description": "Convert pitch to a dimensionless slope ratio ($s$)",
                "formula_general": r"$$s = \frac{p}{12\text{ in/ft}}$$",
                "formula_substituted": (
                    rf"$$s = \frac{{{p:.{p_p}f}\text{{ in/ft}}}}{{12\text{{ in/ft}}}} "
                    rf"= {s:.{p_s}f}$$"
                ),
                "symbol": "s",
                "latex": "s",
                "result": s,
                "precision": p_s,
                "units": "",
            },
            {
                "step": 2,
                "description": r"Calculate the inclination angle in radians ($\theta_{\text{rad}}$)",
                "formula_general": r"$$\theta_{\text{rad}} = \arctan(s)$$",
                "formula_substituted": (
                    rf"$$\theta_{{\text{{rad}}}} = \arctan({s:.{p_s}f}) "
                    rf"= {theta_rad:.{p_theta_rad}f}\text{{ rad}}$$"
                ),
                "symbol": "theta_rad",
                "latex": r"\theta_{\text{rad}}",
                "result": theta_rad,
                "precision": p_theta_rad,
                "units": "rad",
            },
            {
                "step": 3,
                "description": r"Convert the inclination angle from radians to degrees ($\theta$)",
                "formula_general": r"$$\theta = \theta_{\text{rad}} \times \frac{180^\circ}{\pi}$$",
                "formula_substituted": (
                    rf"$$\theta = {theta_rad:.{p_theta_rad}f}\text{{ rad}} \times "
                    rf"\frac{{180^\circ}}{{\pi}} = {theta:.{p_theta}f}^\circ$$"
                ),
                "symbol": "theta",
                "latex": r"\theta",
                "result": theta,
                "precision": p_theta,
                "units": "°",
            },
        ],
    }


pitch_to_degrees_variables = [
    {
        "symbol": "theta",
        "latex": r"\theta",
        "name": "Inclination angle (degrees)",
        "units": "°",
        "is_input": False,
    },
    {
        "symbol": "theta_rad",
        "latex": r"\theta_{\text{rad}}",
        "name": "Inclination angle (radians)",
        "units": "rad",
        "is_input": False,
    },
    {
        "symbol": "s",
        "latex": "s",
        "name": "Slope ratio (dimensionless)",
        "units": "",
        "is_input": False,
    },
    {
        "symbol": "p",
        "latex": "p",
        "name": "Pitch",
        "units": "in/ft",
        "is_input": True,
        "step": 0.5,
        "help": "Vertical rise in inches per horizontal foot (in/ft).",
    },
]


pitch_to_degrees_notes = (
    "**Calculation Notes:**\n"
    "- **Unit conversion:** Because $1\\text{ ft} = 12\\text{ in}$, dividing pitch in "
    "$\\text{in/ft}$ by $12\\text{ in/ft}$ yields the unitless rise-over-run slope ratio "
    "($s = \\text{rise} / \\text{run}$).\n"
    "- **Standard reference:** Standard trigonometric identity "
    "($\\theta = \\arctan(\\text{rise}/\\text{run})$)."
)


pitch_to_degrees_calculator = Calculation(
    calc_id="pitch_to_degrees_converter",
    title="Pitch to Degrees Converter",
    subtitle="Converts a pitch expressed as vertical rise in inches per horizontal foot ($\\text{in/ft}$) into an inclination angle in degrees ($^\\circ$).",
    variables=pitch_to_degrees_variables,
    calculate_fn=calculate_pitch_to_degrees,
    code_custom_notes=pitch_to_degrees_notes,
)
