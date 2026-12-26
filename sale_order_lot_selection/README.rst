
========================
Sale Order Lot Selection
========================

This module allows you to select a lot number on sale order line. This
selected lot number will be the one delivered to the Customer.

**Table of contents**

.. contents::
   :local:

Usage
=====

- Create/edit a product and set traceability by 'By Lots' option.

- Create a new lot number and assign product.

- Update quantity for that product and assign lot number.

- Go to Sales > Orders > Quotations.

- Create a new quotation and add recently above configured product.

- Select lot number and confirm it.

- Delivery order will reserve the lot when available

- If the "Exclude pending orders from the lot selection" option is
  selected in Sales > Configuration > Product Catalog, serials defined
  in pending orders will be excluded.

Known issues / Roadmap
======================

Block sale order validation on confirmation if the selected lot has been
removed of this module Indeed nobody seems to know what it had been
implemented on early versions and it is really blocking other generic
use case. One may want to validate a sale order restricting it to a lot
that will be produced for instance and does not exist yet.

This feature may be easyly put it back, in a separated module, if a use
case requires it. The removal of this feature was made on this commit :
3234b2ccccf1dffafbe0a8fa8efaaea44f2e47ef.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
