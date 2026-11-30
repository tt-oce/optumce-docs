---
label: "1 General Information"
visibility: hidden
order: 0
---

# 1 General Information

::: {#sec-general-information}
:::

Boundary conditions, loads and structural elements are located in the features tab on the right side of the program, along with various other features. To create a feature element the following options are available:

- Select the geometric shape in the model canvas and click on the feature you want to assign in the Features tab. Certain features like loads graphically assist you in determining what feature type is applicable, by being greyed out until a valid geometric shape is selected. This behaviour can be seen in [figure 1.1](#fig-features-tab), where surface loads are the only load type available for a selected line in 2D.

- A selection of features have built in drawing tools. Upon clicking these tools, a crosshair-style cursor will appear in the model canvas. The canvas can then be clicked to define the features bounds or alternatively coordinates can be entered.

- Right click on the model canvas and select the Add Feature option, as shown in [figure 1.1](#fig-features-tab). This will bring up a list of available feature categories, which each contain features that are either available for assignment on a selected shape, available for drawing or always available in the case of Standard Fixities.

- All features are available for assignment and modification through the Python Application Programming Interface. The API documentation is available on the Optum CE DOCS [Website](https://docs.optumce.com/optum-gx/python/).

::: {#fig-features-tab}
:::

![](/static/features/features-tab.png){role="img" aria-labelledby="figure-caption-1-1"}

:::custom-caption {#figure-caption-1-1 style="margin-top:0.4rem"}
**Figure 1.1.** Features tab in Optum GX, along with feature assignment options.
:::

A number of features can be applied to the same geometric shapes, but are mutually exclusive. This means a new feature assignment may replace an existing feature or alternatively they coexist. To see the full list of exclusivity, feature requirements and shapes eligible for assignment refer to [table 10.1](feature-overview.md#tab-feature-assignment).\
The features are organized in eight categories: Flow BC, Consolidation BC, Support, Loads, Anchors, Structural, Mesh, and Other. In the following, the features in each of these categories are documented.

---

[Features contents](index.md)
