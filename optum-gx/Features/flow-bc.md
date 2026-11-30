---
label: "2 Flow BC"
visibility: hidden
order: -1
---

# 2 Flow BC

::: {#sec-flow-bc}
:::

All flow boundary condition features can be assigned to edges in 2D models and faces in 3D models. Flow BCs are only relevant to seepage analyses, but an automatic seepage analysis will generally be carried out before mechanical analysis types with active Flow BCs (see the Analysis manual).\
The Flow BC feature category contains six features:

- ![](/static/features/icons/watertable.png){width="18"} **Water Table.** This feature defines zero pressure on its assigned shape.\
  Assigning a water material to a solid will automatically create a water table feature at the solids top boundary.

- ![](/static/features/icons/noflow.png){width="18"} **No-Flow.** When applied this feature will act as an impermeable barrier.

- ![](/static/features/icons/fixedhead.png){width="18"} **Fixed Head.** This feature has the head property, *h*, which defines the hydraulic head in distance above the global abscissa. The default head value is the largest vertical coordinate of the shape the feature is assigned to. When selected in the model canvas, this feature will show a visual representation of its current head level.

- ![](/static/features/icons/fixedpressure.png){width="18"} **Fixed Pressure.** This is the pressure equivalent of Fixed Head.

- ![](/static/features/icons/infiltration.png){width="18"} **Infiltration.** This feature is represented as connected blue arrows pointing in the flow direction and additionally a blue hatching in 3D. The infiltration feature functions as a prescribed flow boundary condition. Infiltration has the flow velocity property, *q*, which defines infiltration as positive and evaporation as negative.\
  For transient seepage analysis the option to limit ponding is available. This is a pressure-based limit that defines a maximum allowable water depth on the features boundary. If the pressure corresponding to this maximum depth is exceeded in a node on the infiltration boundary, the nodes flow will be set to zero in the following transient step. If the pressure in the node comes back within the limit, the requested flow is applied in the following step. The total requested and applied infiltration velocities can be seen in the Analysis Progress Run log.

- ![](/static/features/icons/flow.png){width="18"} **Seepage.** Explicitly define what shapes are permeable i.e. allowing flow. The seepage feature also imposes zero pressure along the shape it is assigned to.

::: {#fig-flowbc-2d}
:::

![](/static/features/flowbc-2d-annotated.png){role="img" aria-labelledby="figure-caption-2-1"}

:::custom-caption {#figure-caption-2-1 style="margin-top:0.4rem"}
**Figure 2.1.** Flow boundary conditions on a plane strain model. A: Water Table; B: No Flow; C: Fixed Head; D: Fixed Pressure; E: Infiltration; F: Seepage.
:::

::: {#fig-flowbc-3d}
:::

![](/static/features/flowbc-3d-annotated.png){role="img" aria-labelledby="figure-caption-2-2"}

:::custom-caption {#figure-caption-2-2 style="margin-top:0.4rem"}
**Figure 2.2.** Flow boundary conditions on a three dimensional model. A: Water Table; B: No Flow; C: Fixed Head; D: Fixed Pressure; E: Infiltration; F: Seepage.
:::

## Notes

Flow BCs are mutually exclusive, hence only one may be assigned per geometric shape.

All mechanical supports (see [section 4](support.md#sec-support)) act as either No Flow or Seepage boundaries. Assigning No Flow or Seepage features to shapes with existing mechanical supports is therefore redundant, but harmless.

External boundaries for which no Flow BCs have been assigned are internally set to be seepage faces. Flow BCs apply only with respect to the seepage pressures, $p_s$. To also impose conditions with respect to the excess pressures, see [section 3](consolidation-bc.md#sec-consolidation-bc).

---

[Features contents](index.md)
