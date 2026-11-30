---
label: "5 Loads"
visibility: hidden
order: -4
---

# 5 Loads

::: {#sec-loads}
:::

The Loads category contains a total of six different features that can be divided into two categories: Fixed loads and Multiplier loads. Fixed loads appear in green and remain at their specified value. Multiplier loads appear in red and are, depending on the type of analysis, magnified to reach a certain value, for example the limit load in Load Multiplier (see Analysis manual). Within each category, six different types of loads are available:

- ![](/static/features/icons/point-load-green.png){width="18"} ![](/static/features/icons/point-load-red.png){width="18"} **Point (*Force*).** These loads can be applied to points in 3D that bound a structural feature (see [section 7](structural.md#sec-structural)).

- ![](/static/features/icons/fixeddistributedload.png){width="18"} ![](/static/features/icons/multiplierdistributedload.png){width="18"} **Line (*Force per length*).** These loads can be applied to structural feature shapes, respectively lines in 3D and points in 2D.

- ![](/static/features/icons/fixeddistributedload.png){width="18"} ![](/static/features/icons/multiplierdistributedload.png){width="18"} **Surface (*Force per area*).** These loads can be applied to faces in 3D and lines in 2D.

- ![](/static/features/icons/fixedbodyload.png){width="18"} ![](/static/features/icons/multiplierbodyload.png){width="18"} **Body. (*Force per volume*).** These loads can be applied to solids and Plates in 3D and faces and Plates in 2D.

- ![](/static/features/icons/line-moment-green.png){width="18"} ![](/static/features/icons/line-moment-red.png){width="18"} **Line Moment. (*Moment per length*).** These loads can be assigned to shapes bounding structural features i.e. points in 2D and lines in 3D.

- ![](/static/features/icons/six-dof-load-green.png){width="18"} ![](/static/features/icons/six-dof-load-red.png){width="18"} **6-DOF.** This feature can be applied to Plates and Geogrids in 3D. Values can be specified on the three force resultants and three moment resultants acting on the selected structural face.

::: {#fig-loads}
:::

![](/static/features/loads-annotated.png){role="img" aria-labelledby="figure-caption-5-1"}

:::custom-caption {#figure-caption-5-1 style="margin-top:0.4rem"}
**Figure 5.1.** Load features on a plane strain model. A: Line Load; B: Surface Load; C: Body Load; D: Line Moment. Fixed loads are green and Multiplier loads are red.
:::

::: {#fig-annotated-loads-3d}
:::

![](/static/features/loads-3d-annotated.png){role="img" aria-labelledby="figure-caption-5-2"}

:::custom-caption {#figure-caption-5-2 style="margin-top:0.4rem"}
**Figure 5.2.** Load features on a three dimensional model revolved from [figure 5.1](#fig-loads), with additional 3D features. A: Line Load; B: Surface Load; C: Body Load; D: Line Moment; E: Point Load; F: 6-DOF Load. Fixed loads are green and Multiplier loads are red.
:::

## Notes

The coordinate system of loads can be defined from local, global or user-defined coordinate systems. The orientation of the load can be selected within the given coordinate system.

Besides their magnitude and orientation, all loads are characterized by a Load Type and a Load Category. The precise settings determine the partial factors used in the Design Approaches, as seen in [figure 5.3](#fig-designapproaches).

The unit weight (specified as part of the material properties) always acts downwards (opposite the y-axis in 2D and z-axis in 3D). As such, any Body forces applied are in addition to the downwards body force due to unit weight.

::: {#fig-designapproaches}
:::

![](/static/features/designapproaches.png){role="img" aria-labelledby="figure-caption-5-3"}

:::custom-caption {#figure-caption-5-3 style="margin-top:0.4rem"}
**Figure 5.3.** Load Type and Category and Design Approaches table available under Project settings. The set of partial factors applied depends on the Design Approach selected.
:::

---

[Features contents](index.md)
