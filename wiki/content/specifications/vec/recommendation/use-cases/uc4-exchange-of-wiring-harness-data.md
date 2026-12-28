---
title: "UC4: Exchange of wiring harness data"
type: specs
menu: {vec-recommendation: {parent: use-cases, weight: 40}}
weight: 204
---

The VEC data format specification must have a scalable concept for the exchange of (normally configuration dependent) wiring harness data. This includes

- The relevant part master data (compare UC1.4)
- The relevant wiring data (compare UC2.3)
- The relevant geometry data (compare UC3.1 - UC3.3)

At least the following sub-use cases have to be supported:

- UC4.1: Exchange of bill of material data (e.g. module-based)
   - Example: Supply tool for cost and/or weight calculation with data
- UC4.2: Exchange of connection list data (e.g. module-based)
   - Example: Supply tools for test application development with data
- UC4.3: Exchange of complete 150% wiring harness data
   - Example: Support data exchange between OEM and harness manufacturer in the context of the processes cost calculation, production planning and change management
   - Example: Supply reporting tools with data
   - Example: Supply EMC-simulation tools with data
