---
title: "Compatibility to preceding versions"
type: specs
menu: {vec-recommendation: {parent: general, weight: 40}}
weight: 104
---

Version 1.2 is an extension of version 1.1. Model changes and extensions are guided by the fundamental principle of keeping already implemented concepts downward compatible as far as possible. However, this was not possible in all cases.

Compatibility is defined in the context of this document as the possibility that XML documents created for version 1.1 are still (schema) valid version 1.2 documents. In that sense, incompatible changes will result in schema validation errors if the version 1.1 file uses the affected model elements. Such changes are listed in Chapter [1.3]({{< relref "/specifications/vec/recommendation/general/changes" >}}) explicitly.

Additionally, version 1.2 introduces a large amount of open enumerations. As this reduces the degree of freedom in the model it is very likely that version 1.1 VEC files will not validate against the 1.2 strict schema.

Other changes that might be interpreted as incompatible, even without producing schema validation errors, are all improved or clarified documentations, as it might occur that earlier interpretations are now explicitly invalid model interpretations.

All VEC implementations that currently use custom properties for elements that have now (introduced with this version) explicit concepts should be changed accordingly.
