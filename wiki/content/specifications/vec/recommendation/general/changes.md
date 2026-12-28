---
title: "Changes to preceding versions"
type: specs
menu: {vec-recommendation: {parent: general, weight: 30}}
weight: 103
---

Between this Version (1.2) and the direct predecessor (Version 1.1) over 190 individual issues have been addressed. The following section lists the main subjects that have been changed, improved or added. A complete and detailed change history is available in the ECAD Wiki and in the issue tracking system.

Changes that affect the resulting schema in an incompatible way are marked with a “X” in the last column. For more details on compatibility see Chapter [1.4]({{< relref "/specifications/vec/recommendation/general/compatibility" >}}).

| Change | Inc. |
|---|---|
| Reorganization of the Model Outline (Chapter 5) |  |
| Added “[General Guidelines]({{< relref "/specifications/vec/recommendation/general-guidelines" >}})” for requirements on VEC implementations that are not strictly related to the model structure (Chapter [4]({{< relref "/specifications/vec/recommendation/general-guidelines" >}})). |  |
| Added model documentation to the generated XML Schema files. |  |
| General orthogonal grouping concept to represent functional mappings and requirements (see AssignmentGroup) |  |
| Added concept for the instantiation of topologies. |  |
| Added concept for hierarchical topologies supporting multiple use case (e.g. better traceability between geometry and harness process, splice position optimization, layered segments with a defined inner structure, composite segments, …) |  |
| Added concept for assigning topologies to zones. |  |
| Completely revised the interpretation of Net- & ConnectionSpecification (Architectural Layer & System Schematic) | X |
| Refactoring of the multi-core representation | X |
| Added support for FIT-Rates for components |  |
| Added concept to express conformance with requirements (see RequirementsConformanceSpecification) |  |
| Added concept to define application constraints on instances (e.g. component nodes) (see ApplicationConstraint) |  |
| Added concept for common variant configurations (base inclusion) |  |
| Added concept to define system schematic traceability for directly mated E/E components. |  |
| Added concept to define multicores in their usage (similar to twisted pairs) |  |
| Added concept for traceability between wires and their respective fusing. |  |
| Added concept to define bending restrictions on topologies. |  |
| Added concept to define baselines (well defined sets of ItemVersions) |  |
| Added concept to integrate with the 3D geometries of individual components (e.g. bounding box, |  |
| Added concept for default tolerance definitions |  |
| Added concept for wire addons in connectors. |  |
| Allowed part usage (component instances without part number) in the bill of material. |  |
| Added support for component selection tables. |  |
| Added concepts to support 150% E/E component definitions. |  |
| Added concepts for the description of fuse boxes and other E/E-Components<br>• internal connectivity<br>• variance of internal connectivity<br>• modularity |  |
| Improved modification tracking / change detection for the digital representation of documents (independent from the approval process in the domain) |  |
| Refactored 3D representation of segments. Dropped current 3D-curve model and replaced it by complete representation of NURBS. | X |
| Added concept for integrated terminals and supplementary components in different contacting situations (e.g. wire fixations) |  |
| Clarification that contact points are free of variance. |  |
| Refactored attributes for compatibility definitions between terminals, plugs, cavities, seals and wires. | X |
| Added concept for flat band wires and flat cores. |  |
| Dropped support for conformance classes. | X |
| Added support for grouping component ports by connector. | X |
| Definition of complex part relations |  |
| Support for complex custom properties und multiple primitive types. |  |
| Added support for hierarchical structures on variant groups and added multiple attributes to the classes in the variant configuration scope. |  |
| Added support for grommets sealed with additional single wire seals. |  |
| Refactored concept for supplementary parts of components in specified locations (e.g. Slots) | X |
| Added support for diodes |  |
| Added support for cable ties |  |
| Added support for multi-fuses |  |

The following list contains all minor changes, that affected schema compatibility.

|  |  |
|---|---|
| Refactored and renamed “ContactSystem” to TerminalPairing | X |
| Path mistakenly inherited from ConfigurableElement | X |
| Moved “referenceElement” Association from PartOccurrence to OccurrenceOrUsage | X |
| Refactoring of WireProtectionRole, introduction of TapeRole | X |
| Redefined semantics for ConnectionGroup and NetGroup | X |
| Removed SealingClass and AbrasionResistanceClass (replaced by general concept RobustnessProperties). | X |
| Removed CompatibilityStatement & CompatibilitySpecification | X |
| Refactored modular slot definition (now using indirect references with PartVersion) | X |
| Refactored CopyrightInformation | X |
| Moved attribute TerminalSpecification.angle to WireReception | X |
| Removed Signal from Net-Layer | X |
| Refactoring of SheetOrChapter | X |
| Deprecation of CavityDesign in TerminalReceptionSpecification and CavitySpecification | X |
