---
title: "Additional requirements out of the connectivity perspective"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 60}}
weight: 706
---

## Abstraction layers

The VEC data format specification must have a concept for the following three abstraction layers

- Architecture
- Schematics
- Wiring

Concerning the data related to one of these abstraction layers, the concept must enable the description both stand-alone and together with the existing interdependencies.

## Architecture

The following information must be able to be described:

- Network nodes: representatives for actors in the electric system, e.g. actuators, sensors and ECUs
- Network ports: representatives for the pins of a network node
- Nets: representatives of connectivity between the related network ports which means without further electric consumer or transformer in between. Nets shall not make any assumptions about the physical realization of the connection and about the topology. On the basis of nets, it must be possible to define net groups.

## Schematics

The following information must be able to be described:

- Component nodes: representatives for elements in the electric system, e.g. actuators, sensors, ECUs and in comparison, with network nodes additionally inliners and splices. Furthermore, there must be a concept for the rough description of the internal architecture of a component node.
- Component ports: representatives for the pins of the component node
- Connections: representative of a connectivity between the related component ports out of the perspective of a single core wire connection. Connections shall not make any assumptions about the topological representation. On the basis of connections, it must be possible to define connection groups and routing definitions (see chapter [Topology and Routing]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#topology-and-routing" >}})).

## Wiring

With regard to the development process, the wiring is the immediate predecessor of the wiring harness definition. With regard to content, the wiring does normally not yet consider geometry aspects.

Behind this background, the VEC wiring concept must enable the definition of all necessary requirements that enable together with a corresponding geometry definition the determination of the concrete part instances (in terms of the KBL “occurrences”). Afterwards, some examples are listed the VEC wiring concept must consider at least. However, which pieces of information are regarded as necessary requirements in detail are normally process specific and the VEC wiring concept must be flexible enough to cope with that.

- EE components: e.g. existing housing and pin components
- Connector housings: e.g. number of slots and cavities
- Terminals: e.g. special pin properties, definition of co-axial terminals
- Wires: e.g. core cross section area, insulation thickness, colour
- Contacting: e.g. the type of contacting, see chapter [Contacting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#contacting" >}})
- Cavity mounting: the assignment of terminals to cavities, see chapter [Cavity Mounting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#cavity-mounting" >}})
- Mating: the relationship between pin and contrary pin, see chapter [Mating]({{< relref "/specifications/vec/recommendation/requirements/connectivity#mating" >}})

## Contacting

The VEC data format specification must have a concept that considers the following types of contacting

- Simple contact: assignment of a terminal (wire reception) to one wire end, in case of pluggable terminals mostly in combination with a cavity mounting definition (see chapter [Cavity Mounting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#cavity-mounting" >}}))
- Multi contact: assignment of a terminal (wire reception) to more than one wire ends, in case of pluggable terminals mostly in combination with a cavity mounting definition (see chapter [Cavity Mounting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#cavity-mounting" >}}))
- Open wire end: definition of no contacting
- Inliner: a special disconnection point between two or more wiring harnesses.
- IDC (insulation displacement connector): connection between two or more EE components that is realised by one physical wire
- Splice: a connection of two or more wire ends without connector housing or EE component

## Cavity Mounting

The VEC data format specification must have a cavity mounting concept in order to describe

- Simple mountings: assignment of a terminal (terminal reception) to one cavity
- Contact bridge: Assignment of a terminal (terminal reception) to more than one cavity
- Plug-in bridge: Assignment of a terminal (terminal reception) to more than one cavity that is itself not connected to a wire.
- Line bridge: Two terminals that are each assigned to one cavity and at the same time are interconnected by a short wire.
- No cavity mounting: e.g. in case of a pluggable terminal that is directly connected with its counterpart terminal (see chapter [Mating]({{< relref "/specifications/vec/recommendation/requirements/connectivity#mating" >}})).

## Mating

The VEC data format specification must have a mating concept in order to describe the (normally pluggable) connectivity between

- The pins/terminals (in case of coax-terminals and piggyback terminals even the relevant terminal receptions) of an EE component and the contrary pins/terminals of the harness connector
- The pins/terminals (in case of a coax-terminal even the relevant terminal receptions) within the two connector housings of an inliner
- Bolts and ring terminals

## Extra requirements addressing variance information

Out of the connectivity perspective, at least the following elements must be able to express variance dependency by referring to a certain variant configuration term

- All elements of the abstraction layer architecture
- All elements of the abstraction layer schematics
- All elements of the abstraction layer wiring including usages of EE components, connector housings, terminals and wires as well as contacting-, cavity mounting- and mating-definitions.

## Pinning Information

The VEC must provide the possibility to describe electrical interface of EE components. This includes:

- Signals supported by a pin
- Voltage and current values of a Pin for different types and times.
- Variant dependant behaviour of the pin due to the software deployed on an ECU.
