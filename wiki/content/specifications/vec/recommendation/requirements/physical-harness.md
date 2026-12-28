---
title: "Requirements out of the physical harness perspective"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 30}}
weight: 303
---

Out of the KBL-perspective, the VEC data format specification must enable the description of all data that a manufacturer needs to plan the wiring harness production. This includes the description of single wiring harnesses as well as so called 150%-harness descriptions that may be furthermore structured in several potentially overlapping modules.

## Part descriptions

The VEC data format description must have a concept which allows the specification of the relevant part master data. This includes, but is not restricted to:

- Identification
   - Part number
   - Version identification
   - Company reference
- Reference to relevant documents (e.g. drawings, requirements specifications, …)
- Abbreviation (e.g. a certain string that is generated out of certain attributes)
- Description (e.g. “Connector Housing 5-pin”)
- Material together with a reference to the relevant material reference system (e.g. DIN, VDE, …)
- Colour information together with a reference to the relevant colour reference system
- Mass information (together with the corresponding unit)
- FIT rates
- In case of wires
   - Cross section area
   - Wire type
   - In case of multi core wires an identification for each of the single cores
   - Wire groupings (together with the relevant twisting specification)
- In case of connector housings
   - Coding
   - Structure
      - Slots together with an identification for each slot
      - Cavities together with an identification for each cavity
   - Modular connectors
   - Required addons for wires
- In case of terminals
   - Terminal type
   - Nominal size

## E/E component interfaces

The VEC format specification must have concept to describe the interfaces of E/E components with information that is required within the scope. This includes, but is not restricted to:

- Mechanical / physical interface
   - Connector geometry
   - Pin properties (e.g. plating material)
- Electrical Interface
   - Voltage level (variant dependant)
   - Current profiles (variant dependant)
   - Internal connectivity (variant dependant, but not software controlled)
- Pluggability
   - with the wiring harness
   - between E/E components (e.g. fuse box & fuse)

## Assembly / harness module / harness configuration set parts list

The VEC format specification must have a uniform concept for the unambiguous specification of parts lists (addressing all associated subparts like connector housings, terminals, wires optionally together with the length information for each core, wire protections, fixings, grommets, and their quantity). This is equally relevant for simple assemblies as well as harness modules and complete harness configuration sets. The parts lists have to be version precise.

## Wire list and connection list

For each wire instance (KBL::Wire\_occurrence, KBL::Core\_occurrence), the VEC data format specification must allow the definition of

- The relevant part master data both for the whole wire and for each core
- The wire instance number
- The contact points the cores interconnect (regarding the contacted pluggable terminal, splice terminal or ring terminal, optionally in combination with a contacted cavity)
- The length information for each core together with a length type (e.g. the DMU-length)
- The connections (KBL::connection) the cores realise
- A signal name for each core respectively connection

## Cavity equipment

The VEC concept for 150% wiring harness descriptions must ensure that for concrete configurations the cavity equipment for each cavity of the included connectors can be unambiguously calculated. This addresses the following information

- What cavities are equipped with which terminal(s) and optionally together with which cavity seals. Which wires / cores are connected?
- What cavities are non-plugged or plugged and, in this case, plugged with which plugs?

## Replacements

The VEC data format specification must have a concept which allows the definition of configuration dependant cavity plug replacements. The cavity plug replacement is e.g. needed in the case that a certain configuration results in a certain combination of modules where at least one module defines an equipment for a cavity that belongs to a plugged connector which is part of another module.

## Topology and Routing

The VEC data format specification must have a concept that allows the definition of the harness topology. Furthermore, for each connection (KBL::connection) or wire instance (KBL::Wire\_occurrence, KBL::Core\_occurrence) it must be possible to define a routing which means an obligatory path through the topology. Comparably, it must be possible to specify the placement of all other part instances (fixings, grommets, …) as a defined location on the topology. The VEC must support components that are attached to multiple locations in the topology (e.g. cable ducts, grommets, connectors).

The routing definition concept must offer the possibility to specify the segments that are mandatory even in the case of a calculation of a new routing. In addition to that, the routing concept must offer the possibility to mark certain routing definitions as special. This is intended to offer for instance an optional marking mechanism to enable the distinguishing of man-made routing definitions and calculated ones.

The VEC must provide all information necessary for routing algorithm to create an automatic routing to and from connectors with multiple bundle position points (e.g. HV-connectors). This includes the information which cavity is reachable from which bundle position point.

## Wire and core lengths

The VEC data format specification must have a concept which allows for each wire and core instance the definition of dedicated lengths information each of it in combination with the relevant length type (e.g. the calculated DMU length, a measured value, …)

## Modules and Harness configuration sets

The VEC data format specification must have a concept that allows the definition of modules (KBL::Module) and complete harness configuration sets (KBL::Harness\_configuration) on the basis of a common 150% wiring harness description. Thereby, the definition of harness configuration sets must be alternatively able to base on the aggregation of elementary part instances (like connector housings) or modules or a combination of both.

Modules and Harness configuration sets have parts character which means they have a part number, version index and optionally all kinds of PDM information like any other part.

## Extra requirements addressing variance information

The VEC data format specification must have a concept that enables the assignment of every occurrence, every module (instance) and every harness configuration set (instance) in the context of a 150% wiring harness description with a certain variant configuration term.

Furthermore, the VEC data format specification must have a concept to describe mutually exclusive modules as part of a module family (KBL – module family concept).

Finally, the VEC data format specification must have a concept to describe certain occurrences as mandatory completion parts in dependency of the existence of one or more related modules (KBL - module list concept).

## Definition and reuse of complex parts

The VEC data format specification must have a concept to define complex parts and reuse them in different positions. Wiring harnesses do not exclusively consist of simple components, but also of parts that are assembled themselves. This can range from ready-made cables (e.g. antenna or USB cables) up to complete (sub) harnesses (e.g. automatically manufactured modules or door harnesses used in the left and right door in the same manufactured way).

The reuse concept shall support at least the following aspects:

- Renaming in the context of usage (e.g. connector names, wire numbers)
- Mapping into the topology / geometry of the usage (e.g. right door / left door)
- Correct electrological mapping in the context of the usage (e.g. realized schematic connections & signals are usage dependant).
- Redefinition of properties in the context of the usage (e.g. some ready-made cables with connectors on only one side might have a fixed length and are cut to the correct length in the concrete usage).
- Definition of the installation in the concrete usage (e.g. positioning of connectors, routing of cables)
