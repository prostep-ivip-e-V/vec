---
title: "UC5: Exchange of an integrated model of a complete vehicle network"
type: specs
menu: {vec-recommendation: {parent: use-cases, weight: 50}}
weight: 205
---

The VEC data format specification must offer a concept for the data exchange of the above-mentioned use cases in an integrated way. This includes traceability links between the different sections of the model.

- UC5.1: Exchange of all wiring harnesses of a vehicle together.
   - Example: Supply customer service diagnosis with relevant information to localize failures.
   - Example: Perform simulations related to the complete vehicle network (e.g. voltage drops)
- UC5.2: Exchange of wiring harness data together with its different geometrical views (e.g. 3D mounting position, form board)
   - Example: Generate 100% variants of the harness geometry to support collision detection in the DMU.
   - Example: Support the inclusion of environment aspects (e.g. heat, crash) in automated validation algorithms.
- UC5.3: Exchange of wiring harness data together with its corresponding system schematic.
   - Example: Supply simulations tools (e.g. EMC) with information about signals and system relevance of concrete wires.
   - Example: Supply engineers and workshop personal with information to allow a better understanding of the role of specific harness elements in the context of the overall system.
