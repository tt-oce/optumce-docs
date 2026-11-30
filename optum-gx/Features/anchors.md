---
label: "6 Anchors"
visibility: hidden
order: -5
---

# 6 Anchors

::: {#sec-anchors}
:::

The Anchors category contains three features:

- ![](/static/features/icons/connector.png){width="18"} **Connector.** This feature can be applied to two points in space. It is a truss element connecting two of the following features: Plate, Geogrid, Beam, Nail Row, Pile Row, Plate BC or PointBC. Upon successful assignment to a point on one of the aforementioned features the Connector point becomes yellow. Connector do not interact with the solids, i.e. they can be thought of as existing in a layer outside the layer in which the solid domains exist. Connectors need to be assigned a material from the Connectors category. This defines the strength and stiffness of the element.

- ![](/static/features/icons/fixedendanchor.png){width="18"} **Fixed End Anchor.** This feature can be applied to points on Plates, Geogrids, Beams, Pile Rows or Nail Rows. Upon successful assignment to a point on one of the aforementioned features the Anchor point becomes yellow. Fixed End Anchors are equivalent to a Connector with simple support at one end. Therefore this feature requires specification of an equivalent length and inclination angle. In 3D the inclination is specified as a direction vector.

- ![](/static/features/icons/prestress.png){width="18"} **Prestress** This feature can be applied to shapes with a Connector or a Fixed End Anchor assigned. This feature applies a prescribed prestress. Prestress is only available for Deformation or Load-Deformation analysis.

::: {#fig-anchor}
:::

![](/static/features/anchor-annotated.png){role="img" aria-labelledby="figure-caption-6-1"}

:::custom-caption {#figure-caption-6-1 style="margin-top:0.4rem"}
**Figure 6.1.** Anchor features on a plane strain model. A: Connector; B: Fixed End Anchor; C: Prestress on Connector.
:::

::: {#fig-anchor-3d}
:::

![](/static/features/anchor-3d-annotated.png){role="img" aria-labelledby="figure-caption-6-2"}

:::custom-caption {#figure-caption-6-2 style="margin-top:0.4rem"}
**Figure 6.2.** 3D model extruded from [figure 6.1](#fig-anchor). The extruded anchors are extruded with discrete spacings. A: Connector; B: Fixed End Anchor. C: Prestress on Connector.
:::

## Notes

The 2D out of plane spacing can be assigned, which determines the effective strength and stiffness in 2D analysis and the physical spacing of extrusions to 3D. The 2D to 3D property, Repetition Spacing, displays this spacing.

---

[Features contents](index.md)
