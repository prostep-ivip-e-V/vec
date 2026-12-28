---
title: "UC1: Exchange of components data (part master data)"
type: specs
menu: {vec-recommendation: {parent: use-cases, weight: 10}}
weight: 201
---

The VEC data format specification must have a scalable concept for the exchange of part master data. This includes at least the following sub use cases which can appear separately or in any combination:

- UC1.1: Exchange of components data (part master data) with focus on their technical features
   - Example: components data exchange between components supplier and OEM in order to support design engineers to find and choose applicable parts out of a technical perspective
- UC1.2: Exchange of components data (part master data) with focus on meta data
   - Example: components data exchange between components supplier and OEM in order to support design engineers to find and choose applicable parts out of an organisational perspective (e.g. considering approval information, existence of certain usage constraints, …)
- UC1.3: Exchange of components data (part master data) with focus on relational data
   - Example: components data exchange between OEM and a development partner for the definition which cavities, terminals, cavity seals, cavity plugs, and wires are compatible respectively approved
   - Example: Supply tools with data that produce the final wiring harness definition (in combination with a geometry and a connectivity specification as well as inclusive steps like automatic terminal calculation)
- UC1.4: Exchange of components data (part master data) as far as needed for the understanding of a wiring harness description
   - Example: The KBL case
