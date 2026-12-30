---
title: "The VEC Publication Set"
type: specs
menu: {vec-recommendation: {identifier: publication-set, weight: 200}}
weight: 200
---

The VEC is published as a set of separately versioned parts. This Recommendation is one of them. It defines the status of the other parts and how they fit together.

## Parts and their Status

| Part | Content | Versioning | Status |
|---|---|---|---|
| Recommendation (this document) | Scope, use cases, requirements, principles, conformance | Editions | normative |
| VEC information model | UML model (XMI) | Semantic versioning | normative |
| XML Schema | Derived from the information model | Same as the model | normative |
| RDF / OWL ontology and SHACL shapes | Derived from the information model | Same as the model | normative |
| Model documentation | Generated from the information model | Same as the model | normative |
| Implementation Guidelines | Application of the model for specific use cases | Continuous | open, see below |
| Compliance test suite, examples | Test cases and sample files | Continuous | informative |

In case of a conflict, the information model takes precedence over the artefacts derived from it, and these take precedence over the Implementation Guidelines and examples.

{{% callout note %}}
**Open (#1056):** status of the Implementation Guidelines. Either each guideline page carries a status (normative / informative), or only the rules in [Conformance]({{< relref "/specifications/vec/recommendation/conformance" >}}) are normative.
{{% /callout %}}

## Versioning and Compatibility

Semantic versioning (MAJOR.MINOR.PATCH) is applied to the information model and the artefacts derived from it. Compatibility is defined in the context of this document as the possibility that XML documents created for a version are still (schema) valid documents of the newer version.

- Minor versions add features and can deprecate model elements, patch versions correct errors. Both are compatible with the preceding versions of the same major version. Exceptions are possible for areas that are affected by the correction of an error. They are stated in the release notes.
- Major versions can contain incompatible changes, e.g. the removal of deprecated model elements.

The publication of the parts is described in the [Publication Process]({{< relref "/specifications/vec/publication-process" >}}).

## Applicability of this Edition

This edition applies to all VEC versions 2.x. Minor and patch versions add features, deprecate model elements or correct errors. They do not affect the validity of this Recommendation, because it does not depend on individual features of the model.

A new major version does not necessarily require a new edition. With the publication of a new major version, it is stated whether this edition applies to it as well.

A reference to the VEC in a contract or specification should name this edition, the major version and the minimum version, for example: "VEC 2.x, at least 2.2.0, according to PSI 21 / VDA 4968, 4th edition".
