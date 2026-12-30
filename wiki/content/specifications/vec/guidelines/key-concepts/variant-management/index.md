---
title: "Variant Management"
type: specs
# Table of Content on the right side. Only useful for large pages.
toc: true
authors: ["becker"]
tags: ["Core", "Variant Management"]
categories: []
date: 2026-12-30
lastmod: 2026-12-30T09:00:00+01:00
draft: false
review: true

history:
  - date: 2026-12-30
    description: "Variance information for existing elements, configuration trees with multiple baseInclusions"
    ghIssue: "1274"

classes:
  - VariantConfiguration
  - VariantConfigurationSpecification
  - ConfigurationConstraint
  - ConfigurationConstraintSpecification
  - ConfigurableElement

menu:
  vec-guidelines:
    parent: key-concepts
    weight: 1200

# Prev/next pager order (if `docs_section_pager` enabled in `params.toml`)
weight: 1200
---

The conditions under which an element exists in a product variant are defined with {{< vec-class VariantConfiguration >}}s. A {{< vec-class ConfigurationConstraint >}} assigns a {{< vec-class VariantConfiguration >}} to the {{< vec-class ConfigurableElement >}}s it applies to. The basic concepts are described in {{< vec-diagram "key-concepts/variants" >}}. This guideline explains how variance information is added to existing elements without changing them, and how {{< vec-class VariantConfiguration >}}s are combined into configuration trees.

## Adding Variance Information to Existing Elements

{{< gh-review "1274" >}}

Variance information is not part of the element it applies to. The {{< vec-class ConfigurationConstraint >}} is contained in a {{< vec-class ConfigurationConstraintSpecification >}} of its own and references the elements as `ConstrainedElements`. The {{< vec-class ConfigurableElement >}} itself has no reference to its variance information. Existing elements can therefore be "annotated" with variance information, without changing the elements themselves.

This is particularly important if the element and its variance information are contained in different {{< vec-class DocumentVersion >}}s. References between {{< vec-class DocumentVersion >}}s are allowed within one VEC file (see [DocumentVersions as Building Blocks of the Information Exchange]({{< relref "../general-structure#documentversions-as-building-blocks-of-the-information-exchange" >}})). This has the following advantages:

- **The original document remains unchanged.** Adding or changing variance information only changes the {{< vec-class DocumentVersion >}} that contains the {{< vec-class ConfigurationConstraintSpecification >}}. The {{< vec-class DocumentVersion >}} of the constrained elements keeps its version and its `DigitalRepresentationIndex` (see [Change Tracking]({{< relref "../digital-change-tracking" >}})).
- **Variance information can be added later in the process.** When engineering artifacts are reused, they are often configured in the context of their usage and not in the context of their definition. The variance information can be added by a different process partner or system than the one that created the elements.
- **The same element can be configured differently in each usage.** For example, a system schematic can be used in several vehicles. Each vehicle adds its own variance information in a {{< vec-class DocumentVersion >}} of its own, while the schematic is reused unchanged.

In the following example, the first {{< vec-class DocumentVersion >}} contains a system schematic without any variance information. The second one adds the variance information for the usage of the schematic in a specific vehicle:

```xml
<DocumentVersion id="DocumentVersion_Schematic">
  <CompanyName>ACME</CompanyName>
  <DocumentNumber>SCHEMATIC-4711</DocumentNumber>
  <DocumentVersion>1</DocumentVersion>
  <Specification xsi:type="vec:ConnectionSpecification" id="ConnectionSpecification_1">
    <Identification>Schematic</Identification>
    <ComponentNode id="ComponentNode_RainSensor">
      <Identification>RainSensor</Identification>
    </ComponentNode>
  </Specification>
</DocumentVersion>
<DocumentVersion id="DocumentVersion_Variance">
  <CompanyName>ACME</CompanyName>
  <DocumentNumber>VEHICLE-A-VARIANCE</DocumentNumber>
  <DocumentVersion>3</DocumentVersion>
  <Specification xsi:type="vec:VariantConfigurationSpecification" id="VariantConfigurationSpecification_A">
    <Identification>VariantConfigurations</Identification>
    <VariantConfiguration id="VariantConfiguration_RainSensor">
      <Identification>RainSensor</Identification>
      <LogisticControlExpression>RAIN_LIGHT_SENSOR</LogisticControlExpression>
    </VariantConfiguration>
  </Specification>
  <Specification xsi:type="vec:ConfigurationConstraintSpecification" id="ConfigurationConstraintSpecification_A">
    <Identification>ConfigurationConstraints</Identification>
    <ConfigurationConstraint id="ConfigurationConstraint_RainSensor">
      <Identification>RainSensor</Identification>
      <ConfigInfo>VariantConfiguration_RainSensor</ConfigInfo>
      <ConstrainedElements>ComponentNode_RainSensor</ConstrainedElements>
    </ConfigurationConstraint>
  </Specification>
</DocumentVersion>
```

A reading system cannot conclude from the {{< vec-class DocumentVersion >}} of an element alone whether the element is subject to variance. It has to evaluate all {{< vec-class ConfigurationConstraint >}}s in the VEC that reference the element.

{{% callout note %}}
The {{< vec-class ConfigurationConstraintSpecification >}} is available from VEC 2.0.2. The former associations, with which a {{< vec-class ConfigurableElement >}} contains its {{< vec-class ConfigurationConstraint >}}s or directly references {{< vec-class VariantConfiguration >}}s and {{< vec-class ApplicationConstraint >}}s, are deprecated. With them, every change of the variance information is also a change of the element.
{{% /callout %}}

## Configuration Trees

{{< gh-review "1274" >}}

The configuration of a product is often managed in a configuration tree. A condition on a higher level (e.g. a vehicle or a sheet of a system schematic) applies to everything below it, without being repeated there. In the VEC, such a tree is represented as follows:

- Each node of the tree is a {{< vec-class VariantConfiguration >}}. It only contains the control information that is added on its own level (`LogisticControlExpression` or `LogisticControlString`).
- Each node references its parent node as `BaseInclusion`. A root node has no `BaseInclusion`.
- A {{< vec-class ConfigurationConstraint >}} references the node that applies directly to the constrained elements. The conditions of the higher levels are inherited via the `BaseInclusion`.

A {{< vec-class VariantConfiguration >}} shall not reference itself as `BaseInclusion`, neither directly nor indirectly.

### Nodes in Multiple Trees

A node can be part of multiple trees, especially in the management of a product line. In this case, the {{< vec-class VariantConfiguration >}} references its parent node in each of the trees as `BaseInclusion`.

{{% callout note %}}
Multiple `BaseInclusion`s are allowed from VEC 2.3.0. In earlier versions, a {{< vec-class VariantConfiguration >}} can reference only one `BaseInclusion`. If an element is part of multiple trees, the inherited conditions have to be consolidated by the writing system, e.g. into the `LogisticControlExpression` of a single {{< vec-class VariantConfiguration >}}. The information from which nodes the conditions originate is lost.
{{% /callout %}}

The trees should not be multiplied out into a single tree. The result would be logically equivalent, but it might have a completely different structure, and a receiving system could no longer restore the original trees.

### Evaluation

A {{< vec-class VariantConfiguration >}} is satisfied if both of the following conditions are met:

1. Its own control information is satisfied. If it has no control information of its own, only the second condition is relevant.
2. At least one of its `BaseInclusion`s is satisfied. If it has no `BaseInclusion`, only the first condition is relevant.

In other words, multiple `BaseInclusion`s are combined with a logical OR, and the result is combined with the own control information with a logical AND:

> own control information AND (`BaseInclusion` 1 OR `BaseInclusion` 2 OR …)

The `BaseInclusion`s are evaluated in the same way, up to the root nodes.

If the conditions of several nodes have to be satisfied at the same time (logical AND), multiple `BaseInclusion`s are not suitable. Such conditions are represented by a chain of `BaseInclusion`s or within the `LogisticControlExpression`.

## Example: Component on Multiple Schematic Sheets

{{< gh-review "1274" >}}

In a system schematic, the control information is often defined for a complete sheet and applies implicitly to all components on it. The [example]({{< relref "#figure-configuration-trees-with-a-shared-node" >}}) shows a charge pressure sensor that is displayed on two sheets: the diesel engine sheet of vehicle A and the petrol engine sheet of vehicle B. The sensor itself is only required for turbocharged engines.

{{< figure src="configuration-trees.svg" title="Configuration Trees with a Shared Node" numbered="true" lightbox="true" >}}

The sensor is a single {{< vec-class ComponentNode >}}, regardless of the number of sheets on which it is displayed. Its {{< vec-class VariantConfiguration >}} is part of both trees and references the nodes of both sheets as `BaseInclusion` (requires VEC 2.3.0 or later):

```xml
<Specification xsi:type="vec:VariantConfigurationSpecification" id="VariantConfigurationSpecification_1">
  <Identification>VariantConfigurations</Identification>
  <VariantConfiguration id="VariantConfiguration_VehicleA">
    <Identification>VehicleA</Identification>
    <LogisticControlExpression>VEHICLE_A</LogisticControlExpression>
  </VariantConfiguration>
  <VariantConfiguration id="VariantConfiguration_SheetDiesel">
    <Identification>SheetDieselEngine</Identification>
    <LogisticControlExpression>DIESEL</LogisticControlExpression>
    <BaseInclusion>VariantConfiguration_VehicleA</BaseInclusion>
  </VariantConfiguration>
  <VariantConfiguration id="VariantConfiguration_VehicleB">
    <Identification>VehicleB</Identification>
    <LogisticControlExpression>VEHICLE_B</LogisticControlExpression>
  </VariantConfiguration>
  <VariantConfiguration id="VariantConfiguration_SheetPetrol">
    <Identification>SheetPetrolEngine</Identification>
    <LogisticControlExpression>PETROL</LogisticControlExpression>
    <BaseInclusion>VariantConfiguration_VehicleB</BaseInclusion>
  </VariantConfiguration>
  <VariantConfiguration id="VariantConfiguration_Sensor">
    <Identification>ChargePressureSensor</Identification>
    <LogisticControlExpression>TURBO</LogisticControlExpression>
    <BaseInclusion>VariantConfiguration_SheetDiesel VariantConfiguration_SheetPetrol</BaseInclusion>
  </VariantConfiguration>
</Specification>
```

The {{< vec-class ConfigurationConstraint >}} assigns only the {{< vec-class VariantConfiguration >}} of the sensor to the {{< vec-class ComponentNode >}}. The conditions of the sheets and vehicles are inherited:

```xml
<Specification xsi:type="vec:ConfigurationConstraintSpecification" id="ConfigurationConstraintSpecification_1">
  <Identification>ConfigurationConstraints</Identification>
  <ConfigurationConstraint id="ConfigurationConstraint_Sensor">
    <Identification>ChargePressureSensor</Identification>
    <ConfigInfo>VariantConfiguration_Sensor</ConfigInfo>
    <ConstrainedElements>ComponentNode_Sensor</ConstrainedElements>
  </ConfigurationConstraint>
</Specification>
```

The sensor exists in a vehicle if the following condition is satisfied:

> `TURBO` AND ((`DIESEL` AND `VEHICLE_A`) OR (`PETROL` AND `VEHICLE_B`))
