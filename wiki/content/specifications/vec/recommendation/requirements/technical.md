---
title: "Technical Requirements"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 80}}
weight: 708
---

The requirements in this section apply to all areas of the VEC and to all use cases.

## Data Format

The VEC shall provide an XML based data format, including an XML schema definition. The XML schema shall define a Unicode encoding, in order to enable the exchange of special characters.

## Binding the VEC with External Models and Formats

In many use cases, the information in a VEC is related to elements outside of the VEC. This relationship is often relevant for downstream participants in the process and should be preserved. An integration of the external information into the VEC is not satisfying in many cases, because it is not within the central scope of the VEC or because other established standards exist for it. Examples of such information are visual representations (3D models, wiring diagrams, component symbols, drawings) and requirements.

Example: the part master data of a connector is described in the VEC in a structured way, e.g. its cavities and their technical properties. For a harness drawing or a wiring diagram, a visual representation is needed in addition, which is often distributed as an SVG symbol. For advanced use cases, it is necessary to know which element in the VEC (e.g. a cavity) is represented by which graphical element in the SVG (e.g. a square).

The VEC shall provide a concept for the mapping between information in the VEC and information in external formats:

1. It shall be possible to create a mapping between any kind of information in the VEC and elements in an external data source.
1. It shall still be possible to read both formats independently, without using the mapping. For example, a viewer can display an SVG without knowing about the VEC.
1. The mapping mechanism shall not require any structural information about the described data outside of the VEC. Master and source of this kind of data is the VEC. For example, it shall not be necessary that an SVG complies with a defined structure or uses certain elements.
1. The mapping mechanism shall be usable for different types of formats. The formats have to be structured and their elements have to be identifiable. For example, JPEG is not appropriate.
1. The mapping shall be standardised, in order to allow its exchange between different systems.

## Tracking of Changes to the Digital Representation of Documents

The VEC shall provide a concept to detect and track changes to the digital representation of a document. The digital content of a document in the VEC can change even if its PDM information remains unchanged, e.g. if the document has not been republished, but a change of the exporting system results in different content.

## Extendable Enumerations

The VEC shall support closed and open enumerations. For closed enumerations, all possible literals are known at the time of the definition of the VEC. For open enumerations, some literals are known and should be standardised, but new literals can emerge in the future, e.g. as a result of technical innovations. New literals shall not require a new version of the VEC schema.

1. Closed and open enumerations shall be supported in the information model as well as in the XML schema.
1. The UML model of the VEC shall be the single source for the documentation of closed and open enumerations.
1. It shall be possible to validate the values of closed enumerations against the XML schema.
1. It shall be possible to validate the values of open enumerations against the predefined literals with a specific XML schema.
