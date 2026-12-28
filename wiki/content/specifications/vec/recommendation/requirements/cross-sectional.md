---
title: "Cross-sectional requirements"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 70}}
weight: 707
---

## Process specific information

The VEC data format specification must have a concept which describes how to enrich a VEC compliant file with process specific data. For this, each VEC element is requested to be capable to be extended with user-defined attributes.

## Multi-language support for descriptions

For attributes, that carry non-identifying informal text (normally descriptions), the VEC data format specification must have a concept for multi-language support. The language code must be compliant to ISO-639.

## Free choice of measurement units for dimensional quantities

For attributes, that carry dimensional quantities, the VEC data format specification must permit free choice of measurement units. In order to ease the data import, the VEC data format specification must have a special concept for SI data units (like metre – m) and scaled units (like millimetre – mm) as well as combined units (like kg per metre – kg/m).

## Orthogonal grouping concept

The VEC supports information objects from different domains within the development process (e.g. system schematic, component data, wiring harness data, geometry). To support general traceability use cases the VEC shall provide a concept to assign information objects from different domains to groups (e.g. all elements that relate to a specific customer function, a safety relevant requirement).

This concept shall be independent (orthogonal to) of the domain-oriented structure of the model.

## Application Constraints

The VEC data format specification must have concept to apply constraints on the application / usage of specific elements defined in the VEC. This concept must be based on instances (e.g. component nodes in a system schematic or occurrences of a connector in a wiring harness). It is required to define the scope of validity of a certain design / construction and to be complementary to the requirement mentioned in chapter [Part Usage Constraints]({{< relref "/specifications/vec/recommendation/requirements/pdm#part-usage-constraints" >}}). However, the information required to define the constraints are the same.
