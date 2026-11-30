---
label: "8 Mesh"
visibility: hidden
order: -7
---

# 8 Mesh

::: {#sec-mesh}
:::

The Mesh category contains two features:

- ![](/static/features/icons/meshfan.png){width="18"} **Mesh Fan.** This feature can be applied to Points to create a ‘fan’ of elements around it (see [figure 8.2](#fig-mesh)). This feature is particularly useful for points where singularities of one or another kind are present.

- ![](/static/features/icons/meshsize.png){width="18"} **Mesh Size.** This features can be applied to points, lines, surfaces and solids to specify a characteristic element size. An example of application to a line is shown in [figure 8.1](#fig-mesh-features).

::: {#fig-mesh-features}
:::

![](/static/features/mesh-features-annotated.png){role="img" aria-labelledby="figure-caption-8-1"}

:::custom-caption {#figure-caption-8-1 style="margin-top:0.4rem"}
**Figure 8.1.** Mesh features assigned to model geometry. A: Mesh Fan; B: Mesh Size on line.
:::

::: {#fig-mesh}
:::

![](/static/features/mesh-annotated.png){role="img" aria-labelledby="figure-caption-8-2"}

:::custom-caption {#figure-caption-8-2 style="margin-top:0.4rem"}
**Figure 8.2.** Resulting mesh with feature assignments from [figure 8.1](#fig-mesh-features). A: Mesh Fan with angle of 10 degrees; B: Mesh Size of 0.05 m on the line.
:::

## Notes

In most cases, the use of mesh adaptivity will automatically place the elements in an optimal way and there should generally be little need for manual specification of mesh sizes. However, in some cases a manual refinement and/or specification of Mesh Fans may be useful, especially for thin solid domains or around singularities.

---

[Features contents](index.md)
