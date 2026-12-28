---
title: "Handling of Identifiers"
type: specs
menu: {vec-recommendation: {parent: general-guidelines, weight: 10}}
weight: 401
---

The VEC and its XML Schema offer different concepts for the identification of model elements addressing certain requirements and those shall be used accordingly.

## Id Attributes

All *xs:complexType* define an id-Attribute with the type *xs:ID*. These are technical ids that are necessary for the referencing mechanism of the VEC within a single XML file. The semantics, constraints and requirements are defined by the XML Standard and XML Schema itself. These ids do not have any significance outside a VEC file.

## Identification-Elements

Many types defined by the VEC have an “Identification” sub element (E.g. the *PartOccurrence*). This is meant to be a semantic identifier of the object represented by the VEC element. The following rules apply to those identifiers:

1. The expectations defined in the documentation of the VEC model of the corresponding attribute shall be ensured.
1. The identifications shall be unique for a certain element type, at least within its context element. In other words, the VEC model and its representation as XML Schema is a hierarchical data model. That means, that an identification shall be at least unique within its direct parent element (e.g. the identification of a *HousingComponent* shall be unique within its *EEComponentSpecification.*
1. Two elements of different types can have the same *Identification*. However, this is only recommended, when the two VEC elements represent the same domain entity from different points of view, otherwise this shall be avoided as far as possible.
1. In general, it is recommended to keep the *Identifications* stable over the time. This means, that if an object is exported multiple times the *Identification* of it should be the same. However, this is not possible in all cases, for all processes and all tools. Therefore, a process and / or tool creating VEC files should describe for all elements, under which conditions *Identifications* are stable or new ones are created.

## AliasIdentifications

Certain elements have the possibility to define AliasIdentifications in addition to their unique identifications. These are identifiers of the object in a different scope, system or process. One use case of this kind of ids is the creation of traceability links.

Examples for usages of the AliasIdentification are:

- The identifier of a connector in the electrological process (with geometric variants)
- The identifier of a node or segment in a MCAD tool
- An assigned UUID of an element.
