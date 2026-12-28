---
title: "Requirements in the PDM context / addressing PDM data"
type: specs
menu: {vec-recommendation: {parent: requirements, weight: 10}}
weight: 301
---

## Project reference

Each part / part version description (not part instance description) must be able to express a project reference respectively a special model series reference. The reference is meant to specify the project respectively the model series for which the part has been / is going to be developed.

## Part Usage Constraints

Each part / part version description must be able to optionally express one or more dedicated constraints about the permitted usage of that part. These constraints are meant to be independent of approval information and can address the following aspects

- Vehicle
   - Vehicle project / model series (CarClassificationLevel2)
   - Vehicle derivative (CarClassificationLevel3)
   - Vehicle model (CarClassificationLevel4)
- Technical Equipment (by option code, e.g. country code, for special-purpose vehicles)
- Time constraints
   - Absolute time constraints
   - Constraints addressing the construction phase / model year
   - Constraints addressing the serial number
- Point of use in the context of the electric system

## Approval information (stating a general permission for use)

For each item / item version (item: part or document), the VEC data format specification must have a concept to optionally express the status of approval. The following values are cross-company agreed:

- NotYetApproved
- Approved
- Withdrawn

Beyond that, the VEC data format specification must have a concept to cope with company specific values concerning the approval level. Finally, the VEC data format specification must have a concept to express further details of a certain approval

- A certain identification
- The person (name, company and department) who approved the part
- The date of approval

## Change history

For each item / item version (item: part or document), the VEC data format specification must be able to express the complete change history. This addresses the following aspects

- Creation information
   - The person (name, company and department) who created the item
   - The creation date
- Version / Version history information
   - The version index of each item version
   - The direct predecessor item versions (by item number and item version) regarding the two agreed item version types “Derivation” and “Sequence”
- Change information
   - The one or more change descriptions each specifying one or more of the following aspects
      - The description of an actual change in comparison to the direct predecessor-version(s) in an informal way
      - A certain label (relevant for drawings)
      - The change date
      - The responsible designer
      - The related change order
      - The related change requests
      - The approver of the change

Note: The VEC data format specification must have a concept to express change history information as specified completely in separate which means without any further technical details.

## Conformance with Requirements

The VEC data format specification must have a concept to express conformity (or non-conformity) of parts with certain requirements or specifications. There are various use cases where parts / components are qualified against specific requirements or specifications (e.g. type-examinations, suitability for certain areas of application or manufacturing methods). The result is an explicit statement about the conformity (or non-conformity) of the component.

## External References

For each part the VEC must be able to specify a document reference (by referring document number and version). Normally, such references can be resolved over a period of several years (which is better than a combination of a file path and file name).

In addition, for selective content/elements the VEC must be able to explicitly refer to external files. This can be helpful e.g. for files containing graphically represented installation instructions.

## VEC file-spanning correlations

The VEC data format specification must have a transparent concept that makes it easy for analysing tools to unambiguously calculate correlations between one VEC file (received at a time A) and another VEC file (received at a different time B). Thereby, the following types of correlation are required to be recognisable:

- No correlation
- Extension of information
- Changes

## Baselines

The VEC data format specification must have a concept to group versioned elements (parts & documents) to a valid baseline.
