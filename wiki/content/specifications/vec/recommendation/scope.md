---
title: "Scope"
type: specs
menu: {vec-recommendation: {identifier: scope, weight: 100}}
weight: 100
---

This Recommendation specifies the Vehicle Electric Container (VEC), an information model and data format for the description of vehicle electrical systems and wiring harnesses along the electric system development process. It defines

- the use cases and the requirements the VEC addresses,
- the principles of the VEC product model,
- the parts of the VEC publication and their status, see [The VEC Publication Set]({{< relref "/specifications/vec/recommendation/publication-set" >}}),
- the conformance of VEC files.

## Objectives

The objectives of the VEC are to

- Define a commonly agreed vocabulary and object semantics for the domain of the electrical design process in vehicles
- Facilitate data exchange between development and business partners in the context of physical electric system development and production planning
- Enable tool integration as well as tool-spanning traceability and tool-spanning change management
- Reduce complexity and at the same time increase flexibility by better decoupling tools and data
- Support paperless processes
- Provide a perspective for a solution for requirement in the context of long-term preservation

Concrete use cases are described in [Use Cases]({{< relref "/specifications/vec/recommendation/use-cases" >}}).

## Out of Scope

- The VEC data format definition is explicitly not intended to be interpreted as a recommendation for the definition of the internal database structure of software tools.
- The VEC does not standardise the vocabulary of variant configurations, see [Vocabulary of variant configuration terms]({{< relref "/specifications/vec/recommendation/requirements/variance#vocabulary-of-variant-configuration-terms" >}}).
- The VEC does not define a development process. The processes described in this Recommendation are examples that motivate the requirements.
