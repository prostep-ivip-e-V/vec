---
title: "Requirements addressing variance information"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 20}}
weight: 302
---

A multi-variant system/product is often described by a set of variant-free (non-variant) building blocks and a set of rules that defines under which conditions these building blocks are contained in a manufactured product. Such a specification is often referred to as a 150%-definition, because it contains more features than any actually manufactured product. The VEC data format shall contain concepts to support this approach in an appropriate way.

To express 150%-definitions it is required to specify variant configuration terms on relevant configurable elements. The variant configuration terms express the conditions for a product configuration, under which the respective element exists. Depending on the process, this configuration mechanism can be attached to different design elements (e.g. connections in a system schematic, topology segments in a harness geometry definition or modules in a customer specific harness (KSK).

Variant configuration terms are based on a set of product properties/features with cross relations (e.g. mutual exclusion, dependency on each other).  Together they define the possible variety of the product. The VEC shall not restrict the amount, the naming nor the semantics of these properties/features and the cross relations. Examples for such properties/features are: the product model, the right- or left-hand-driving, the engine fuel type, the body style as well as different equipment features such as seat heating, air conditioning or driver assistance systems.

The VEC data format specification shall support definition of variant and non-variant elements. Non-variant elements are characterized by the fact that their content is either completely or not at all contained in a manufactured product (e.g. a harness module in a customer specific harness, or an atomic component like a connector). Non-variant elements can in turn be part of variant elements. Variant elements are characterized by the fact that their content is dependent on a concrete product configuration and normally only a fraction of the content is contained in a manufactured product (e.g. the description of a customer specific harness).

The following chapters specify some further general requirements concerning the expression of variance information. In addition, the subchapters of the physical harness, component description, topology/geometry, and connectivity perspectives specify

- For which concrete elements the VEC needs to be able to specify variant configuration terms.
- How and for which elements the VEC needs to be able to express non-variant content respectively variant content.

## Variant configuration terms

It is required that the VEC data format specification has a unified concept for the assignment of variant configuration terms. Elements for which the appearance in a configuration is dependent on the same motivation shall be able to refer the same variant configuration term instance.

The VEC data format specification is required to offer two alternative ways for the expression of a variant configuration term which are equivalent out of the standardisation perspective.

- Expression as a character string that meets a standardised syntax that is either directly defined by the VEC data format specification or by related documents.
- Expression as a character string without any limitations by the VEC data format specification.

## Inheritance of variant configuration terms

The VEC data format specification must have a concept to define variant configuration terms that are in common for a set of elements and that are extendable for specific elements. E.g. all elements in a system schematic share a common base variant configuration term. However, some elements can have more restrictive variant configuration terms.

## Vocabulary of variant configuration terms

The VEC data format specification must have a concept that allows the separate / independent definition of the vocabulary (the set of valid literals) that is used for the specification of variant configuration terms. This concept must be free of constraints concerning the number of identifiers as well as the naming of the identifiers. Furthermore, the concept is required to allow the specification of the complete vocabulary or alternatively a selected fraction.

Note: The VEC data format specification is not wanted to standardise the vocabulary itself respectively any identifiers.

The concept for the specification of the vocabulary must allow the definition of identifiers for elementary elements as well as identifiers for grouping elements. Some examples for elementary elements are: “LL” (left-hand drive vehicle), “CAB” (cabriolet) and “ESC” (electronic stability control). Grouping elements must be able to refer various elementary elements. Thereby, the grouping type must be able to be defined. Some examples for an aggregating grouping are: “series” (definition of the properties/features that are included in the standard configuration) and “winter” (a certain equipment package). An example for an exclusive grouping is the vehicle driving type which can be either right-hand driving or left-hand driving.
