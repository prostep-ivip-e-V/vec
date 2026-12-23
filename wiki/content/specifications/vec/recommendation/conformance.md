---
title: Conformance
type: specs
normative: true
menu: {vec-recommendation: {weight: 900}}
weight: 900
---

## Conformance of VEC Files

A VEC file conforms to this Recommendation if

1. it is valid against the XML Schema of the VEC version it declares,
2. it follows the semantics defined in the information model of this version, and
3. it follows the rules below.

Rules:

1. Custom properties and self-defined open enumeration literals shall not be used for
   information that the VEC already defines (see
   [Extension Mechanisms]({{< relref "/specifications/vec/guidelines/general/extensions" >}})).
2. Identifications shall be unique for an element type within their context element (see
   [Handling of Identifiers]({{< relref "/specifications/vec/guidelines/general/identifiers" >}})).
3. Instantiation elements shall reference the element of the structural definition they
   instantiate (see [Instantiation of Model Structures]({{< relref "/specifications/vec/guidelines/general/instantiation" >}})).
4. Unsupported, undefined and arbitrary values shall be represented as defined in
   [Default- and Missing-Value Handling]({{< relref "/specifications/vec/guidelines/general/default-values" >}}).

## Conformance of Implementations

*To be written: export and import, declaration of the supported use cases and content.*

## Interface Agreements

*To be written: what interface partners agree on (VEC version, use case, content, custom
properties, open enumeration literals).*

## Compliance Test Suite

The [VEC Compliance Test Suite]({{< relref "/specifications/vec/guidelines/compliance-tests" >}})
provides test cases to check VEC files against the rules of this Recommendation and the
Implementation Guidelines.
