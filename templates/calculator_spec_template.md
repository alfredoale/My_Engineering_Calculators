# Calculation Sheet Template (No-Code Instructions for AI)

Use this structure to write a calculation sheet in plain language and standard math. An AI can read this sheet directly and recreate the calculator code, UI, and tests from it.

## Rules for Writing the Sheet
1. **Use consistent symbols** everywhere across *Given*, *We get*, *Procedure*, and *Variables Reference*.
2. **Always include units** on every input, intermediate result, and output.
3. **Show every step** in three lines: symbolic formula, substituted numbers from *Given*, and final result with units.
4. **Give real example values** in *Given* and *We get* so the AI can verify its code automatically.
5. **List assumptions and edge cases** in *Notes* (e.g., valid ranges, special cases, or standards referenced).

---

# [Calculator Title]

[One-sentence description of what the calculator computes.]

## Given

- $x_1 = \text{[value] [unit]}$
- $x_2 = \text{[value] [unit]}$

## We get

- $y_1 = \text{[expected value] [unit]}$
- $y_2 = \text{[expected value] [unit]}$

---

## Procedure

**Step 1: [Short description of this calculation]**

$$y_1 = \text{[symbolic formula]}$$

$$y_1 = \text{[formula with Given values plugged in]} = \text{[result] [unit]}$$

$$y_1 = \text{[result] [unit]}$$

---

**Step 2: [Short description of this calculation]**

$$y_2 = \text{[symbolic formula]}$$

$$y_2 = \text{[formula with Given values plugged in]} = \text{[result] [unit]}$$

$$y_2 = \text{[result] [unit]}$$

*(Repeat for additional steps as needed.)*

---

## Variables Reference

- $y_1 = \text{[Full name] ([unit])}$
- $y_2 = \text{[Full name] ([unit])}$
- $x_1 = \text{[Full name] ([unit])}$
- $x_2 = \text{[Full name] ([unit])}$

---

## Notes

**[Optional Subheading, e.g., Model Notes]:**

- [Key assumption or limitation.]
- [Valid range or edge case rule, if any.]
- [Source / standard reference, if any.]
