---
title: Definition, Instance and Usage
type: specs
menu: {vec-recommendation: {parent: principles, weight: 10}}
weight: 610
---

The VEC distinguishes the definition of a part from its use in a context:

- The **definition** describes a part independent of any context, as part master data
  (e.g. a {{< vec-class "PartVersion" >}} with its specifications).
- An **occurrence** is the use of a defined part in a context, e.g. a connector housing in
  a harness ({{< vec-class "PartOccurrence" >}}).
- A **usage** is a placeholder in a context for which no concrete part is defined yet
  ({{< vec-class "PartUsage" >}}).

Structures that are defined once (e.g. the cavities of a connector) are instantiated in a
context only as far as the context makes a statement about them. The rules are described in
the guideline [Instantiation of Model Structures]({{< relref "/specifications/vec/guidelines/general/instantiation" >}}),
the application in [Product Definition]({{< relref "/specifications/vec/guidelines/product-definition" >}}).
