---
title: "Abstraction Layers"
type: specs
menu: {vec-recommendation: {parent: principles, weight: 20}}
weight: 602
---

The VEC offers three layers for the electrological description of a vehicle electrical system. Each layer represents a level of abstraction:

- The **architectural layer** defines the connectivity between components, without a specification of the physical realization.
- The **system schematic layer** defines the electrological realization of this connectivity by connections with a defined electrical potential. It does not define a specific physical realization either.
- The **wiring layer** specifies the physical realization and narrows the degrees of freedom of the layers above.

![Electrological layers](/specifications/vec/guidelines/elog-layers/electrological-layers.svg)

The layers can be described both stand-alone and together with their interdependencies, see the requirement [Abstraction layers]({{< relref "/specifications/vec/recommendation/requirements/connectivity#abstraction-layers" >}}). The concept is elaborated in the guideline [Electrological Layers]({{< relref "/specifications/vec/guidelines/elog-layers" >}}).
