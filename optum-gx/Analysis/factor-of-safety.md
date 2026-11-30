---
label: "8 Factor of Safety"
visibility: hidden
order: -7
---

# 8 Factor of Safety

::: {#sec-factor-of-safety}
:::

While Load Multiplier deals with the problem of determining the ultimate magnitude of a set of reference loads, Factor of Safety analysis deals with the complementary problem of determining the strength necessary to prevent collapse given a set of actual loads.

The Factor of Safety analysis in Optum GX proceeds by computing a strength reduction factor by which the material parameters need to be reduced in order to attain a state of incipient collapse. A factor greater than 1 thus implies a stable system while a factor less than 1 implies that additional strength is required to prevent collapse.

Depending on the model in question, one or more of the parameters are reduced in a particular way that affects the value of the parameters actually leading to collapse. For example, for Mohr-Coulomb, $c$ and $\tan{(\phi)}$ are reduced by the same amount. So for an initial set of $c = 10 \text{ kPa}$ and $\phi = 25^{\circ}$, a reduction factor equal to 1.3, gives reduced strengths of $c_{\mathrm{red}} = c/1.3 = 7.7\text{ kPa}$ and $c_{\mathrm{red}} = \arctan(\tan( 25\deg)/1.3) = 19.7^{\circ}$. This reduction strategy is consistent with the commonly used definition of the Factor of Safety (FS):

$$
\text{FS} = \frac{c}{c_{\mathrm{red}}}=\frac{\tan{(\phi)}}{\tan({c_{\mathrm{red}})}} \tag{8.1}
$$

In other words, the strength reduction factor may be viewed as the Factor of Safety. [Table 8.1](#tab-fossolidstrengthreduction) provides an overview of the reduction strategies used for the different models available in Optum GX.

::: {#tab-fossolidstrengthreduction}
:::

| Solid material / strength envelope | Reduced parameters |
|:---|:---|
| Mohr-Coulomb | $c,\ \tan(\phi),\ f_t^\ast$ |
| Mohr-Coulomb Engineering | $c,\ \tan(\phi),\ f_t^\ast$ |
| Mohr-Coulomb Engineering (Short Term, Drained/Undrained) | $c_u,\ f_t^\ast$ |
| Multi Mohr-Coulomb | $c_i^{**},\ \tan(\phi_i^{**}),\ f_t^\ast$ |
| Drucker-Prager | $k,\ M,\ f_t^\ast$ |
| Hoek-Brown | $\sigma_{\mathrm{ci}},\ m_i$ |
| Tresca | $c_u,\ f_t^\ast$ |
| Generalised Tresca | $c_{u,c},\ c_{u,e},\ f_t^\ast$ |
| AUS | $s_{u,c},\ s_{u,e},\ f_t^\ast$ |
| NGI-ADP (Ultimate only) | $s_u^A,\ f_t^\ast$ |
| Modified Cam Clay | $c,\ \tan\phi,\ f_t^\ast$ |
| HMC | $c,\ \tan\phi,\ f_t^\ast$ |
| Hardening Soil | $c,\ \tan\phi,\ f_t^\ast$ |
| Reinforced Concrete (solid) | $f_c,\ f_t,\ f_y$ |

<sup>\*</sup>Tensile strength is only reduced when a tension cut-off is active.\
<sup>\*\*</sup>$i$ runs over the active segments of the Multi MC envelope. In the Fit options, the reduction is applied to the respective parameters.

:::custom-caption {style="margin-top:0.4rem"}
**Table 8.1.** Solid material parameters reduced in Factor of Safety analysis.
:::

In addition to the strategy of defining the strength reduction factor in terms of soil parameters, it may also in some cases, be convenient to use the reduction in strength of certain structural element necessary to cause collapse as a measure of the factor of safety of the system. For example, for an excavation supported by a sheet pile wall, the factor of safety could be defined as

$$
\text{FS} = \frac{m_p}{m_{p,red}} \tag{8.2}
$$

Where $m_p$ is the plastic moment (yield moment).

The Factor of Safety analysis allows options for reduction in either the strength of the solids according to [table 8.1](#tab-fossolidstrengthreduction) or a reduction in the strength of structural elements: Plates, Anchors or Plates and Anchors. The structural reduction strategy is as summarized in [table 8.2](#tab-fosstructuralstrengthreduction).

::: {#tab-fosstructuralstrengthreduction}
:::

| Structural feature | Reduce Strength in | Reduced parameters |
|:---|:---|:---|
| General Plate or Sheet Pile, 2D | Plates | $n_{px},\ m_{px}$ |
| General Plate or Sheet Pile, 3D | Plates | $n_{px},\ n_{py},\ n_{pxy},\ m_{px},\ m_{py},\ m_{pxy}$ |
| Flat Plate (steel) | Plates | $n_p,\ m_p$ |
| Flat Plate (concrete), 2D | Plates | $f_t,\ f_c, m_{px}^{+},\ m_{px}^{-}$ |
| Flat Plate (concrete), 3D | Plates | $f_t,\ f_c,\ m_{px}^{+},\ m_{px}^{-},\ m_{py}^{+},\ m_{py}^{-}$ |
| Beam, 3D | Plates | $n_p,\ m_{py},\ m_{pz},\ t_p$ |
| Fixed End Anchor | Anchors | $n_p$ |
| Connector | Anchors | $n_p$ |
| Geogrid | — | None |

:::custom-caption {style="margin-top:0.4rem"}
**Table 8.2.** Structural strength reduction in Factor of Safety analysis. A number of the structural features have multiple sets of strength parameters. Only the primary set is shown here, as the sets may simply be interconverted.
:::

The uncommon settings in Factor of Safety analysis are:

- **Seismic Accelerations.** Application of seismic accelerations in the global directions $k_x, k_y$ and $k_z$ in 3D. The seismic factors are applied on the unit weights to give the equivalent static loads. Seismic Accelerations are not available for axisymmetric models.

- **Reduce Strength in** Choose what type of elements to have their strength reduced from options: Solids, Plates, Anchors or Plates and Anchors. The procedure is described in the preceding and the parameters are shown in [tables 8.1](#tab-fossolidstrengthreduction) and [8.2](#tab-fosstructuralstrengthreduction).

- **Analysis type.** The Factor of Safety may either be found as the Ultimate, with the factors reduced to a state of incipient collapse or as the Target, where a reduction factor is prescribed and the state it induces is calculated. The Target option requires a completed stage selected under From.

Additionally, the **Time Scope** setting is available when only certain solid materials are in the model: Mohr-Coulomb Engineering, Linear Elastic, Rigid or a combination of the three. For the remaining material models the input parameters implicitly determine the time scope.

The ultimate approach iterates through trial reduction factors until a suitable threshold is reached. GX can use limit analysis to calculate a collapse multiplier for each trial strength reduction factor. The ultimate factor of safety is the strength reduction factor for which the collapse multiplier is unity. GX uses a bisection-based search when a structural reduction scope is selected, when the model contains Water material, or when the limit analysis procedure fails to return a valid result.

The Target approach attempts to reduce the strength parameters by the provided Factor of Safety target. An elastoplastic deformation analysis is then carried out starting from the From modelstage’s stress state. The NGI-ADP material model does not have an elastoplastic formulation and it is therefore unavailable for target Factor of Safety.

*\[To be written: NGI-ADP, the undrained strength ratios are kept fixed as $s_u^A$ is reduced. kept fixed as $s_u^A$ is reduced.\]*

---

[Analysis contents](index.md)
