---
title: "Topology and Geometry"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 50}}
weight: 705
---

## Topology

The VEC shall allow the description of the topology of a wiring harness by nodes (without coordinates) and directed segments between them, including properties of the segments such as length and cross section area.

The topology is the interrelating element between 2D and 3D views. It shall be possible to describe it stand-alone as well as in combination with placements and geometry views.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}})*

## Partitioning and Mapping of Topology

The VEC shall provide concepts

- to partition or group a topology,
- to map or embed one topology into another, e.g. the topology of a part into the topology of the wiring harness that contains it,
- to express that the topologies of several instances follow the same product definition, e.g. of a harness that is used in the left and the right rear door.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}}), [UC5.1]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc51-exchange-of-all-wiring-harnesses-of-a-vehicle-together" >}})*

## Placement

The VEC shall allow the description of the location of components on the topology. This applies to concrete components as well as to placeholders for components that are not yet defined or that represent configuration dependent alternatives.

A placement is defined either by one or more reference points (e.g. of a cable channel) or by a route (e.g. of a taping). If placements overlap, it shall be possible to specify the layering.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}})*

## Hierarchical Structuring

The VEC shall allow the definition of hierarchically structured segments, for cases where the inner structure of a segment is relevant. For example, some wires are taped together with another group of wires in a tube, and a fixing is placed around all of them.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}})*

## Topology Zones

The VEC shall allow the assignment of topology nodes and segments to zones with specific properties or requirements, e.g. hot areas, wet areas or crash zones. A segment can be partially inside a zone.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}}), [UC5.2]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc52-exchange-of-wiring-harness-data-together-with-its-different-geometrical-views-eg-3d-mounting-position-form-board" >}})*

## Dimensions and Tolerances

The VEC shall allow the definition of dimensions between two locations on the topology, measured along the centre line. The locations can be topology nodes or the reference points of a placement, including the start and end points of a route.

If there is more than one path between the locations, it shall be possible to specify the relevant path. For each dimension, it shall be possible to specify a nominal value as well as an upper and a lower boundary as tolerance.

*Use cases: [UC3.1]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc31-exchange-of-topology-and-relating-part-placement-information" >}}), [UC3.2]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc32-exchange-of-2d-harness-drawing-data" >}})*

## Geometry Views

The VEC shall allow the description of the same topology in several geometry views:

- 3D views, which normally show the target installation of the wiring harness,
- 2D views, which normally represent a dimensional drawing.

Each view element that is relevant for the topology shall refer unambiguously to its counterpart in the topology.

It shall be possible to divide a geometry view into partitions and to use a partition in several geometry views. For example, the drawings for a left-hand and a right-hand drive vehicle share the partition for the rear.

*Use cases: [UC3.2]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc32-exchange-of-2d-harness-drawing-data" >}}), [UC3.3]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc33-exchange-of-3d-wiring-harness-geometry-data" >}}), [UC5.2]({{< relref "/specifications/vec/recommendation/use-cases/uc5-integrated-vehicle-network#uc52-exchange-of-wiring-harness-data-together-with-its-different-geometrical-views-eg-3d-mounting-position-form-board" >}})*

## 3D View

The VEC shall allow the description of 3D views without further external documents (e.g. 3D-PDF). This includes

- nodes with their 3D coordinates,
- segments with their start and end node, the tangent vectors at these nodes and the centre line (B-spline),
- the position and orientation of components, including placeholders for components.

It shall be possible to assign further details of a segment, such as length and cross section area, unambiguously by the related topology.

The position and orientation in the 3D view supplement the [Placement]({{< relref "/specifications/vec/recommendation/requirements/geometry-topology#placement" >}}). The placement is based on the topology without coordinates and can only describe locations along the centre line. It can neither express the radial orientation of a component nor a translation between the bundle position point and the origin of the component.

*Use cases: [UC3.3]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc33-exchange-of-3d-wiring-harness-geometry-data" >}})*

## 2D View

The VEC shall allow the description of basic 2D views without further external documents (e.g. SVG). This includes

- nodes with their 2D coordinates and, optionally, a reference to a sheet,
- segments with their start and end node and a rough definition of the connecting line,
- the position and orientation of view items that represent components, including placeholders for components.

*Use cases: [UC3.2]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data#uc32-exchange-of-2d-harness-drawing-data" >}})*

## Variance Information

It shall be possible to assign variant configuration terms at least to the following elements, see [Variance Information]({{< relref "/specifications/vec/recommendation/requirements/variance" >}}):

- nodes and segments of topology and geometry,
- components, including placeholders for components,
- placements and dimensions,
- partitions of a geometry view.

*Use cases: [UC3]({{< relref "/specifications/vec/recommendation/use-cases/uc3-exchange-of-geometry-data" >}})*
