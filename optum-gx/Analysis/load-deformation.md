---
label: "10 Load-Deformation"
visibility: hidden
order: -9
---

# 10 Load-Deformation

::: {#sec-load-deformation}
:::

Load-Deformation analysis calculates the elastoplastic response by varying a common multiplier on all Multiplier loads. Self-weight and Fixed loads are held constant. GX calculates stresses and deformations at each step under the selected control scheme. The analysis requires at least one Multiplier load and a Result Point designated as the control point.

The uncommon settings in Deformation analysis are:

- **Reset displacements.** Yes or No. The default No, carries displacements from the previous stages. The Yes option zeros displacements and starts from a clean slate, disregarding the displacement history.

- **Initial Stresses.** Automatic or None. With no From stage, Automatic runs the initial stress analysis. With a From stage, Automatic inherits the stress state. The None option starts without the initial stress calculation and instead uses elastoplasticity to get the stress state.

- **Target.** Determines the analysis target from the following options:

  - **Displacement.** Specify the absolute displacement target, $U_{\text{target}}$, at the control point.

  - **Work.** Specify the target work, $w_{\text{target}}$.

  - **Multiplier.** Specify the initial multiplier, $\alpha_{\text{initial}}$, and target multiplier, $\alpha_{\text{target}}$ for Multiplier Loads.

- **Number of steps.** The number of discrete steps used in calculation.

- **Step Variation.** Constant variation of step size or Linear increase of step size.

- **Time Scope.** The time scope may be selected as either: Short Term or Long Term. Short Term deals with the instantaneous change to load and geometry, while Long Term deals with the changes after an extended (in principle infinitely long) period of time.

- **Seismic Accelerations.** Application of seismic accelerations in the global directions $k_x, k_y$ and $k_z$ in 3D. The seismic factors are applied on the unit weights to give the equivalent static loads. Seismic Accelerations are not available for axisymmetric models.

---

[Analysis contents](index.md)
