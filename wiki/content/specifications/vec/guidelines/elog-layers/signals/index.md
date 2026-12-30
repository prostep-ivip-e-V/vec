---
title: "Signals"
#linktitle: Link in Sidemenu
type: specs
# Table of Content on the right side. Only useful for large pages.
toc: true
authors: ["becker"]
tags: ["Signals", "Variant Management"]
categories: []
date: 2026-12-30
lastmod: 2026-12-30T12:00:00+01:00
draft: false
review: true

history:
  - date: 2026-12-30
    description: "Validity of signal definitions"
    ghIssue: "1278"

classes:
  - Signal
  - SignalSpecification
  - ApplicationConstraint
  - ApplicationConstraintSpecification
  - ConfigurationConstraint
  - ConfigurationConstraintSpecification
  - ConfigurableElement
  - WireElementReference
  - Connection

menu:
  vec-guidelines:
    parent: elog-layers
    weight: 4000

# Prev/next pager order (if `docs_section_pager` enabled in `params.toml`)
weight: 4000
---

A {{< vec-class Signal >}} defines a physical signal that is transmitted in the vehicle electrical system, with its properties and recommendations for its implementation. It is independent of the individual elements that transmit it and can be used across the electrological layers, e.g. by the {{< vec-class Connection >}}s of the [System Schematic]({{< relref "../system-schematic" >}}) and the {{< vec-class WireElementReference >}}s of the [Wiring]({{< relref "../wiring" >}}). The basic concepts are described in {{< vec-diagram "connectivity/signal-specification" >}}.

## Validity of Signal Definitions

{{< gh-review "1278" >}}

A {{< vec-class SignalSpecification >}} defines the {{< vec-class Signal >}}s that are used in different projects (see [Master Data Definition]({{< relref "../../key-concepts/general-structure#master-data-definition" >}})). The definition of a {{< vec-class Signal >}} can change over time or differ between projects, e.g. if another insulation color or another conductor is recommended. The VEC has no versioning of individual attributes or associations. Instead, each definition is represented as follows:

- For each definition there is one {{< vec-class Signal >}}. All definitions of the same signal have the same `SignalName`, but different `Identification`s.
- An {{< vec-class ApplicationConstraint >}} defines the time period or the projects in which a definition has to be applied. It is assigned to the {{< vec-class Signal >}} with a {{< vec-class ConfigurationConstraint >}}, in the same way as a {{< vec-class VariantConfiguration >}} (see [Adding Variance Information to Existing Elements]({{< relref "../../key-concepts/variant-management#adding-variance-information-to-existing-elements" >}})).

Consequently, the `SignalName` alone is not sufficient to identify a {{< vec-class Signal >}}.

{{% callout note %}}
The {{< vec-class Signal >}} is a {{< vec-class ConfigurableElement >}} from VEC 2.3.0. In earlier versions, it is not allowed to assign a {{< vec-class ConfigurationConstraint >}} to a {{< vec-class Signal >}}.
{{% /callout %}}

### References to a Signal

An element that uses a signal (e.g. a {{< vec-class WireElementReference >}}) is designed against a specific signal definition. This definition is the one it references. A reading system shall not automatically switch the reference to another {{< vec-class Signal >}} with the same `SignalName`, even if the referenced {{< vec-class Signal >}} is no longer valid:

- **The reference documents a design decision.** If the signal definition becomes invalid, this does not change the fact that the element was designed against it. The element does not automatically become compatible with the new definition either. Automatic switching would destroy this information.
- **Switching to the new definition is a conscious design decision.** If a {{< vec-class Signal >}} becomes invalid, the elements that reference it might become invalid as well. Whether they are changed to the new definition has to be decided in the design process.
- **Validity depends on the context.** The data in a VEC can represent the past (for documentation), the present and the future. Whether a {{< vec-class Signal >}} is valid can therefore only be decided for a specific context, e.g. a point in time. The result for one context does not change the information for another one.

### Example: Change of the Recommended Insulation Color

The recommended insulation color of the signal _KL15_ changes from black to violet on July 1, 2027. The signal catalog contains one {{< vec-class Signal >}} for each definition:

```xml
<Specification xsi:type="vec:InsulationSpecification" id="InsulationSpecification_Black">
  <Identification>Insulation-Black</Identification>
  <BaseColor id="Color_Black">
    <Key>BK</Key>
    <ReferenceSystem>IEC 60757</ReferenceSystem>
  </BaseColor>
</Specification>
<Specification xsi:type="vec:InsulationSpecification" id="InsulationSpecification_Violet">
  <Identification>Insulation-Violet</Identification>
  <BaseColor id="Color_Violet">
    <Key>VT</Key>
    <ReferenceSystem>IEC 60757</ReferenceSystem>
  </BaseColor>
</Specification>
<Specification xsi:type="vec:SignalSpecification" id="SignalSpecification_1">
  <Identification>Signals</Identification>
  <Signal id="Signal_KL15_1">
    <Identification>KL15-1</Identification>
    <SignalName>KL15</SignalName>
    <RecommendedInsulationSpecification>InsulationSpecification_Black</RecommendedInsulationSpecification>
  </Signal>
  <Signal id="Signal_KL15_2">
    <Identification>KL15-2</Identification>
    <SignalName>KL15</SignalName>
    <RecommendedInsulationSpecification>InsulationSpecification_Violet</RecommendedInsulationSpecification>
  </Signal>
</Specification>
```

The {{< vec-class ApplicationConstraint >}}s define the two time periods, and the {{< vec-class ConfigurationConstraint >}}s assign them to the {{< vec-class Signal >}}s:

```xml
<Specification xsi:type="vec:ApplicationConstraintSpecification" id="ApplicationConstraintSpecification_1">
  <Identification>ApplicationConstraints</Identification>
  <ApplicationConstraint id="ApplicationConstraint_Until_2027_06">
    <Type>Allow</Type>
    <ToDate>2027-06-30T23:59:59</ToDate>
  </ApplicationConstraint>
  <ApplicationConstraint id="ApplicationConstraint_From_2027_07">
    <Type>Allow</Type>
    <FromDate>2027-07-01T00:00:00</FromDate>
  </ApplicationConstraint>
</Specification>
<Specification xsi:type="vec:ConfigurationConstraintSpecification" id="ConfigurationConstraintSpecification_Signals">
  <Identification>SignalValidity</Identification>
  <ConfigurationConstraint id="ConfigurationConstraint_KL15_1">
    <Identification>KL15-1</Identification>
    <ApplicationConstraint>ApplicationConstraint_Until_2027_06</ApplicationConstraint>
    <ConstrainedElements>Signal_KL15_1</ConstrainedElements>
  </ConfigurationConstraint>
  <ConfigurationConstraint id="ConfigurationConstraint_KL15_2">
    <Identification>KL15-2</Identification>
    <ApplicationConstraint>ApplicationConstraint_From_2027_07</ApplicationConstraint>
    <ConstrainedElements>Signal_KL15_2</ConstrainedElements>
  </ConfigurationConstraint>
</Specification>
```

A {{< vec-class WireElementReference >}} that was designed with the black insulation references `Signal_KL15_1`. This reference remains unchanged after July 1, 2027. If the wire is changed to the new color, the reference is changed to `Signal_KL15_2` as part of this design change.
