---
title: VEC Recommendation (PSI 21 / VDA 4968)
linktitle: Overview
type: specs
toc: false
date: 2026-12-23
draft: false
outputs:
  - html
  - wordsource

# Title page and page footer of the generated document (see tools/recommendation-docx)
document:
  title: Vehicle Electric Container (VEC)
  version: "1.2"
  status: For publication
  date: 2020-06-01

links:
  - icon_pack: fas
    icon: file-pdf
    name: PSI21 prostep ivip Recommendation VEC V1.2 (official publication, June 2020)
    url: https://www.prostep.org/shop/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=psi_21&ai%5Bd_pos%5D=
  - icon_pack: far
    icon: folder-open
    name: VEC Online Model Description V1.2.0 (chapter 5 and Appendix B of the recommendation)
    url: /specifications/vec/v120
  - icon_pack: far
    icon: folder-open
    name: VEC Implementation Guidelines
    url: /specifications/vec/guidelines

cascade:
  specification: VEC
  documentType: Recommendation
  date: 2020-06-01   # publication of the recommendation, for pages without own date
  # Page footer: terms of the recommendation instead of the CC license of the ECAD-WIKI
  copyright:
    notice: "© prostep ivip Association / VDA. All rights reserved. This VDA/PSI Recommendation may be duplicated and distributed unchanged. It is not permitted to change or edit it."
    license:
      type: none

menu:
  vec-recommendation:
    identifier: index
    weight: 1
weight: 1
---

This section is an online reprint of the latest published VEC Recommendation: PSI 21 / VDA 4968
"Vehicle Electric Container (VEC)", Version 1.2 (3rd edition, June 2020).

<!--more-->

{{% callout warning %}}
The reprint is provided for ease of use only. In case of doubt, the
[officially published recommendation](https://www.prostep.org/shop/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=psi_21&ai%5Bd_pos%5D=)
is authoritative. This applies to the current and to all future versions.
{{% /callout %}}

## Purpose

The recommendation describes the objectives of the VEC, the use cases it supports and the
requirements it fulfils. Having it in the ECAD-WIKI makes this information easier to access
and to find, and allows cross-references between the recommendation, the model documentation
and the Implementation Guidelines.

## What is Included

The reprint contains chapters 1 to 4 and the glossary (Appendix A) of the recommendation. The
model description with its diagrams (chapter 5) and the class documentation (Appendix B) are not
repeated here, because the ECAD-WIKI has dedicated places for them:

| Information | Where to find it |
|---|---|
| Objectives, use cases and requirements | This section |
| Model description and classes as published with the recommendation | [VEC Version 1.2.0]({{< relref "/specifications/vec/v120" >}}) |
| Model description, classes and schemas of the current version | [All VEC versions]({{< relref "/specifications/vec" >}}) |
| How to apply the VEC | [Implementation Guidelines]({{< relref "/specifications/vec/guidelines" >}}) |

The text reflects the state of June 2020. The model has been developed further since then. The
topics of chapter 4 ([General Guidelines]({{< relref "/specifications/vec/recommendation/general-guidelines" >}}))
are continued in the [Implementation Guidelines]({{< relref "/specifications/vec/guidelines/general" >}}),
which can differ from the text published in 2020.

## Outlook: Version 2.0

Version 2.0 of the recommendation is currently in preparation, based on the text in this section.
It will focus on the overall picture, the use cases, the requirements and the concepts of the VEC.
It will no longer contain the model description and the guidelines: both are updated more
frequently than the recommendation and are published separately in the ECAD-WIKI. When Version 2.0
is published, it will replace the text in this section.
