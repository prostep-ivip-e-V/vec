---
title: "Definition, Occurrence and Usage"
type: specs
menu: {vec-recommendation: {parent: principles, weight: 10}}
weight: 601
---

The VEC distinguishes the definition of a component from its use in a context:

- The **definition** describes the properties that are common to all components of a type, independent of a context. It is often referred to as part master data and is identified by a {{< vec-class "PartVersion" >}}.
- An **occurrence** ({{< vec-class "PartOccurrence" >}}) is the use of a concrete component in a context, e.g. a specific connector in a wiring harness. It refers to the {{< vec-class "PartVersion" >}} of the component.
- A **usage** ({{< vec-class "PartUsage" >}}) is an abstract instance of a component. The concrete component is not yet defined, but some of its properties are known.

Properties that are specific for the context (e.g. the name of a connector or the length of a wire) are described for the instance, not for the definition.

The concept is elaborated in the guidelines [Product Definition of a Harness]({{< relref "/specifications/vec/guidelines/product-definition" >}}) and [Instances of Components]({{< relref "/specifications/vec/guidelines/product-definition/component-instances" >}}).
