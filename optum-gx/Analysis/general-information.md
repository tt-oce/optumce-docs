---
label: "1 General Information"
visibility: hidden
order: 0
---

# 1 General Information

::: {#sec-general-information}
:::

Optum GX is an optimization based finite element program. It has a number of overall principles in common with other programs available on the market, but also differs fundamentally on a number of points. For example, all analysis types are formulated as optimization problems, which allow for the use of efficient solver methods. This approach allows calculation of limit loads, or bearing capacities, directly without having to perform a traditional step-by-step elastoplastic analysis. Meanwhile, the problem formulation handles elastoplastic analysis with full deformation histories, just as well as traditional methods. Moreover, it is possible to compute rigorous upper and lower bounds to the limit load, thus bracketing the exact solution to a usually rather narrow interval. Conversely, given a set of fixed loads, it is possible to compute upper and lower bounds to the exact strength reduction factor, i.e. the factor of safety by which the material strengths need to be reduced in order to cause collapse. Applying modern mixed element types even allows approaching the exact solution within a single run of analyses. Besides the unique features, Optum GX offers more traditional analyses including seepage and consolidation.

The scope of this manual is to outline all the analysis types in Optum GX and introduce their properties and their use. Further information can be found in the Theory and Material manuals, as well as in-depth use cases in the Examples manual.

## 1.1 Analysis overview {#sec-analysis-overview}

The available analysis types in Optum GX are:

- Mesh

- Seepage

- Initial Stress

- Load Multiplier

- Factor of Safety

- Deformation

- Load-Deformation

Initial stress and Deformation analysis include further subcategories including: Elasticity or field stresses and elasticity or Consolidation, respectively.

## 1.2 Model dimensions and idealisations {#sec-model-dimensions}

*\[To be written: Describe plane strain, axisymmetry and three-dimensional models, with their assumptions.\]*

## 1.3 Units and sign conventions {#sec-units}

*\[To be written: Define units and the signs of stresses, strains, displacements, pore pressures, loads and fluxes.\]*

---

[Analysis contents](index.md)
