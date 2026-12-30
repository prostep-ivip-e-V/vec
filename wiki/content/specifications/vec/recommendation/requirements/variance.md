---
title: "Variance Information"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 20}}
weight: 702
---

A multi-variant product is often described by a set of variant-free building blocks and a set of rules that define under which conditions these building blocks are contained in a manufactured product. Such a description is often referred to as a 150% definition, because it contains more features than any actually manufactured product. The VEC shall provide concepts to support this approach.

The VEC shall support the definition of variant and non-variant elements:

- The content of a **non-variant element** is either completely or not at all contained in a manufactured product, e.g. a module of a customer specific harness or a connector. Non-variant elements can be part of variant elements.
- The content of a **variant element** depends on a concrete product configuration. Normally, only a fraction of it is contained in a manufactured product, e.g. the description of a customer specific harness.

The requirements in this section apply to all areas of the VEC. The elements that shall be able to carry variance information are specified in the sections [Physical Harness]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#variance-information" >}}), [Topology and Geometry]({{< relref "/specifications/vec/recommendation/requirements/geometry-topology#variance-information" >}}) and [Connectivity]({{< relref "/specifications/vec/recommendation/requirements/connectivity#variance-information" >}}).

*Use cases: [UC2]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data" >}}), [UC3]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data" >}}), [UC4]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data" >}}), [UC5]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network" >}})*

## Variant Configuration Terms

The VEC shall allow the assignment of variant configuration terms to configurable elements. A variant configuration term expresses the conditions for a product configuration under which the element exists. Depending on the process, different design elements are configurable, e.g. connections in a system schematic, topology segments in a harness geometry or modules in a customer specific harness.

The concept shall be the same for all configurable elements. Elements that exist for the same reason shall be able to refer to the same variant configuration term.

There shall be two alternative ways to express a variant configuration term. They are equivalent from the perspective of this Recommendation:

- as a character string with a standardised syntax, defined by the VEC or by a related document,
- as a character string without any limitations by the VEC.

## Inheritance of Variant Configuration Terms

The VEC shall allow the definition of variant configuration terms that are common for a set of elements and that can be extended for individual elements. For example, all elements of a system schematic share a base term, and some of them have more restrictive terms.

## Vocabulary of variant configuration terms

Variant configuration terms are based on a set of product features and their relations, e.g. dependency or mutual exclusion. Examples of such features are the product model, left-hand or right-hand drive, the body style or equipment such as seat heating. The VEC shall not restrict the number, the naming or the semantics of the features and their relations. It does not standardise the vocabulary.

The VEC shall allow the definition of the vocabulary separately from its use, either completely or as a selected fraction. The vocabulary includes

- elementary identifiers, e.g. "LL" (left-hand drive vehicle) or "CAB" (cabriolet),
- grouping identifiers that refer to elementary identifiers. It shall be possible to define the type of the grouping, e.g. aggregating (an equipment package "winter") or exclusive (left-hand or right-hand drive).
