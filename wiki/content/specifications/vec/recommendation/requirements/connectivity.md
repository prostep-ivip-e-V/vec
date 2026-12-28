---
title: "Connectivity"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 60}}
weight: 706
---

## Abstraction Layers

The VEC shall allow the description of the connectivity of a vehicle electrical system in three abstraction layers: architecture, schematics and wiring. It shall be possible to describe each layer stand-alone as well as together with its relationships to the other layers. The layers are explained in [Abstraction Layers]({{< relref "/specifications/vec/recommendation/principles/abstraction-layers" >}}).

*Use cases: [UC2]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data" >}}), [UC5.3]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc53-exchange-of-wiring-harness-data-together-with-its-corresponding-system-schematic" >}})*

## Architecture

The VEC shall allow the description of

- network nodes, which represent the actors in the electric system, e.g. actuators, sensors and ECUs,
- network ports, which represent the pins of a network node,
- nets, which represent the connectivity between network ports, without a further electric consumer or transformer in between.

Nets shall not make any assumptions about the physical realization or the topology. It shall be possible to group nets.

*Use cases: [UC2.1]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc21-exchange-of-architectural-data" >}})*

## Schematics

The VEC shall allow the description of

- component nodes, which represent the elements of the electric system. In addition to the actors of the architecture, these are, for example, inliners and splices. It shall be possible to describe the internal architecture of a component node roughly,
- component ports, which represent the pins of a component node,
- connections, which represent the connectivity between component ports from the perspective of single core wires.

Connections shall not make any assumptions about the topology. It shall be possible to group connections and to define routings for them, see [Topology and Routing]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#topology-and-routing" >}}).

*Use cases: [UC2.2]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc22-exchange-of-schematics-data" >}})*

## Wiring

The wiring is the immediate predecessor of the wiring harness definition in the development process. Normally, it does not yet consider geometry aspects.

The VEC shall allow the definition of all requirements that are necessary to determine the concrete components of a wiring harness from the wiring and a corresponding geometry. Which requirements are necessary depends on the process. The concept shall be flexible enough to support this.

This includes at least requirements on

- E/E components, connector housings, terminals and wires, e.g. the number of cavities or the cross section area and colour of a core,
- the [Contacting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#contacting" >}}), the [Cavity Mounting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#cavity-mounting" >}}) and the [Mating]({{< relref "/specifications/vec/recommendation/requirements/connectivity#mating" >}}).

*Use cases: [UC2.3]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc23-exchange-of-wiring-data" >}})*

## Contacting

The VEC shall allow the description of the contacting between wire ends and terminals. The assignment refers to the wire reception of a terminal. The following types shall be supported:

- **Simple contact**: a terminal is assigned to one wire end.
- **Multi contact**: a terminal is assigned to more than one wire end.
- **Open wire end**: a wire end has no contacting.
- **Inliner**: a disconnection point between two or more wiring harnesses.
- **IDC** (insulation displacement connector): a connection between two or more E/E components that is realised by one physical wire.
- **Splice**: a connection of two or more wire ends without a connector housing or an E/E component.

For pluggable terminals, simple and multi contacts are normally combined with a [Cavity Mounting]({{< relref "/specifications/vec/recommendation/requirements/connectivity#cavity-mounting" >}}).

*Use cases: [UC2.3]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc23-exchange-of-wiring-data" >}}), [UC4]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data" >}})*

## Cavity Mounting

The VEC shall allow the description of the mounting of terminals in cavities. The assignment refers to the terminal reception of a terminal. The following types shall be supported:

- **Simple mounting**: a terminal is assigned to one cavity.
- **Contact bridge**: a terminal is assigned to more than one cavity.
- **Plug-in bridge**: a terminal is assigned to more than one cavity and is not connected to a wire.
- **Line bridge**: two terminals are each assigned to one cavity and are connected with each other by a short wire.
- **No cavity mounting**: e.g. a pluggable terminal that is directly connected with its counterpart, see [Mating]({{< relref "/specifications/vec/recommendation/requirements/connectivity#mating" >}}).

*Use cases: [UC2.3]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc23-exchange-of-wiring-data" >}}), [UC4]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data" >}})*

## Mating

The VEC shall allow the description of the, normally pluggable, connectivity between

- the pins or terminals of an E/E component and those of a harness connector,
- the pins or terminals of the two connector housings of an inliner,
- bolts and ring terminals.

For terminals with more than one terminal reception (e.g. coaxial or piggyback terminals), it shall be possible to describe the mating for each terminal reception.

*Use cases: [UC2.3]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc23-exchange-of-wiring-data" >}}), [UC5]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network" >}})*

## Pinning Information

The VEC shall allow the description of the electrical interface of E/E components. This includes

- the signals supported by a pin,
- the voltage and current values of a pin for different types and times,
- the variant dependent behaviour of a pin, caused by the software of an ECU.

*Use cases: [UC1.1]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc11-exchange-of-components-data-part-master-data-with-focus-on-their-technical-features" >}}), [UC2.2]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data#uc22-exchange-of-schematics-data" >}}), [UC5.3]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc53-exchange-of-wiring-harness-data-together-with-its-corresponding-system-schematic" >}})*

## Variance Information

It shall be possible to assign variant configuration terms at least to all elements of the layers architecture, schematics and wiring, see [Variance Information]({{< relref "/specifications/vec/recommendation/requirements/variance" >}}). For the wiring, this includes the used components as well as the contacting, cavity mounting and mating.

*Use cases: [UC2]({{< relref "/specifications/vec/recommendation/use-cases/uc2-exchange-of-connectivity-data" >}})*
