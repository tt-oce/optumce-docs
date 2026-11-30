---
label: "3 Common Analysis Settings"
visibility: hidden
order: -2
---

# 3 Common Analysis Settings

::: {#sec-analysis-settings}
:::

## 3.1 Finite elements {#sec-finite-elements}

The finite element settings include the Element type which may be chosen from: Lower, Upper, Mixed and Gauss element families. The mixed element is the default and preferable in most cases. In axisymmetri the mixed element is not available and it will instead default to Gauss. Seepage and mesh analyses do not have this option, as they have their own element type and only a mesh is applied, respectively. The finite element technology and element families are described in detail in the Theory manual.

## 3.2 Mesh settings and adaptivity {#sec-adaptivity}

The Mesh Option controls the target number of elements sent to the mesher and has the following options:

- **Minimal.** The target element count is set to 1, such that the mesher returns the mesh with as few elements as possible.

- **Coarse.** The target element count is set to 1000. This is the default Mesh Option.

- **Medium.** The target element count to 2000 in 2D and axisymmetric analyses and 5000 in 3D.

- **Fine.** The target element count to 5000 2D and axisymmetric and 10000 in 3D.

- **Very Fine.** The target element count to 10000 in 2D and axisymmetric analyses and 20000 in 3D.

- **User.** The user can manually input the target number of elements. Additionally the mesh adaptivity options may be specified manually.

The Mesh Adaptivity option can be enabled for all Analysis Types except Mesh and Initial Stress, as they do not calculate any meaningful parameters to base the adaptivity upon. The adaptivity options are:

- **Mesh Adaptivity.** Enable mesh adaptivity (Yes/No).

- **Adaptivity Iterations.** The number of times the mesh is iterated. The default value is 3. In the majority of cases 3-4 iterations will be appropriate.

- **Start elements.** The initial number of target elements for the first adaptivity iteration. The default value is 1000.

- **Adaptivity Control.** The measure on which the Adaptivity is controlled in each iteration. The default control parameter is Shear Dissipation. The mechanical control options (Shear Dissipation, Total Dissipation and Strain) are described in the Theory Manual.\
  Seepage analysis is special with regards to adaptivity as it uses spatial gradients of saturation and hydraulic head, weighted by 0.8 and 0.2, respectively. In mechanical analyses, hydraulic gradients can also contribute to mesh refinement when seepage results are available.

A special Mesh property is available for stages: Use Model Mesh. Since stages share all geometry and features it is possible to use the same mesh for all child stages. It is required that all prior From stages uses the Model Mesh, for it to be available to the current stage. Deactivating solids will remove that part of the mesh, but the remainder is identical and no mapping is needed. The Model Mesh is useful when it is not desired to have results mapped between changing meshes in staged construction.

## 3.3 Seepage Pressures {#sec-mechanical-hydraulic-settings}

The seepage pressure may be calculated automatically or alternatively user-specified. The User option allows for specification of a constant or parametric distribution of seepage pressures. The effective stress type can be set to Terzaghi or Bishop, which determines whether degree of saturation is considered (see Theory manual for specifics).

## 3.4 Safety {#sec-safety}

The common safety category has a single option:

- **Design Approach.** This parameter allows selection of partial coefficients applied to loads and certain material parameters for soils and structural elements (see [figure 3.1](#fig-designapproaches)). The default setting is unity, where input parameters remain unchanged.

::: {#fig-designapproaches}
:::

![](/static/analysis/designapproaches.png){role="img" aria-labelledby="figure-caption-3-1"}

:::custom-caption {#figure-caption-3-1 style="margin-top:0.4rem"}
**Figure 3.1.** Design approaches with partial coefficients following Eurocode 7. This window is opened from GX Project Settings.
:::

Following Eurocode 7, loads are classified as being either favorable or unfavorable to the structural integrity of the system under consideration. Moreover, within these two classifications, the loads must further be classified as being either permanent, variable, or accidental. Depending on the classification a partial factor is attached to the load. This factor is automatically multiplied onto the entered load magnitude.

On the materials side, Eurocode operates with partial factors on the parameters $c, \tan{\phi}$ and $c_u$. In Optum GX, the original material parameters are automatically factored before the analysis, leading to the reduced parameters:

$$
c_{red} =c/\gamma_{c} \tag{3.1}
$$

$$
\phi_{red} = \arctan{(\tan{(\phi)}/\gamma_{\phi})} \tag{3.2}
$$

$$
c_{u,red} = c_u/\gamma_{cu} \tag{3.3}
$$

Where $\gamma_c$, $\gamma_{\phi}$ and $\gamma_{cu}$ are the partial factors. The same approach is used for structural partial factors.

Additionally, the input material parameters will be mapped to the generated mesh and can be viewed as results. Therefore, the Design Approach property is relevant, as the resulting parameters may have partial coefficients applied to them. No partial coefficients impact Seepage analysis, hence Design Approach is not considered for this analysis type.\
Mapped parameters may be useful to view in space, especially when a parametric variation has been specified, as seen in [figure 3.2](#fig-meshparametric).

::: {#fig-meshparametric}
:::

![](/static/analysis/meshparametric.png){role="img" aria-labelledby="figure-caption-3-2"}

:::custom-caption {#figure-caption-3-2 style="margin-top:0.4rem"}
**Figure 3.2.** Parametric variation of undrained shear strength, $c_u$, in Mesh analysis result.
:::

## 3.5 Initial conditions {#sec-analysis-initial-conditions}

The From setting links the analysis to the results of a completed modelstage. Deformation and Load-Deformation can inherit the mechanical state from that stage. The results used by other analysis types depend on the calculation. For example, transient Seepage requires a starting pore-pressure field, and Target Factor of Safety requires a starting stress state. See [section 2.2](stages.md#sec-from-stage) for stage linkage.

When no From modelstage is selected, Deformation and Load-Deformation offer the options Automatic and None under Initial Stresses. Automatic runs a preliminary initial stress calculation. With None, the stage proceeds directly to the deformation calculation. When a From stage is set the stress state is inherited.

## 3.6 Applicability of settings {#sec-settings-applicability}

The common settings do not apply to all analysis types in every case. The applicability and exceptions of common settings are outlined in [table 3.1](#tab-analysis-settings).

::: {#tab-analysis-settings}
:::

| Setting | Mesh | Seepage | Initial Stress | Load Multiplier | Factor of Safety | Deformation | Load-Deformation |
|:---|:---|:---|:---|:---|:---|:---|:---|
| Element Type | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Mesh Option | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Mesh Adaptivity | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{a}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Adaptivity Control | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{b}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{b}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{a,b}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{b}$ |
| Seepage Pressures | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Design Approach | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| From | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{c}$ | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{c}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{c}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Time Scope | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{d}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{d}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span>$^{e}$ | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |
| Seismic accelerations | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="No" style="color:#cf5252">×</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> | <span role="img" aria-label="Yes" style="color:#24865d">✓</span> |

<sup>a</sup> Consolidation uses a single mesh and skips adaptive remeshing.\
<sup>b</sup> Shown with *Mesh Option = User* and mesh adaptivity enabled.\
<sup>c</sup> Required for transient Seepage and Target Factor of Safety. Load Multiplier and Ultimate Factor of Safety can use linked hydraulic results.\
<sup>d</sup> The property is shown for eligible solid material combinations. Otherwise GX uses *Long Term*.\
<sup>e</sup> Elastic Deformation uses *Long Term*. *Variable* is available with Elastoplastic Deformation.

:::custom-caption {style="margin-top:0.4rem"}
**Table 3.1.** Applicability of common settings in the analysis properties.
:::

## 3.7 Advanced Analysis settings

### 3.7.1 Solver and numerical controls {#sec-solver-controls}

The default solver settings are intended for general use. These settings should only be altered with great care by advanced users with clear intent and knowledge on the subject of optimization solvers. The available settings can be found in **Settings** $\rightarrow$ **Model/Stage Settings** $\rightarrow$ **Solver**, which also means they can be controlled on individual modelstage basis. The solver settings are outline in the following:

- **Solver type.** Selects the conic optimization solver, MOSEK (MSK) or Clarabel (CLB).

- **Sparse solver.** Selects Eigen or Intel MKL PARDISO for the sparse linear equations in Seepage and Elastic Deformation. This setting also applies to automatic seepage calculations.

- **Non-negative multiplier.** Restricts a free load multiplier to zero or greater. A negative multiplier reverses the direction of the reference multiplier loads.

- **Write problem to file.** With Clarabel selected, writes the assembled optimization problem to a `.json` file.

  - **Write problem only.** With Clarabel export enabled, writes the problem and stops before solving.

**MOSEK (MSK)**

- **Order method.** Controls the ordering of equations for factorization. **FREE** lets MOSEK choose the ordering. **APPMINLOC** uses an approximate minimum local fill-in ordering. **TRYGRAPHPAR** tries graph partitioning and **FORCEGRAPHPAR** requires it.

- **Solve form.** The selector offers **Auto**, **Primal** and **Dual**. The current GX stage calculation always requests the primal form.

- **Primal feasibility tolerance.** Controls the allowed residual in the primal constraints of the conic problem.

- **Dual feasibility tolerance.** The current setting is passed to MOSEK’s linear-problem parameter `intpntTolDfeas`. The conic dual feasibility tolerance uses MOSEK’s default.

- **Relative gap tolerance.** Controls the allowed difference between the primal and dual objective values relative to their scale.

- **Tol1, feasible** and **Tol2, feasible.** These thresholds are used by the GX callback to stop the optimizer early. Tol1 checks the changes in the primal and dual objective values and the gap between them. Tol2 checks how close the optimizer status indicator is to the feasible value.

- **Tol1, infeasible** and **Tol2, infeasible.** The first sets the objective magnitude that both objective values must exceed in absolute value. The second checks how close the optimizer status indicator is to the infeasible value. The GX callback uses both tests when deciding whether to stop.

**Clarabel (CLB)**

- **Solve Method.** Selects the direct linear solver used inside Clarabel. The options are QDLDL, FAER, MKL, PANUA, cuDSS (GPU) and cuDSS hybrid (GPU/CPU). The cuDSS options require an NVIDIA GPU driver.

- **Max threads.** Limits the threads used by a multithreaded solve method. Zero lets the solver choose.

- **Drop sparse zeros.** Removes explicitly stored zero entries from the sparse input matrices.

- **Max iterations, Time limit \[s\] and Max step fraction.** Limit the number of interior-point iterations, the elapsed time and the fraction of the available step taken in each optimizer iteration, respectively. A time limit of zero removes the time cap.

- **Absolute gap tolerance, Relative gap tolerance and Feasibility tolerance.** Set the allowed objective gap in absolute and relative terms and the tolerance for primal and dual constraint residuals.

- **Static regularization.** Adds a diagonal shift to the linear system before factorization. **Static reg. constant** sets the base shift. **Static reg. proportional** adds a term scaled by the largest absolute diagonal entry.

- **Dynamic regularization.** Stabilizes small pivots during factorization. **Dynamic reg. eps** sets the threshold for applying the correction and **Dynamic reg. delta** sets the shift.

- **Iterative refinement.** Corrects residual errors after a direct linear solve. **Iter. refine relative tolerance** and **Iter. refine absolute tolerance** set the residual targets. **Iter. refine max iterations** limits the correction passes, and **Iter. refine stop ratio** stops refinement when the residual improves too slowly.

- **Equilibrate.** Internally rescales the optimization data before solving. **Equilibrate min scaling** and **Equilibrate max scaling** bound the scale factors. **Equilibrate max iterations** limits the scaling passes.

**Analysis controls**

The controls under **Model/Stage Settings** $\rightarrow$ **Analysis** apply to the GX calculation around the solver.

- **Tol, Tol2 and Max iterations.** Set the convergence tolerances and the iteration limit for the applicable GX analysis loop. The convergence measures depend on the analysis type.

- **TolEquilibrium.** Sets the tolerance for equilibrium residuals in the analyses that check them.

- **TolSeepage and Max iterations (seepage).** Set the convergence tolerance and iteration limit for the seepage calculation.

- **Step adjustment (deformation).** Controls the update of trial steps during fixed-point elastoplastic Deformation.

- **Damping, Damping factor and Damping Imax.** Enable numerical damping of constitutive updates, set the factor used in the damping calculation and specify the iteration threshold after which stronger damping limits apply.

- **Rigid elasticity.** Assigns numerical stiffness to eligible rigid components. GX shows a stiffness or a stiffness ratio depending on the analysis type.

- **Gauss on boundaries.** Allows Gauss elements to be used in place of Mixed elements at eligible boundaries.

- **LA stress mapping.** Transfers the stress field between meshes during adaptive Load Multiplier calculations that use fixed-point iteration.

**Scaling**

The **Scaling** tab controls how GX scales the model before passing it to the solver. Results are converted back to the model units.

- **Scaling scheme.** **Balanced** derives numerical scales from the model. **Unit Weight** sets the force scale proportional to the cube of the length scale. **Exponent** uses the specified exponent in place of three. **Custom** uses the specified length, force and stiffness scales.

- **Stiffness scaling scheme.** For Balanced scaling, **Adjust Force** includes the stiffness adjustment in the force scale. **Separate** applies a separate stiffness scale.

---

[Analysis contents](index.md)
