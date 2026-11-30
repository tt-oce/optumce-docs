---
label: "7 Load Multiplier"
visibility: hidden
order: -6
---

# 7 Load Multiplier

::: {#sec-load-multiplier}
:::

Load multiplier analysis applies limit analysis theorems to allow for the rapid assessment of the stability or bearing capacity of geostructures without having to perform an exhaustive step-by-step elastoplastic analysis.

Both Fixed and Multiplier loads are applicable. In load Multiplier, the former are kept constant while the latter are amplified until a state of incipient collapse is attained. The factor by which the multiplier loads need to be amplified in order to cause collapse is also referred to as the collapse multiplier, or simply the load multiplier.

In addition to determining the collapse multiplier for a set of external loads, it is also possible to compute the factor by which gravity should be amplified in order to achieve a state of collapse. This feature is useful for example in connection with slope stability.

Furthermore a seismic multiplier can be used to investigate the impact of seismic accelerations and obtain a seismic multiplier.

The unique settings in Load Multiplier analysis are:

- **Seismic Accelerations.** Application of seismic accelerations in the global directions $k_x, k_y$ and $k_z$ in 3D. The seismic factors are applied on the unit weights to give the equivalent static loads. Seismic Accelerations are not available for axisymmetric models.

- **Multiplier.** Selection of what is to be multiplied: Load, Gravity, Seismic. [Table 7.1](#tab-multiplier) summarizes what is applied in each case.

::: {#tab-multiplier}
:::

| Load contribution | Multiplier setting Load | Multiplier setting Gravity | Multiplier setting Seismic |
|:---|:---|:---|:---|
| Applied Fixed loads | <span style="color: darkgray">Constant</span> | <span style="color: darkgray">Constant</span> | <span style="color: darkgray">Constant</span> |
| Applied Multiplier loads | <span style="color: green">Multiplied</span> | <span style="color: red">Omitted</span> | <span style="color: green">Multiplied</span> |
| Self-weight | <span style="color: darkgray">Constant</span> | <span style="color: green">Multiplied</span> | <span style="color: darkgray">Constant</span> |
| Seismic accelerations | <span style="color: darkgray">Constant</span> | <span style="color: darkgray">Constant</span> | <span style="color: green">Multiplied</span> |

:::custom-caption {style="margin-top:0.4rem"}
**Table 7.1.** Load contributions in Load Multiplier analysis. To access the Seismic Multiplier option the Seismic Accelerations must be activated.
:::

Additionally, the **Time Scope** setting is available when only certain solid materials are in the model: Mohr-Coulomb Engineering, Linear Elastic, Rigid or a combination of the three. For the remaining material models the input parameters implicitly determine the time scope.

---

[Analysis contents](index.md)
