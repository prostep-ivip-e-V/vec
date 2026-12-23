---
title: Scope
type: specs
normative: true
menu: {vec-recommendation: {weight: 100}}
weight: 100
---

This Recommendation specifies the Vehicle Electric Container (VEC), an information model
and data format for the description of vehicle electrical systems and wiring harnesses
along the electric system development process. It defines

- a commonly agreed vocabulary and object semantics for the domain of the electrical design
  process in vehicles,
- the use cases and requirements the VEC addresses,
- the principles of the VEC product model,
- the parts of the VEC publication set and their normative status (see
  [The VEC Publication Set]({{< relref "/specifications/vec/recommendation/publication-set" >}})),
- the conformance of VEC files and VEC implementations.

The objectives of the VEC are to

- facilitate data exchange between development and business partners in the context of
  physical electric system development and production planning,
- enable tool integration as well as tool-spanning traceability and tool-spanning change
  management,
- reduce complexity and at the same time increase flexibility by better decoupling tools
  and data,
- support paperless processes,
- provide a perspective for a solution for requirements in the context of long-term
  preservation.

## Out of Scope

- The VEC is explicitly not intended to be interpreted as a recommendation for the
  internal database structure of software tools.
- The VEC does not standardise the vocabulary of variant configurations (e.g. the codes of
  product features).
- The VEC does not define a development process. The processes described in this
  Recommendation are examples that motivate the requirements.
