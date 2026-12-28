---
title: "Other / technical requirements"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 80}}
weight: 308
---

## Data format

The VEC data format is required to be an XML based format. Behind this background, the VEC data format specification must include an XML schema definition. The VEC.XSD must define UNICODE-coding in order to enable special characters to be exchanged.

## Binding the VEC with external models and formats

There are many use cases in which the information represented by a VEC is related to elements outside of the VEC. This relationship to external elements is in many cases relevant information for downstream participants in the process and should be preserved. One obvious approach to achieve this would be to integrate this information into the VEC Model. However, this approach is not satisfying in many cases, because the respective information might not be within the central scope of the VEC or other established standards exist for the representation of this kind of information. Examples for such information are:

- Visual representations like:

3D-Models

Wiring Diagrams

Component-Symbols

Drawings

- Requirements

In order to be able to use these external formats together with the VEC a solution is necessary to create a link / mapping between information in the VEC and information in other external formats.

To make this requirement more clearly, it is explained in the following with a small example:

The Part Master Data of a connector can be described in VEC in a structured way (Cavities and their technical properties, segment connection points, etc.). However, there are many use cases where a visual representation of the connector is needed (e.g. Harness Drawing, Wiring Diagram). This visual representation is often distributed as an SVG-Symbol. If there is no link between the information in the VEC and the visual representation, the information can only be used in a limited way. For more advanced use cases it is necessary to know which element in the VEC (e.g. a Cavity) is represented by which graphical element in the SVG (e.g. a square).

In detail the following requirements must be satisfied:

1. It must be possible to create a mapping between any kind of information in the VEC and elements in an external data source.
1. If the VEC is mapped with some external information, then it must be still possible to read both formats independently (without using the link). E.g. if VEC is linked with an SVG, it must be still possible to read the VEC, without interpreting the SVG and it must be still possible to read SVG with an appropriate viewer, without knowing about the VEC.
1. The used mapping mechanism must not require any structural information about the described data outside of the VEC. Master and source of this kind of data is the VEC. This means for example if a VEC should be linked to SVG it must not be necessary that the SVG complies with a defined structure and has to use certain elements for the representation of its information.
1. The mapping mechanism must be usable for different types of formats. However not all formats are suitable to be used for a mapping. At least they must be structured in some way and elements must be identifiable (e.g. JPEG is not appropriate for such mapping mechanism).
1. The mapping must be standardized, in order to allow an exchange of the mapping information between different systems.

## Tracking of changes to the digital representation of documents

The VEC data format specification must provide a concept to detect / track changes to digital representation of a document. There are cases where the digital content of a document within the VEC changes, even if the PDM relevant information remains unchanged (e.g. the document itself has not been republished, but changes to the exporting system resulted in content changes).

## Extendable Enumerations

The data model of the VEC must support extendable and fixed enumerations (open & closed). For closed enumerations all possible literals are known at the time of the definition of the VEC. For open enumerations some literals are known (which should be standardized), but new literals might emerge in the future. This is often the case, when the literals relate to technical aspects. With new innovations in technology, new literals might be required and shall not require a new version of the VEC schema.

In detail the following requirements must be satisfied:

1. Closed lists of enumeration values have to be supported.
1. Open lists of enumeration values have to be supported.
1. The VEC UML model shall be the single source for documenting open and closed enumerations.
1. The concept shall be supported in the XML schema, too.
1. It shall be possible to validate closed list values against the XML schema
1. It shall be possible to validate the pre-defined open list values against a specific XML schema
