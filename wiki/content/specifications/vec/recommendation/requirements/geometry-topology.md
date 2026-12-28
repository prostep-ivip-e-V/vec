---
title: "Additional requirements out of the geometry/topology perspective"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 50}}
weight: 705
---

## Topology

The VEC data format specification must have a concept to describe topology. This concept must consider

- Topology nodes (without coordinates)
- Directed topology segments which are related to the topology nodes
- Further data like segment length and segment cross section area

The topology concept must be designed as the interrelating element between 2D and 3D views.

The topology concept must enable a stand-alone description of topology information as well as a description in combination with relating part placement information and geometry views (2D and/or 3D).

## Partitioning and mapping of topology

The VEC data format specification must have a partitioning respectively grouping concept for topology.

Furthermore, the topology concept must have a mechanism to describe mappings respectively topology embeddings. This can be relevant e.g. for a part with an own topology specification being integrated into the topology of a wiring harness.

A harness definition including topology might be used twice in the vehicle (e.g. left and right rear door). The topology concept must have a mechanism to express that the topology of both wiring harness instances obeys the same product definition.

## Placement

The VEC data format specification must have a placement concept which allows the description where part instances or part usages (a kind of placeholder for a concrete part instance respectively a set of concrete part instances representing configuration dependent alternatives) are located on the topology. The placement concept must consider placements that are either defined by one or more reference points (e.g. for the placement of a cable channel) or a dedicated route (e.g. for the placement definition of a winding). In case of overlaps the required layering must be able to be specified.

## Hierarchical Structuring

The VEC data format specification must have a concept which allows the definition of hierarchically structured segments. There are areas of application where the inner structure of a segment matters (e.g. some wires are taped together with another group of wires that are placed in a tube and around all of them a fixing is placed).

## Topology zones

The VEC data format specification must have a concept to assign topology nodes and segments to specific zones that can be associated with properties or requirements (e.g. hot or wet areas, crash zones). It is possible that segments are not completely in or out of zones.

## Dimensioning and tolerance specification

The VEC data format specification must have a concept which allows explicit dimension definitions between in each case two dedicated locations on the topology (specifying the length of the centre line). For this, it must be possible to address the following elements as dimension anchor points:

- Topology nodes
- The reference points that are used for the placement specification of part instance or a part usage. This includes the start and end points of routes<br>(e.g. taping routes) as well.

In case of dimensions between two anchor points which allow ambiguous route interpretations (because of two or more possible paths) the required path must be able to be specified.

Each dimension definition must offer the possibility to specify a nominal value as well as an upper and lower boundary as tolerance specification.

## General requirements concerning geometry views

The VEC data format specification must have a geometry view concept. The same topology must be able to be described in several geometric views. This includes

- 3D views (which normally show the target-installation of the wiring harness)
- 2D views (which normally present a dimensional drawing)

The geometry view concept must allow each topology relevant view element to unambiguously relate to its corresponding topology counterpart element.

Analogously for topology, the VEC geometry view concept must include a partitioning concept. This means the description of a geometry view must be able to be separated in several partitions. At the same time, it must be possible for each of these partitions to be referred by several geometry views. An example use case for the latter could be one 2D drawing for a right-hand-drive vehicle and another 2D drawing for a left-hand-drive car referring (which means sharing) the same partition for the elements that belong to the rear.

## 3D view

The VEC geometry view concept must enable the description of 3D views of wiring harnesses without further external documents (e.g. 3D-PDF). The following information must be able to be described:

- 3D geometry nodes together with their 3D-coordinates (e.g. the coordinates addressing the target-installation of the wiring harness)
- 3D geometry segments each referring their start- and end 3D geometry node, the tangent vectors at these nodes and the definition of the centre line (BSpline). Further details (segment length and cross section area) must be able to be unambiguously assigned in combination with a related topology description.
- Position and orientation of part instances or part usages (connector housings, fixings, …). Note: As the required placement concept as specified in chapter [Placement]({{< relref "/specifications/vec/recommendation/requirements/geometry-topology#placement" >}}) is demanded to be based on the coordinates-less topology information it can only describe axial information which means placements in relation to the centre line. This means the placement concept will be neither capable to express radial orientation information of placed parts nor translations between bundle position point and the origin of the placed element.

## 2D view

The VEC geometry view concept must enable the description of basic 2D views of wiring harnesses without further external documents (e.g. SVG). The following information must be able to be described:

- 2D geometry nodes together with their 2D-coordinates and optionally a sheet reference
- 2D geometry segments each referring their start- and end 2D geometry node and giving a rough definition of the connecting line
- Position and orientation of part instances or part usages representing view items

## Extra requirements addressing variance information

Out of the topology/geometry perspective, at least the following elements must be able to express variance dependency by referring to a certain variant configuration term

- Topology and geometry nodes and segments
- Part instances and part usages
- Placement and dimension specifications
- In case of a geometry view divided into partitions each of those partitions
