---
label: "9 Deformation"
visibility: hidden
order: -8
---

# 9 Deformation

::: {#sec-deformation}
:::

Deformation analysis computes the response to prescribed loads and can be used in linked stages to model construction sequences in a staged construction scenario (e.g. excavation, embankment construction, etc.). Gravity is always included and only fixed loads are considered in deformation analysis, while multiplier loads are ignored.

The uncommon settings in Deformation analysis are:

- **Reset displacements.** Yes or No. The default No, carries displacements from the previous stages. The Yes option zeros displacements by setting the displacement reference to zero at the start of the stage.

- **Seismic Accelerations.** Application of seismic accelerations in the global directions $k_x, k_y$ and $k_z$ in 3D. The seismic factors are applied on the unit weights to give the equivalent static loads. Seismic Accelerations are not available for axisymmetric models.

- **Analysis Type.** The deformation may either be calculated using the Elastic or the Elastoplastic approach.

- **Time Scope.** The time scope for Elastoplasic analysis may be selected as either: Short Term, Long Term or Variable. For Elastic analysis the time scope is Long Term. Short Term deals with the instantaneous change to load and geometry, while Long Term deals with the changes afters an extended (in principle infinitely long) period of time. Select Variable time scope to run Consolidation analysis.

- **Initial Stresses.** Whether to use Automatic or no initial stress calculation.

The Elastic Analysis Type does not consider yield conditions, tension cut-offs or interfaces. The Elastoplastic Analysis Type applies the yield conditions of materials that have a strength envelope.

Fixed loads are not considered as a part of automatic initial stress calculation in deformation analysis, but rather applied as part of the deformation analysis itself.

## 9.1 Consolidation {#sec-consolidation}

Consolidation analysis is applicable to situations where the generation and dissipation of excess pore pressures with time are of interest. Examples include rapidly loaded foundations, embankment construction, excavations and various other staged construction analyses. It is not recommended to probe the ultimate limit state by means of Consolidation analysis. For such information, Load Multiplier, Factor of Safety or Load-Deformation analysis should be used. The pore fluid pressure in GX is divided into the pore pressure due to seepage or static water table, $p_s$, and excess pore pressure $p_e$ generated in response to deformation of materials (refer to the Theory manual). Only materials with the drainage setting Drained/Undrained allow for excess pore pressures and are of interest in consolidation analysis (refer to the Material manual).

The additional settings when Variable Time Scope (Consolidation) is selected are:

- **Target.** Set analysis target: Time or Consolidation degree.

- **Time.** The total time of the analysis from the initial state i.e. two consecutive consolidation analyses of length 200 days each, should have time input 200 days and 400 days.

- **Target U \[%\].** Consolidation degree target in percent. The target percentage starts from 0% in each modelstage.

- **Number of steps.** The number of discrete steps used in calculation.

- **Step Variation.** Constant variation of step size or Linear increase of step size. The step sizes with Target U may be adjusted during calculation to reach the Consolidation degree in the specified Number of steps.

The Consolidation Boundary Condition, Fixed Excess Pressure, may be applied to prescribe excess pressure to model boundaries.

---

[Analysis contents](index.md)
