---
title: "Physical Harness"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 30}}
weight: 703
---

The VEC shall allow the description of all data a manufacturer needs to plan the production of a wiring harness. This includes the description of single wiring harnesses as well as 150% definitions, which can be structured in several, potentially overlapping modules.

## Part Descriptions

The VEC shall allow the description of the relevant part master data of all components of a wiring harness. This includes

- the identification by part number, version and company,
- a description and an abbreviation,
- references to relevant documents, e.g. drawings or requirements specifications,
- the mass, the material and the colour, together with the unit or the reference system,
- FIT rates,
- for wires: the wire type, the cross section area, the identification of each core of a multi core wire, and the grouping of wires with its twisting,
- for connector housings: the coding, the slots and cavities with an identification for each of them, modular connectors, and the required add-ons for wires,
- for terminals: the terminal type and the nominal size.

For further properties see [Component Description]({{< relref "/specifications/vec/recommendation/requirements/component-description" >}}).

*Use cases: [UC1.4]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc14-exchange-of-components-data-part-master-data-as-far-as-needed-for-the-understanding-of-a-wiring-harness-description" >}})*

## Interfaces of E/E Components

The VEC shall allow the description of the interfaces of E/E components, as far as they are relevant for the vehicle electrical system. This includes

- the mechanical interface, with the connector geometry and the pin properties (e.g. plating material),
- the electrical interface, with the voltage level, the current profiles and the internal connectivity. It shall be possible to describe it in dependency of the variant. Software controlled connectivity is not in scope,
- the pluggability with the wiring harness and between E/E components, e.g. of a fuse box and a fuse.

*Use cases: [UC1.1]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc11-exchange-of-components-data-part-master-data-with-focus-on-their-technical-features" >}}), [UC4]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data" >}}), [UC5]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network" >}})*

## Parts Lists

The VEC shall provide a uniform concept for the unambiguous specification of parts lists for assemblies, modules and harness configuration sets. A parts list includes all associated parts with their quantity and, optionally, the length of each core. Parts lists shall refer to parts with their version.

*Use cases: [UC4.1]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc41-exchange-of-bill-of-material-data-eg-module-based" >}})*

## Wire List and Connection List

The VEC shall allow the description of each wire and core in a wiring harness. This includes

- the part master data of the wire and its cores,
- the wire number,
- the contact points a core connects, i.e. the terminal and, where applicable, the cavity,
- the connections a core realises,
- a signal name for each core or connection,
- the length, see [Wire and Core Lengths]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#wire-and-core-lengths" >}}).

*Use cases: [UC4.2]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc42-exchange-of-connection-list-data-eg-module-based" >}})*

## Wire and Core Lengths

The VEC shall allow the definition of several lengths for each wire and core, each of them with a length type, e.g. a calculated DMU length or a measured value.

*Use cases: [UC4.2]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc42-exchange-of-connection-list-data-eg-module-based" >}}), [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Cavity Equipment

The VEC shall ensure that the equipment of each cavity can be determined unambiguously for each concrete configuration of a 150% definition. This includes

- the terminals, cavity seals and wires or cores a cavity is equipped with,
- the cavities that are not equipped, and the cavity plugs that are used for them.

*Use cases: [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Replacements

The VEC shall allow the definition of configuration dependent replacements of cavity plugs. A replacement is needed, for example, if a configuration combines modules in such a way that one module defines the equipment for a cavity of a plugged connector that is part of another module.

*Use cases: [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Topology and Routing

The VEC shall allow the definition of the topology of a wiring harness, and of the location of the components on it:

- For each connection, wire and core, it shall be possible to define a routing, i.e. an obligatory path through the topology.
- For all other components, it shall be possible to define a placement. A component can be attached to multiple locations in the topology, e.g. a cable duct, a grommet or a connector.

It shall be possible to specify the segments of a routing that are mandatory if a new routing is calculated. It shall also be possible to mark certain routings, e.g. to distinguish manually defined routings from calculated ones.

The VEC shall provide the information that is necessary for an automatic routing to connectors with multiple bundle position points, e.g. high voltage connectors. This includes the information which cavity can be reached from which bundle position point.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}}), [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Modules and Harness Configuration Sets

The VEC shall allow the definition of modules and harness configuration sets on the basis of a common 150% definition. It shall be possible to define a harness configuration set by individual components, by modules or by a combination of both.

Modules and harness configuration sets are parts. They have a part number, a version and, optionally, all PDM information like any other part.

*Use cases: [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Variance Information

It shall be possible to assign variant configuration terms to every component, module and harness configuration set in a 150% definition, see [Variance Information]({{< relref "/specifications/vec/recommendation/requirements/variance" >}}).

In addition, the VEC shall provide concepts to describe

- mutually exclusive modules, as members of a module family,
- components that are required for completion if one or more related modules exist.

*Use cases: [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Definition and Reuse of Complex Parts

The VEC shall provide a concept to define complex parts and to reuse them in different positions. Complex parts are parts that are assembled themselves, from ready-made cables (e.g. antenna or USB cables) up to complete sub harnesses (e.g. the same door harness used in the left and the right door).

For each use of a complex part, it shall be possible to define

- context specific names, e.g. of connectors or wires,
- the mapping into the topology and geometry of the context,
- the mapping to the connections and signals of the context,
- a redefinition of properties, e.g. the length of a ready-made cable that is cut to length,
- the installation, e.g. the position of connectors or the routing of cables.

*Use cases: [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}}), [UC5.1]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc51-exchange-of-all-wiring-harnesses-of-a-vehicle-together" >}})*
