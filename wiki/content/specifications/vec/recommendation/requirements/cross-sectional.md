---
title: "Cross-Sectional Requirements"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 70}}
weight: 707
---

The requirements in this section apply to all areas of the VEC and to all use cases.

## Process Specific Information

The VEC shall allow the extension of VEC files with process specific data. For this purpose, it shall be possible to add user-defined attributes to each VEC element. The rules for the use of extensions are defined in [Conformance]({{< relref "/specifications/vec/recommendation/conformance#general-rules" >}}).

## Multi-Language Support

The VEC shall support multiple languages for attributes with informal, non-identifying text (normally descriptions). The language code shall be compliant to ISO 639.

## Measurement Units

The VEC shall permit the free choice of measurement units for attributes with dimensional quantities. To ease the import of data, it shall provide a special concept for SI units (e.g. metre), scaled units (e.g. millimetre) and combined units (e.g. kilogram per metre).

## Orthogonal Grouping

The VEC shall allow the assignment of information objects from different domains (e.g. system schematic, component data, wiring harness data, geometry) to groups, in order to support general traceability. Examples are all elements that relate to a specific customer function or to a safety relevant requirement.

The concept shall be independent of the domain-oriented structure of the model.

## Application Constraints

The VEC shall allow the definition of constraints on the application of individual elements, e.g. of a component node in a system schematic or an occurrence of a connector in a wiring harness. The constraints define the scope of validity of a design.

The concept is complementary to the [Part Usage Constraints]({{< relref "/specifications/vec/recommendation/requirements/pdm#part-usage-constraints" >}}), which apply to a part independent of a context. The information that is required to define the constraints is the same.
