---
title: The VEC Publication Set
type: specs
normative: true
menu: {vec-recommendation: {weight: 200}}
weight: 200
---

The VEC is published as a set of separately versioned parts. This Recommendation is one of
them. It defines the framework that makes the other parts normative.

## Parts and their Status

| Part | Content | Versioning | Status |
|---|---|---|---|
| Recommendation (this document) | Scope, use cases, requirements, principles, conformance | Editions | normative |
| VEC information model | UML model (XMI) of a VEC version | Semantic versioning | normative |
| XML Schema | Derived from the information model (strict / non-strict, documented / undocumented) | Same as the model | normative |
| RDF / OWL ontology and SHACL shapes | Derived from the information model | Same as the model | normative |
| Model documentation | Generated from the information model (online and PDF) | Same as the model | normative |
| Implementation Guidelines | Application of the model for specific use cases | Continuous, per page | per page (see below) |
| Compliance test suite | Test cases for VEC files | Continuous | informative |
| Examples and sample files | | Continuous | informative |

In case of a conflict the information model takes precedence over its derivations, and the
derivations take precedence over the Implementation Guidelines and examples.

{{% callout note %}}
**Open decision (#1056):** status of the Implementation Guidelines. Either each guideline
page carries a status (normative / informative), or only the rules listed in
[Conformance]({{< relref "/specifications/vec/recommendation/conformance" >}}) are normative.
{{% /callout %}}

## Versioning and Compatibility

The information model and its derived artefacts apply semantic versioning
(`MAJOR.MINOR.PATCH`). A version is compatible with a preceding version if every VEC file
that is valid according to the preceding version is also valid according to the new
version. Minor and patch versions are compatible with all preceding versions of the same
major version. The publication process is described in the
[ECAD-WIKI]({{< relref "/specifications/vec/publication-process" >}}).

## Applicability of this Edition

This edition applies to all VEC versions **2.x**. Unless agreed otherwise between interface
partners, the latest minor and patch version of the major version applies. A reference to
the VEC in a contract or specification should name the major version, the minimum version
and this edition, for example: "VEC 2.x, at least 2.2.0, according to PSI 21 / VDA 4968,
4th edition".
