---
title: "Bus Termination"
#linktitle: Link in Sidemenu
type: specs
toc: true
authors: ["becker"]
tags: []
categories: []
date: 2026-12-09
lastmod: 2026-12-09
draft: false
review: true

classes:
  - EEComponentSpecification
  - EEComponentRole
  - HousingComponent
  - PinComponent
  - ConnectionSpecification
  - ComponentNode
  - ComponentPort
  - Connection
  - ConnectionEnd
  - PartUsage
  - PartUsageSpecification
  - PartStructureSpecification
  - NumericalValueProperty
  - ConductorSpecification
  - InternalComponentConnection
  - ConfigurableElement
  - PinComponentBehavior
  - ReusageSpecification
  - PartOccurrence

history:
  - date: 2026-12-09
    description: "Bus termination resistor of an E/E component with the VEC 2.2 internal connectivity, XML example"
    ghIssue: "727"

links:
  - icon_pack: fas
    icon: file-code
    name: ee-component-bus-termination.vec
    url: 'ecad-wiki-guideline-ee-component-bus-termination.vec'

menu:
  vec-guidelines:
    parent: ee-components
    weight: 10150

# Prev/next pager order (if `docs_section_pager` enabled in `params.toml`)
weight: 10150
---
{{< gh-review "727" >}}

{{% callout note %}}
This guideline applies to VEC 2.2 and later. It applies the concept of [Internal Connectivity]({{< relref "../internal-connectivity" >}}); read that guideline first.
{{% /callout %}}

Bus systems such as CAN are terminated at their ends with a resistor between the bus lines (e.g. 120 Ω between _CAN-High_ and _CAN-Low_). This termination resistor is usually integrated in an E/E component (e.g. an ECU). For the analysis and simulation of a bus system, the existence and the value of the termination are needed.

In the VEC the termination resistor is an **internal subcomponent** of the E/E component, in the same way as an integrated fuse or relay. It is described with the means of the [internal connectivity]({{< relref "../internal-connectivity" >}}) concept:

| Layer | Element | In the example |
|---|---|---|
| Logical (master data) | child {{< vec-class ComponentNode >}} of the E/E component's {{< vec-class ComponentNode >}}, with two {{< vec-class ComponentPort >}}s | _R1_ with ports _A.1_ and _A.2_ |
| Logical (master data) | one {{< vec-class Connection >}} per bus line, from the port of the E/E component to the port of the resistor | _CAN-H-TERM_ (_A.1_ – _R1.A.1_), _CAN-L-TERM_ (_A.2_ – _R1.A.2_) |
| Physical (master data) | {{< vec-class PartUsage >}} with an {{< vec-class EEComponentRole >}} that references the child {{< vec-class ComponentNode >}} | _R1_ |
| Physical (master data) | {{< vec-class EEComponentSpecification >}} of the resistor with the resistance | _EECS-R1_, 120 Ω |

The terminated bus lines remain ordinary pins of the E/E component; nothing is added to the {{< vec-class PinComponent >}}s or to their {{< vec-class PinComponentBehavior >}}.

{{% callout warning %}}
Do **not** model the termination as a {{< vec-class Connection >}} (or deprecated {{< vec-class InternalComponentConnection >}}) between the two bus pins that is realized by a conductor with a `resistance` ({{< vec-class ConductorSpecification >}}). A {{< vec-class Connection >}} means that the connected ports have the same potential, which is exactly what a termination resistor does not do. Resistors, capacitors, diodes etc. are components of their own and are modelled as such.
{{% /callout %}}

## Example

The example is an ECU _ECU-CAN_ with one connector _A_ and the pins _1_ (_CAN-High_) and _2_ (_CAN-Low_). Between the two pins a termination resistor _R1_ with 120 Ω is integrated. The ECU is used as _A100_ in a system schematic and in a harness.

{{< figure src="bus-termination.svg" lightbox="true" title="E/E Component with Bus Termination Resistor" numbered="true" >}}

The figure shows the internal connectivity of the example: the bus lines _CAN-High_ and _CAN-Low_ (dashed) end at the pins _A.1_ and _A.2_ of the ECU. Inside the ECU, the connections _CAN-H-TERM_ and _CAN-L-TERM_ connect these pins with the {{< vec-class ComponentPort >}}s _A.1_ and _A.2_ of the resistor _R1_.

{{% callout note %}}
The complete example is available for download as a VEC file at the bottom of this page, see [Additional Resources]({{< relref "#additional-resources" >}}).
{{% /callout %}}

### Logical Layer

The {{< vec-class ConnectionSpecification >}} in the part master document of the ECU contains the {{< vec-class ComponentNode >}} of the ECU with the resistor _R1_ as `ChildNode`. The two {{< vec-class Connection >}}s connect the internal side of the ECU's ports (`IsExternalEnd = false`) with the ports of the resistor (`IsExternalEnd = true`).

```xml
    <Specification xsi:type="vec:ConnectionSpecification" id="ConnectionSpecification_00003">
      <Identification>SCHEMATIC</Identification>
      <ComponentNode id="ComponentNode_00004">
        <Identification>ECU-CAN</Identification>
        <ChildNode id="ComponentNode_00005">
          <Identification>R1</Identification>
          <ComponentConnector id="ComponentConnector_00006">
            <Identification>A</Identification>
            <ComponentPort id="ComponentPort_00007">
              <Identification>1</Identification>
            </ComponentPort>
            <ComponentPort id="ComponentPort_00008">
              <Identification>2</Identification>
            </ComponentPort>
          </ComponentConnector>
        </ChildNode>
        <ComponentConnector id="ComponentConnector_00009">
          <Identification>A</Identification>
          <ComponentPort id="ComponentPort_00010">
            <Identification>1</Identification>
            <Description xsi:type="vec:LocalizedString" id="LocalizedString_00011">
              <LanguageCode>En</LanguageCode>
              <Value>CAN-High</Value>
            </Description>
          </ComponentPort>
          <ComponentPort id="ComponentPort_00012">
            <Identification>2</Identification>
            <Description xsi:type="vec:LocalizedString" id="LocalizedString_00013">
              <LanguageCode>En</LanguageCode>
              <Value>CAN-Low</Value>
            </Description>
          </ComponentPort>
        </ComponentConnector>
      </ComponentNode>
      <Connection id="Connection_00014">
        <Identification>CAN-H-TERM</Identification>
        <ConnectionEnd id="ConnectionEnd_00015">
          <Identification>ECU-CAN.A.1</Identification>
          <IsExternalEnd>false</IsExternalEnd>
          <ConnectedComponentPort>ComponentPort_00010</ConnectedComponentPort>
        </ConnectionEnd>
        <ConnectionEnd id="ConnectionEnd_00016">
          <Identification>R1.A.1</Identification>
          <IsExternalEnd>true</IsExternalEnd>
          <ConnectedComponentPort>ComponentPort_00007</ConnectedComponentPort>
        </ConnectionEnd>
      </Connection>
      <Connection id="Connection_00017">
        <Identification>CAN-L-TERM</Identification>
        ...
      </Connection>
    </Specification>
```

### Physical Layer

The {{< vec-class EEComponentSpecification >}} of the ECU describes the outer interface and references the logical layer as described in [Internal Connectivity]({{< relref "../internal-connectivity#physical-layer" >}}). The resistor is a {{< vec-class PartUsage >}} in the bill of material of the ECU. Its {{< vec-class EEComponentRole >}} references the child node _R1_ (traceability to the logical layer) and the {{< vec-class EEComponentSpecification >}} that holds the technical properties of the resistor.

```xml
    <Specification xsi:type="vec:PartStructureSpecification" id="PartStructureSpecification_00032">
      <Identification>STRUCTURE</Identification>
      <DescribedPart>PartVersion_00057</DescribedPart>
      <InBillOfMaterial>PartUsage_00034</InBillOfMaterial>
    </Specification>
    <Specification xsi:type="vec:PartUsageSpecification" id="PartUsageSpecification_00033">
      <Identification>VIRTUAL COMPONENTS</Identification>
      <PartUsage id="PartUsage_00034">
        <Identification>R1</Identification>
        <Role xsi:type="vec:EEComponentRole" id="EEComponentRole_00035">
          <Identification>R1</Identification>
          <EEComponentSpecification>EEComponentSpecification_00029</EEComponentSpecification>
          <ComponentNode>ComponentNode_00005</ComponentNode>
        </Role>
        <PrimaryPartUsageType>EEComponent</PrimaryPartUsageType>
        <PartOrUsageRelatedSpecification>EEComponentSpecification_00029</PartOrUsageRelatedSpecification>
      </PartUsage>
    </Specification>
```

#### Resistance

{{% callout note %}}
VEC 2.2 has no specification class for resistors. A `ResistorSpecification` with a resistance attribute is planned ([#1237](https://github.com/prostep-ivip-e-V/vec/issues/1237)); this section will be updated then.
{{% /callout %}}

Until then, the resistor is described by a plain {{< vec-class EEComponentSpecification >}}, and the resistance is given as a [custom property]({{< relref "../../key-concepts/custom-properties" >}}): a {{< vec-class NumericalValueProperty >}} with `PropertyType = Resistance` and a value in Ohm.

```xml
    <Specification xsi:type="vec:EEComponentSpecification" id="EEComponentSpecification_00029">
      <CustomProperty xsi:type="vec:NumericalValueProperty" id="NumericalValueProperty_00030">
        <PropertyType>Resistance</PropertyType>
        <Value id="NumericalValue_00031">
          <UnitComponent>SIUnit_00058</UnitComponent>
          <ValueComponent>120.0</ValueComponent>
        </Value>
      </CustomProperty>
      <Identification>EECS-R1</Identification>
    </Specification>
    ...
  <Unit xsi:type="vec:SIUnit" id="SIUnit_00058">
    <SiUnitName>Ohm</SiUnitName>
  </Unit>
```

### Usage

The ECU is used like any other E/E component with internal connectivity (see [Internal Connectivity – Usage]({{< relref "../internal-connectivity#usage" >}})): on the logical layer by a {{< vec-class ComponentNode >}} in the system schematic with a {{< vec-class ReusageSpecification >}} to the master data, on the physical layer by a {{< vec-class PartOccurrence >}} with an {{< vec-class EEComponentRole >}}. Nothing is specific to the termination: the usage does not need to repeat the internal structure, the termination resistor is known from the master data via the traceability links. The complete usage is contained in the example file.

## Variant-Dependent Termination

Whether an E/E component terminates a bus may depend on the variant, e.g. if the same ECU is used at the end of the bus and in the middle. If the variants are different parts, each part has its own master data with or without the resistor. If the termination of a single part is variant-dependent (e.g. by an assembly option or by coding), the child {{< vec-class ComponentNode >}}, its {{< vec-class Connection >}}s and the {{< vec-class PartUsage >}} of the resistor are {{< vec-class ConfigurableElement >}}s and can be restricted to the variants in which the termination is present.
