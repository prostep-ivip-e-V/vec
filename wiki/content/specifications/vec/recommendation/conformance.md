---
title: "Conformance"
type: specs
menu: {vec-recommendation: {identifier: conformance, weight: 900}}
weight: 900
---

## Conformance of VEC Files

A VEC file conforms to this Recommendation if

1. it is valid against the XML Schema of the VEC version it is created for,
1. it follows the semantics defined in the information model of this version, and
1. it follows the general rules below.

## General Rules

The rules apply universally and are not limited to an individual model element. The explanations and details are part of the Implementation Guidelines.

1. **Extensions**: Custom properties and self-defined literals of open enumerations shall not be used for information that is already standardized within the VEC, see [Extension Rules]({{< relref "/specifications/vec/guidelines/general/extensions" >}}).
1. **Type inheritance**: The more general class shall not be used to transfer the information of a more specific class in a custom property, or similar. It is permitted to use the more general class if the specific information is not available or shall not be transmitted, see [Type Inheritance]({{< relref "/specifications/vec/guidelines/general/type-inheritance" >}}).
1. **Identification**: An identification shall be unique for an element type, at least within its context element, see [Handling of Identifiers]({{< relref "/specifications/vec/guidelines/general/identifiers" >}}).
1. **Special values**: Unsupported, undefined and arbitrary values shall be represented as defined in [Default- and Missing-Value Handling]({{< relref "/specifications/vec/guidelines/general/default-values" >}}).
1. **Instantiation**: Where an instantiation element exists, it shall reference the element of the structural definition it instantiates. The absence of an instantiation element shall not be interpreted as a statement about the product, see [Instantiation of Model Structures]({{< relref "/specifications/vec/guidelines/general/instantiation" >}}).
1. **Packaging**: An archive for the exchange of VEC files together with associated files shall follow the definition of the VEC-Package, see [Files, Partitioning, Sizing & Packaging]({{< relref "/specifications/vec/guidelines/general/partitioning-sizing-packaging" >}}).

{{% callout note %}}
**Open (#1056):** conformance of implementations (export and import, declaration of supported use cases and content), conformance of RDF representations, and the content of interface agreements between partners.
{{% /callout %}}

## Compliance Test Suite

The [VEC Compliance Test Suite]({{< relref "/specifications/vec/guidelines/compliance-tests" >}}) provides test cases for the check of VEC files. It is informative.
