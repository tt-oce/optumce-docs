---
label: "6 Initial Stress"
visibility: hidden
order: -5
---

# 6 Initial Stress

::: {#sec-initial-stress}
:::

The initial stresses in the ground are in many cases an important aspect of strength and deformation analysis. In geotechnics, the initial stress state is usually characterized by the earth pressure coefficient:

$$
K_0 = \frac{\sigma_h'}{\sigma_v'} \tag{6.1}
$$

where $\sigma_v'$ and $\sigma_h'$ are the effective vertical and horizontal stresses respectively. In Optum GX, it is assumed that gravity acts opposite to the y-direction in 2D and z-direction in 3D and we thus have:

::: {#eq-initial-stress-k0-directions}
:::

$$
\begin{aligned}
K_0 &= \frac{\sigma_x'}{\sigma_y'} = \frac{\sigma_z'}{\sigma_y'} && \text{for 2D},\\
K_0 &= \frac{\sigma_x'}{\sigma_z'} = \frac{\sigma_y'}{\sigma_z'} && \text{for 3D}.
\end{aligned} \tag{6.2}
$$

For simple rectangular domains supported at the bottom and on the sides, the vertical stresses must be such that equilibrium equations are satisfied. For a constant unit weight this implies a linear variation with depth. The horizontal stresses can then be specified as

$$
\begin{aligned}
\sigma_x' &= \sigma_z' = K_0\sigma_y' && \text{for 2D},\\
\sigma_x' &= \sigma_y' = K_0\sigma_z' && \text{for 3D}.
\end{aligned} \tag{6.3}
$$

where $K_0$ must be such that the yield conditions are satisfied. For a purely frictional Mohr-Coulomb material, the bounds on $K_0$ are the well-known active and passive earth pressure coefficients:

::: {#eq-k-0-bounds}
:::

$$
\frac{1-\sin{\phi}}{1+\sin{\phi}} \leq K_0 \leq \frac{1+\sin{\phi}}{1-\sin{\phi}} \tag{6.4}
$$

For problems involving more complex geometries and/or constitutive models, it generally not possible to prescribe the initial stresses in this simple way. In such cases, the Initial Stresses analysis available in Optum GX is convenient. This analysis aims to determine a stress field that:

- Satisfies the equilibrium and boundary conditions.

- Satisfies the yield conditions.

- Satisfies the earth pressure condition in [equation (6.2)](#eq-initial-stress-k0-directions) ‘to the greatest possible extent’.

Whereas the two first conditions cannot be negotiated, there is some flexibility with respect to the last one. The determination of the applied earth pressure condition is outlined for each Initial Stress Analysis Type in the following and described in detail in the Theory manual.

**Note.** Fixed loads (shown in green) and material self-weights are included into the Initial Stress procedure. These loads should therefore be regarded as having always been present, i.e. they are not a result of any known process of load application. If the fixed loads are meant to account for surcharge, i.e. soil whose strength and stiffness are neglected but whose weight is included in the analysis, this is a reasonable assumption. In other cases where the initial Fixed loads are the result of a deliberate application of load through some known process, it is advisable to account for this process in a separate Deformation analysis modelstage. Multiplier loads are ignored in initial stress calculations. If seepage boundary conditions are applied, the seepage pressures are determined before commencing the Initial Stress procedure. Note that $K_0$ refers to the ratio between the effective horizontal and vertical stresses.

## 6.1 Elastoplastic initial stresses {#sec-initial-stress-elastoplastic}

The default option. GX determines a stress field subject to equilibrium, supports and yield conditions. An auxillary elastic law is applied in the optimization problem to select a stress field from those that satisfy the aforementioned conditions. For soil materials the auxillary Young’s modulus is $^{*}E = 1 MPa$ and the auxillary Poisson’s ratio is taken from the materials initial conditions $K_0$ as $^{*}\nu=\frac{K_0}{1+K_0}$. For a simple rectangular domain supported on the sides and at the bottom this gives $\frac{\sigma_h'}{\sigma_v'}= \frac{^{*}\nu}{1+^{*}\nu}=K_0$. In general problems the calculated stress ratio may vary throughout the domain. The yield conditions are determined from the strength envelope used by each material in the initial stress analysis.

## 6.2 Elastic initial stresses {#sec-initial-stress-elastic}

Elastic initial stresses are calculated directly from the finite element stiffness and mass matrices. The elements with elastic stiffness are assembled in a linear elastic system, which is solved for the displacement field satisfying equilibrium. The stresses are then taken from this elastic response.

## 6.3 Field stress {#sec-initial-stress-field}

User specified Stress field with the effective stress components $\sigma{_{x,0}^{'}}, \sigma{_{y,0}^{'}}, \sigma{_{z,0}^{'}}, \tau{_{xy,0}^{'}}$ and additionally $\tau{_{yz,0}}, \tau{_{zx,0}}$ in 3D. These fields are then evaluated at the mesh nodes and used as a starting point for the stress field. From here the solver calculates stress fields that satisfy equilibrium, supports and yield conditions and uses auxillary elastic weights to correct stresses.

---

[Analysis contents](index.md)
