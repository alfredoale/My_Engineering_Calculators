"""
Converts an inclination angle in degrees (°) into a pitch expressed as vertical
rise in inches per horizontal foot (in/ft).
"""

import math

from core.calculator_model import Calculation


def calculate_degrees_to_pitch(inputs: dict, precisions: dict) -> dict:
    """Calculate pitch in in/ft from an inclination angle in degrees."""
    theta = float(inputs["theta"])

    if abs(theta) >= 90.0:
        raise ValueError("Inclination angle must be strictly between -90° and 90°.")

    theta_rad = theta * (math.pi / 180.0)
    s = math.tan(theta_rad)
    p = s * 12.0

    p_theta = precisions.get("theta", 2)
    p_theta_rad = precisions.get("theta_rad", 4)
    p_s = precisions.get("s", 2)
    p_p = precisions.get("p", 2)

    return {
        "main_result_latex": rf"$$p = {p:.{p_p}f}\text{{ in/ft}}$$",
        "results": {
            "theta_rad": theta_rad,
            "s": s,
            "p": p,
        },
        "steps": [
            {
                "step": 1,
                "description": r"Convert inclination angle from degrees to radians ($\theta_{\text{rad}}$)",
                "formula_general": r"$$\theta_{\text{rad}} = \theta \times \frac{\pi}{180^\circ}$$",
                "formula_substituted": (
                    rf"$$\theta_{{\text{{rad}}}} = {theta:.{p_theta}f}^\circ \times "
                    rf"\frac{{\pi}}{{180^\circ}} = {theta_rad:.{p_theta_rad}f}\text{{ rad}}$$"
                ),
                "symbol": "theta_rad",
                "latex": r"\theta_{\text{rad}}",
                "result": theta_rad,
                "precision": p_theta_rad,
                "units": "rad",
            },
            {
                "step": 2,
                "description": "Calculate the dimensionless slope ratio ($s$)",
                "formula_general": r"$$s = \tan(\theta_{\text{rad}})$$",
                "formula_substituted": (
                    rf"$$s = \tan({theta_rad:.{p_theta_rad}f}\text{{ rad}}) "
                    rf"= {s:.{p_s}f}$$"
                ),
                "symbol": "s",
                "latex": "s",
                "result": s,
                "precision": p_s,
                "units": "",
            },
            {
                "step": 3,
                "description": "Convert slope ratio to pitch ($p$)",
                "formula_general": r"$$p = s \times 12\text{ in/ft}$$",
                "formula_substituted": (
                    rf"$$p = {s:.{p_s}f} \times 12\text{{ in/ft}} "
                    rf"= {p:.{p_p}f}\text{{ in/ft}}$$"
                ),
                "symbol": "p",
                "latex": "p",
                "result": p,
                "precision": p_p,
                "units": "in/ft",
            },
        ],
    }


degrees_to_pitch_variables = [
    {
        "symbol": "p",
        "latex": "p",
        "name": "Pitch",
        "units": "in/ft",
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
        "symbol": "theta_rad",
        "latex": r"\theta_{\text{rad}}",
        "name": "Inclination angle (radians)",
        "units": "rad",
        "is_input": False,
    },
    {
        "symbol": "theta",
        "latex": r"\theta",
        "name": "Inclination angle",
        "units": "°",
        "is_input": True,
        "min": -89.99,
        "max": 89.99,
        "step": 0.5,
        "help": "Inclination angle in degrees (°), strictly between -90° and 90°.",
    },
]


degrees_to_pitch_notes = (
    "**Calculation Notes:**\n"
    "- **Unit conversion:** Because $1\\text{ ft} = 12\\text{ in}$, multiplying the unitless "
    "rise-over-run slope ratio ($s = \\tan(\\theta_{\\text{rad}})$) by $12\\text{ in/ft}$ "
    "yields the pitch in $\\text{in/ft}$.\n"
    "- **Valid range:** Inclination angles must satisfy $-90^\\circ < \\theta < 90^\\circ$; "
    "a purely vertical surface ($90^\\circ$) has no finite pitch.\n"
    "- **Standard reference:** Standard trigonometric identity "
    "($\\text{rise}/\\text{run} = \\tan(\\theta)$)."
)


degrees_to_pitch_calculator = Calculation(
    calc_id="degrees_to_pitch_converter",
    title="Degrees to Pitch Converter",
    subtitle="Converts an inclination angle in degrees ($^\\circ$) into a pitch expressed as vertical rise in inches per horizontal foot ($\\text{in/ft}$).",
    variables=degrees_to_pitch_variables,
    calculate_fn=calculate_degrees_to_pitch,
    code_custom_notes=degrees_to_pitch_notes,
)
