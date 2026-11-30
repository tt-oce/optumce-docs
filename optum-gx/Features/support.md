---
label: "4 Support"
visibility: hidden
order: -3
---

# 4 Support

::: {#sec-support}
:::

The mechanical support features allow fixation of displacements. The support category contains seven features:

- ![](/static/features/icons/fullyfixed.png){width="18"} **Full.** This feature can be applied to lines in 2D and faces in 3D. The displacements in all directions along the shape are constrained.

- ![](/static/features/icons/normalfixed.png){width="18"} **Normal.** This feature can be applied to lines in 2D and faces in 3D. The displacements normal to the shape are constrained.

- ![](/static/features/icons/tangentialfixed.png){width="18"} **Tangential.** This feature can be applied to lines in 2D and faces in 3D. The displacements in the shapes definition plane are constrained.

- ![](/static/features/icons/standardfixities.png){width="18"} **Standard Fixities.** This feature applies supports to shapes that define the domain boundary on lines in 2D and faces in 3D. This means Normal supports on vertical shapes and Full supports on horizontal shapes.

- ![](/static/features/icons/platebc.png){width="18"} **Plate BC.** This feature can be applied to features in the plate family (Plates, Geogrids, Pile Rows, Nail Rows or Connectors in 2D and Plates and Geogrids in 3D). This feature can be applied to geometry that is bounding a member of the plate family i.e. points in 2D and lines in and 3D. Plate BC has three degrees of freedom in 2D (two displacements and a rotation) and four degrees of freedom in 3D (three displacements and a rotation). Any or all of the degrees of freedom can be constrained. The constrained directions can be defined from user-defined coordinate systems, but the feature applies the global coordinate system per default.

- ![](/static/features/icons/pointbc.png){width="18"} **Point BC.** This feature can be applied in 3D to Beams, Nail Rows, Pile Rows, Geogrids, Plates or Connectors. This features applies to points bounding a shape with the aforementioned features assigned to it. Point BC has six degrees of freedom (three displacements and 3 rotations). Any or all of the degrees of freedom can be constrained. The constrained directions can be defined from user-defined coordinate systems, but the feature applies the global coordinate system per default.

- ![](/static/features/icons/reaction-relaxation.png){width="18"} **Reaction relaxation.** This feature can be applied to shapes with the Full, Normal or Tangential support features assigned. This specifies a relaxation factor between 0 and 1 that is multiplied with the reaction in question. This means a factor of 1 corresponds to a fixed support and a factor of 0 corresponds to a free support.

::: {#fig-support}
:::

![](/static/features/support-annotated.png){role="img" aria-labelledby="figure-caption-4-1"}

:::custom-caption {#figure-caption-4-1 style="margin-top:0.4rem"}
**Figure 4.1.** Support features on a plane strain model. Full supports are the combination of normal and tangential supports. A: Full; B: Normal; C: Plate BC; D: Reaction relaxation.
:::

::: {#fig-annotated-support-3d}
:::

![](/static/features/support-3d-annotated.png){role="img" aria-labelledby="figure-caption-4-2"}

:::custom-caption {#figure-caption-4-2 style="margin-top:0.4rem"}
**Figure 4.2.** Support features on a three dimensional model extruded from [figure 4.1](#fig-support). A: Full; B: Normal; C: Plate BC; D: Reaction relaxation; E: Point BC.
:::

## Notes

In addition to free or fixed support constraints, a prescribed displacement or rotation value can be assigned.

Full, Normal and Tangential supports also act as no-flow boundaries per default, but the Flow BC property may be updated to allow seepage.

---

[Features contents](index.md)
