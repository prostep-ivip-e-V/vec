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
  version: "2.0"
  status: Working Draft
  # date: date of the edition; default: date of the build

links:
  - icon_pack: fas
    icon: file-pdf
    name: PSI21 prostep ivip Recommendation VEC V1.2 (latest official publication, June 2020)
    url: https://www.prostep.org/shop/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=psi_21&ai%5Bd_pos%5D=
  - icon_pack: far
    icon: folder-open
    name: VEC versions and model documentation
    url: /specifications/vec
  - icon_pack: far
    icon: folder-open
    name: VEC Implementation Guidelines
    url: /specifications/vec/guidelines

cascade:
  specification: VEC
  documentType: Recommendation
  date: 2026-12-28   # start of the working draft, for pages without own date; to be replaced by the publication date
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

{{% callout warning %}}
**Working draft of Version 2.0.** This is not the published recommendation. The latest published
version is Version 1.2 (3rd edition, June 2020), see the
[official publication](https://www.prostep.org/shop/detail?ai%5Baction%5D=detail&ai%5Bcontroller%5D=Catalog&ai%5Bd_name%5D=psi_21&ai%5Bd_pos%5D=).
{{% /callout %}}

The VEC Recommendation (PSI 21 / VDA 4968) describes the overall picture of the Vehicle Electric
Container: its scope, the use cases and requirements it addresses, the principles of its product
model, and the framework for the separately published parts of the VEC.

It does not contain the model description and the guidelines. The model is published per version
in the [model documentation]({{< relref "/specifications/vec" >}}), its application is described
in the [Implementation Guidelines]({{< relref "/specifications/vec/guidelines" >}}).
