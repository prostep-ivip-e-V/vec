---
title: "Additional requirements out of the component description perspective"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 40}}
weight: 704
---

## Usage Nodes

The VEC must provide a concept to support usage nodes. Usage nodes are a representation of an abstract position in a vehicle, independent from the concrete perspective (physical harness, topology/geometry, or connectivity). Usage nodes are used to provide a consistent naming over different electrical systems and different development branches.

## Supporting the selection of terminals and related parts

In many companies, the selection process of concrete terminals, cavity seals and cavity plugs is done automatically on the basis of an abstract contacting specification and a components library. Against this background, the VEC data format specification must enable the description of all data those component libraries typically contain. At least, the following information must be able to be described:

- Existing compatibility between cavity and terminal
- Existing compatibility between cavity and cavity plug
- Existing compatibility between cavity and wire (type)
- Existing compatibility between terminal and wire (regarding core and insulation)
- Classification of a terminal as multi crimp able
- Material information of terminals (basic material, plating material of terminal reception and wire reception)
- Compatibility of a cavity seal in dependency of cavity, terminal and wire
- The suited contacting method (crimp, weld, …)

Note: The VEC data format specification must enable compatibility relationships to be explicitly defined (alternatively by instances-based or grouping-type-based compatibility statements) as well as implicitly by type specific (cavity, terminal, …) attributes and its values.

## Design relevant attributes

In many companies, the part descriptions within component libraries contain some technical detail information that are relevant for a designer when he has to search and chose a dedicated part with dedicated technical properties. Against this background, the VEC data format specification must enable the description of the most common technical properties that are typically needed for this purpose.

Below, a few examples of such properties are listed. The list contains only properties in addition to the chapters [Requirements in the PDM context / addressing PDM data]({{< relref "/specifications/vec/recommendation/requirements/pdm" >}}), [Part descriptions]({{< relref "/specifications/vec/recommendation/requirements/physical-harness#part-descriptions" >}}) and [Usage Nodes]({{< relref "/specifications/vec/recommendation/requirements/component-description#usage-nodes" >}}).

- All parts concerning
   - The robustness against water, oil, petrol, …
   - The permitted temperature range
- In case of wires respectively cores
   - The minimum bend radius
   - The permitted voltage range
   - The insulation material and thickness
- In case of terminals
   - The gender
   - The pull-out force
   - The permitted current range information in dependency of nominal voltage and core cross section area

## Parts classification

The VEC data format specification must have a dedicated parts classification concept which allows a parts type specific description of technical properties. Unlike the KBL the VEC data format specification shall allow parts to be member of more than just one parts classification.

Afterwards, some examples of parts are listed that must be considered by the VEC parts classification concept.

- Connector housings: female / male and mixed housings, pin connector sockets
- Terminals:  female and male pluggable terminals, ring terminals, battery terminals, coaxial terminals, contact bridges, bifurcated contacts, optical fibre contact, end-to-end connectors (core separating), Insulation displacement connectors (non-core separating), comb connector
- Wires: single core wires, multi core wires (regarding possible twisting and shielding)
- Wire protections: tapes, sleeves and tubes, fittings
- Seals: cavity seals, cavity plugs, and sealing mats
- Fixings: clips and cable ties
- Grommets: bend protection sleeves, rubber grommets
- E/E-Components: ECUs, sensors, relays, antennas, batteries, fuses, and component boxes

## Description of OEM-parts interrelated with its components supplier(s) and manufacturer(s)

The VEC data format specification must allow the description of OEM parts interrelated with its components supplier(s) and manufacturer(s). For this, it must be possible to describe a mapping of the relevant part numbers. However, for some special cases, the VEC data format specification must allow the definition of mappings that consider further details as well.
