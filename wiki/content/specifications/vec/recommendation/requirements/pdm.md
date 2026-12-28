---
title: "PDM Information"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 10}}
weight: 701
---

In the context of this Recommendation, an item is either a part or a document. Requirements on items apply to both.

## Project Reference

The VEC shall allow a reference from a part version to a project or a model series. The reference states for which project or model series the part has been or is going to be developed.

*Use cases: [UC1.2]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc12-exchange-of-components-data-part-master-data-with-focus-on-meta-data" >}})*

## Part Usage Constraints

The VEC shall allow the definition of constraints on the permitted usage of a part version. The constraints are optional and independent of the approval information. They can address

- the vehicle, e.g. the project or model series, the derivative or the model,
- the technical equipment, e.g. by option codes,
- the time, either absolute or related to a construction phase, a model year or serial numbers,
- the point of use in the electric system.

*Use cases: [UC1.2]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc12-exchange-of-components-data-part-master-data-with-focus-on-meta-data" >}})*

## Approval Information

The VEC shall allow the description of the approval status of an item version. The status values "not yet approved", "approved" and "withdrawn" are agreed across companies. It shall be possible to use additional company specific values.

It shall be possible to describe the details of an approval: its identification, the person who approved the item (name, company and department) and the date.

*Use cases: [UC1.2]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc12-exchange-of-components-data-part-master-data-with-focus-on-meta-data" >}})*

## Change History

The VEC shall allow the description of the complete change history of an item. This includes

- the creation of the item, with the person (name, company and department) and the date,
- the versions of the item and their direct predecessors (by item number and version), distinguished by the type of the relationship ("derivation" or "sequence"),
- the changes in comparison to the direct predecessors, with an informal description, a label (relevant for drawings), the date, the responsible designer, the approver, the related change requests and the related change order.

It shall be possible to exchange the change history separately, without any further technical details.

*Use cases: [UC1.2]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc12-exchange-of-components-data-part-master-data-with-focus-on-meta-data" >}}), [UC4.3]({{< relref "/specifications/vec/recommendation/use-cases/uc4-exchange-of-wiring-harness-data#uc43-exchange-of-complete-150-wiring-harness-data" >}})*

## Conformance with Requirements

The VEC shall allow an explicit statement about the conformity or non-conformity of a part with certain requirements or specifications.

Examples:

- Type examinations
- Suitability for certain areas of application or manufacturing methods

*Use cases: [UC1.1]({{< relref "/specifications/vec/recommendation/use-cases/uc1-exchange-of-components-data-part-master-data#uc11-exchange-of-components-data-part-master-data-with-focus-on-their-technical-features" >}})*

## External References

The VEC shall allow references from a part to documents by document number and version. Such references can normally be resolved over a period of several years, in contrast to a file path and file name.

In addition, it shall be possible to refer explicitly from selected elements to external files, e.g. to files with graphical installation instructions.

*Use cases: all*

## Correlation of VEC Files

The VEC shall provide a transparent concept that allows a system to determine unambiguously how the contents of two VEC files, received at different times, are correlated. It shall be possible to recognise

- no correlation,
- an extension of information,
- changes.

*Use cases: all*

## Baselines

The VEC shall provide a concept to group versioned items to a valid baseline.

*Use cases: all*
