---
title: "Component Description"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 40}}
weight: 704
---

## Usage Nodes

The VEC shall provide a concept for usage nodes. A usage node represents an abstract position in a vehicle, independent of the concrete perspective (physical harness, topology / geometry, or connectivity). It allows a consistent naming across different electrical systems and different development branches.

*Use cases: [UC5]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network" >}})*

## Technical Properties

The VEC shall allow the description of the technical properties a designer needs to find and choose a part. It shall be possible to state the conditions under which the value of a property is valid.

Examples:

- Permitted ranges for temperature, voltage or current, e.g. the current range of a terminal in dependency of the nominal voltage and the core cross section area
- Robustness against environmental influences, e.g. water, oil or petrol
- Mechanical and geometrical properties, e.g. the minimum bend radius of a wire or the pull-out force of a terminal
- Materials, e.g. of an insulation

These properties are in addition to the general part information, see [Part descriptions]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#part-descriptions" >}}) and [Requirements in the PDM context]({{< relref "/specifications/vec/recommendation/requirements/pdm" >}}).

*Use cases: [UC1.1]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc11-exchange-of-components-data-part-master-data-with-focus-on-their-technical-features" >}})*

## Classification of Parts

The VEC shall provide a classification of parts that allows the description of technical properties specific to a type of part. A part shall be able to belong to more than one class.

The classification shall cover all types of components of a vehicle electrical system. Examples are connector housings, terminals, wires, wire protections, seals, fixings, grommets and E/E components.

*Use cases: [UC1.1]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc11-exchange-of-components-data-part-master-data-with-focus-on-their-technical-features" >}}), [UC1.4]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc14-exchange-of-components-data-part-master-data-as-far-as-needed-for-the-understanding-of-a-wiring-harness-description" >}})*

## Compatibility and Selection of Parts

The VEC shall allow the description of the data that is required to select terminals, cavity seals and cavity plugs automatically, on the basis of an abstract contacting specification and a component library. This includes

- the compatibility of a cavity with terminals, cavity plugs and wires,
- the compatibility of a terminal with wires, regarding core and insulation,
- the compatibility of a cavity seal in dependency of the cavity, the terminal and the wire,
- the materials of a terminal (basic material, plating of the terminal reception and of the wire reception),
- the suitability of a terminal for multi crimps,
- the suited contacting method, e.g. crimping or welding.

It shall be possible to define compatibility explicitly, for individual parts or for groups of parts, as well as implicitly by the values of type specific properties.

*Use cases: [UC1.3]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc13-exchange-of-components-data-part-master-data-with-focus-on-relational-data" >}})*

## Parts of Different Companies

The VEC shall allow the description of the relationship between a part of an OEM and the corresponding parts of its suppliers and manufacturers. This includes at least the mapping of the part numbers. For special cases, it shall be possible to add further details to the mapping.

*Use cases: [UC1.2]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc12-exchange-of-components-data-part-master-data-with-focus-on-meta-data" >}})*
