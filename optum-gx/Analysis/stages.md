---
label: "2 Stages and Initial Conditions"
visibility: hidden
order: -1
---

# 2 Stages and Initial Conditions

::: {#sec-stages}
:::

## 2.1 Modelstages and calculation stages {#sec-stage-types}

Optum GX has models and stages that are identical for the most part, but differ in a number of key areas described in the following. Models and stages may be viewed as children of a common *modelstage*, which will henceforth refer to models and stages as a whole. Models can be created independently, while stages can only be created from a parent model. Standalone models own all the information needed to run analyses: Geometry, Features and Analysis settings. Models with stages handle only the Geometry and Features. The individual stages control the activation of features and the analysis settings.

::: {#fig-analysis}
:::

![](/static/analysis/analysis.png){role="img" aria-labelledby="figure-caption-2-1"}

:::custom-caption {#figure-caption-2-1 style="margin-top:0.4rem"}
**Figure 2.1.** The analysis window with staged construction.
:::

To run an analysis, a modelstage must be created or selected. The analysis type can be selected using the drop-down on the Analysis tab, as seen in [figure 2.1](#fig-analysis). A new model will default to the Mesh analysis type, whereas the first stage will default to Initial Stress and subsequent stages will be Deformation per default. The model and stage names are shown in the Analysis tab and they may be modified as desired. The analysis status, also known as the run flag, is shown beside the model or stage name. The possible statuses, along with their icons, are described below:

- ![](/static/analysis/analysis-disabled.png){width="18"} **Disabled.** The modelstage is marked as disabled and its analysis will be skipped.

- ![](/static/analysis/analysis-none.png){width="18"} **Run.** The modelstage will be analysed on next initiation of Run Analysis. When multiple analyses are marked for Run they will be calculated sequentially from top to bottom.

- ![](/static/analysis/analysis-started.png){width="18"} **Running.** This status indicates that calculation has started for the given analysis and it is currently in progress. The status is only shown for one stage at a time, following an initiation of Run Analysis.

- ![](/static/analysis/analysis-error.png){width="18"} **Error.** Erroneous analyses will show this status and the error message(s) will be shown in the log (see [section 2.4](#sec-analysis-progress-log)).

- ![](/static/analysis/analysis-done.png){width="18"} **Ok.** Successful analyses with current results will show this status.

- ![](/static/analysis/analysis-halfdone.png){width="18"} **Aborted.** When an analysis is aborted while it is in progress, this status will be shown.

- ![](/static/analysis/analysis-down.png){width="18"} **Model with stages.** A model with stages is not calculated itself, only its child stages. Therefore it displays this icon to signify it only contributes to its children’s analyses.

Previously calculated modelstages with results, will be marked with Run when they are altered in a way that impacts the analysis. They retain their previous results until recalculation, but result view will display: Results are not current.

## 2.2 Stage sequence and From linkage {#sec-from-stage}

Staged construction can be set up in one of the two following ways: Stages or linked models. Stages are intrinsically connected as they share the same parent model, thereby they share the same geometry and features. This approach reduces the risk of geometric inconsistencies between linked analyses, but can for the same reason constrain alterations.\
On the other hand, linking models provides full freedom to alter models independently, which also means every geometry update will have to be manually edited for each linked model. The manual edits can easily be overcome using the [Python API](https://docs.optumce.com/optum-gx/python/).

Stages mutual linkage may be altered using the From parameter. Per default a new stage will have its From set to the currently selected stage or parent model.\
Models similarly have the option to be linked with the From parameter, but they default to no linkage. Models may only be linked to other standalone models i.e. models with stages are ineligible in terms of model linkage.

## 2.3 Initial stresses and pore pressures {#sec-initial-conditions}

Initial mechanical and hydraulic conditions will be determined through automatic Initial Stress or Seepage analysis when necessary. Alternatively, the first modelstage in staged construction can explicitly be set to the aforementioned analysis types, in order to calculate the initial conditions. The subsequent modelstage will hereby inherit the initial conditions directly. The latter approach can in most cases reduce the number of necessary automatic initial condition analyses.

## 2.4 Analysis Progress log {#sec-analysis-progress-log}

Initiating Run Analysis will open the Analysis Progress window on the Run log tab. Here, the modelstage currently being calculated will output general information in a header, as seen in [figure 2.2](#fig-runlog). The header includes:

- **STARTED.** The start date and time of the Analysis.

- **UNIT.** The units system the modelstage sent to calculation uses (SI/US).

- **MODEL.** Name of the model sent to calculation. Models with stages will display the parent model name when its child stages are calculated.

- **STAGE.** Name of the stage sent to calculation.

- **FROM.** The target element count to 10000 in 2D analyses and 20000 in axisymmetri and 3D.

- **MODEL TYPE.** The modeltype of the calculated modelstage (Plane Strain/Axisymmetry/Three Dimensional).

- **ANALYSIS TYPE.** The selected analysis of the modelstage sent for calculation, from the options outlined in [section 1.1](general-information.md#sec-analysis-overview).

- **ELEMENT TYPE.** The finite element family used for analysis.

The time, or time scope, is additionally shown for eligible analysis types.

::: {#fig-runlog}
:::

![](/static/analysis/runlog.png){role="img" aria-labelledby="figure-caption-2-2"}

:::custom-caption {#figure-caption-2-2 style="margin-top:0.4rem"}
**Figure 2.2.** The Analysis Progress window with the Run log tab shown for a Factor of Safety analysis.
:::

Following the header, analysis specific information is output at every solver step. Automatic initial conditions may be output ahead of the desired analysis, as outlined in [section 2.3](#sec-initial-conditions). Finally, the primary results are output in the Run log.

The Project log tab contains the cumulative run log output in the project. The messages tab contain warnings and errors emitted during analysis. The solver tab shows the full output of the optimization solver. The latter is mainly for advanced users and debugging purposes.

---

[Analysis contents](index.md)
