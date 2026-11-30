---
label: "5 Seepage"
visibility: hidden
order: -4
---

# 5 Seepage

::: {#sec-seepage}
:::

This analysis performs seepage in accordance with the material properties and seepage boundary conditions. No a priori distinction is made between confined and unconfined seepage.

Seepage analysis has a single analysis parameter, apart from the common ones:

- **Time Settings.** This parameter determines whether a Steady State or Transient analysis is carried out.

**Note:** The boundary conditions for Seepage analysis may be applied with Flow BC features. Additionally, mechanical supports act as no flow boundaries per default, but may be set as seepage faces (see Features manual). However, it should be noted that all external boundaries are seepage faces by default and remain so unless another boundary condition is imposed.

## 5.1 Steady-state seepage {#sec-steady-seepage}

In a Steady State analysis parameters remain unchanged over time and the equilibrium pressure and flow for the specified hydraulic conditions will be calculated.

## 5.2 Transient seepage {#sec-transient-seepage}

A transient analysis requires the From parameter set to a valid Seepage modelstage i.e. a prior Steady State or Transient Seepage analysis. The Transient analysis has the following additional time settings:

- **Target time (time).** Time the analysis runs over.

- **Number of steps.** Amount of steps the time is discretized into.

- **Time step variation.** Constant uses equal time increments and is the default. Linear applies increments that increase linearly. For target time $T$, Number of steps $N$ and step number $i$ the current time increment may be calculated as: $t_i = T(i/N)$ for Constant and $t_i=T(i/N)^2$ for Linear.

---

[Analysis contents](index.md)
