---
label: "7 Structural"
visibility: hidden
order: -6
---

# 7 Structural

::: {#sec-structural}
:::

The structural category contains seven features:

- ![](/static/features/icons/plate.png){width="18"} **Plates.** This feature can be applied to lines in 2D and faces in 3D. Plates are assigned a material from the Plate category which defines its strength and stiffness properties. In addition, Plates may be either permeable or impermeable.

- ![](/static/features/icons/beam.png){width="18"} **Beams.** This feature can be applied to lines in 3D. This is a standard Euler-Bernoulli beam. Beams are assigned a material from the Beam category which defines it strength and stiffness properties. The Beams internal coordinate system can be assigned. Per default, it follows the local coordinate system of the line it is assigned to, but can optionally be rotated to redefine the strong axis.

- ![](/static/features/icons/shell.png){width="18"} **Geogrids.** This feature can be applied to lines in 2D and faces in 3D. This feature is used to model geogrids and similar types of reinforcement. Geogrids are also commonly used to model grouted anchors. Geogrids are assigned a material from the Geogrid category which defines it strength and stiffness properties. As Plates, Geogrids may be either permeable or impermeable.

- ![](/static/features/icons/pile.png){width="18"} **Pile Row.** This special element has partial interaction with its surrounding solids, by spring connections. The soil-pile strength and elastic zone can be specified. Refer to the Materials manual for further explanation.

- ![](/static/features/icons/nail.png){width="18"} **Nail Row.** This element is a special case of the Pile Row (see the Materials Manual for details).

- ![](/static/features/icons/shearjoint.png){width="18"} **Interface.** This feature can be applied to lines in 2D and faces in 3D. This feature is also known as a Shear Joint. The Interface feature may be assigned materials from the Solids category. It should be noted that interfaces associated with Plates and Geogrids are an intrinsic part of these features and do not need to be defined separately. As such, this feature, should only be used to model internal discontinuities in solids or interfaces between solid domains.

- ![](/static/features/icons/hinge.png){width="18"} **Hinge.** This feature can be applied shapes bounding Plates, i.e. points in 2D and lines in 3D. Upon application a mechanical hinge is created. The hinge can be assigned strength and stiffness using the Hinge material.

::: {#fig-structural}
:::

![](/static/features/structural-annotated.png){role="img" aria-labelledby="figure-caption-7-1"}

:::custom-caption {#figure-caption-7-1 style="margin-top:0.4rem"}
**Figure 7.1.** Structural features in a 2D model. A: Plate; B: Geogrid; C: Pile Row; D: Nail Row; E: Interface; F: Hinge.
:::

::: {#fig-annotated-structural-3d}
:::

![](/static/features/structural-3d-annotated.png){role="img" aria-labelledby="figure-caption-7-2"}

:::custom-caption {#figure-caption-7-2 style="margin-top:0.4rem"}
**Figure 7.2.** 3D model extruded from [figure 7.1](#fig-structural). The Nail Row and Pile Row features are copied with discrete spacings in the extrusion process. A: Plate; B: Geogrid; C: Pile Row; D: Nail Row; E: Interface; F: Hinge; G: Beam.
:::

## Notes

Structural features can be assigned various yield conditions for better representation of the desired material behaviour.

---

[Features contents](index.md)
