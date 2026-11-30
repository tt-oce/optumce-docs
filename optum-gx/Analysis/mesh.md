---
label: "4 Mesh"
visibility: hidden
order: -3
---

# 4 Mesh

::: {#sec-mesh}
:::

This analysis type is atypical in that it involves no physics but only generates a mesh based on modelstage geometry. The only analysis parameter is the common Mesh Option described in [section 3.2](analysis-settings.md#sec-adaptivity).\
The mesh will be affected by the possible presence of Mesh Sizes and Mesh Fans as specified via the relevant Features tools (see the Features Manual and the Examples Manual). Mesh analysis has only commonr analysis parameters.

**Note:** All analyses involve the automatic generation of a mesh. As such the Mesh analysis type is meant primarily to gauge the eventual mesh that would be used in an analysis with the same mesh settings. Furthermore, the material parameters are mapped in the generated mesh and their variation may be viewed from Mesh results. Running a mesh analysis is the simplest way to inspect parameters and their mapping.

---

[Analysis contents](index.md)
