---
title: "UC3: Exchange of geometry data"
type: specs
menu: {vec-recommendation: {parent: use-cases, weight: 30}}
weight: 203
---

The VEC data format specification must have a scalable concept for the exchange of (normally configuration based) geometry data in the context of the car electric system. This includes at least the following sub use cases which can appear separately or in any combination:

- UC3.1: Exchange of topology and relating part placement information
   - Example: Support data exchange between OEM and a development partner who can be either requested to complete a geometry description or alternatively provide a final wiring harness definition
   - Example: Supply tools with data that produce the final wiring harness definition (in combination with the necessary components data and a connectivity specification as well as inclusive steps like automatic terminal calculation)
   - Example: Supply routing tools with data (in combination with a connectivity specification)
   - Example: Supply tools with data that support the service documentation process
   - Example: Supply concept tools with geometry data (tools that allow the evaluation of different electric architectures)
- UC3.2: Exchange of 2D harness drawing data
   - Example: Support layout-based discussions between OEM and a development partner
   - Example: Supply tools with data that have to visualise topology data
- UC3.3: Exchange of 3D wiring harness geometry data
   - Example: Support data exchange between OEM and a development partner respectively harness manufacturer
   - Example: Supply 2D harness drawing tools with data
