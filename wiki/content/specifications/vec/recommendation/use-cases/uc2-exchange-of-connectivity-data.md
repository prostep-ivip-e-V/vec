---
title: "UC2: Exchange of connectivity data"
type: specs
menu: {vec-recommendation: {parent: use-cases, weight: 20}}
weight: 202
---

The VEC data format specification must have a scalable concept for the exchange of (normally configuration based) connectivity data in the context of the car electric system. This includes at least the following sub use cases which can appear separately or in any combination:

- UC2.1: Exchange of architectural data
   - Example: For seamless traceability up to an abstract function level
   - Example: Abstract description of necessary system connections
   - Example: Supply schematics design tools with data in order to facilitate the schematics design process
- UC2.2: Exchange of schematics data
   - Example: Exchange of schematics data between tools for concept tools (tools that allow the evaluation of different electric architectures) and conventional schematics design tools.
   - Example: Supply schematics design tools with data in order to facilitate the wiring design process
   - Example: Supply routing tools with data (in combination with a geometry specification)
- UC2.3 Exchange of wiring data
   - Example: Support data exchange between OEM and a development partner that can be either requested to complete a wiring definition or alternatively provide a final wiring harness definition
   - Example: Supply tools with data that produce the final wiring harness definition (in combination with the necessary components data and a geometry specification as well as inclusive steps like automatic terminal calculation)
   - Example: Supply routing tools with data (in combination with a geometry specification)
   - Example: Supply tools with data that support the tracing of energy paths
   - Example: Supply tools with data that support the service documentation process
