
================================
Sale order line hidden in report
================================

This module allows to hide some order lines from the reports and portal
views that the final customer has access to.

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

In some ocassions the salesman wants to hide some info that's no
relevant for the customer but that it's needed for other documents
(delivery info, pack items, etc.) as they don't want to disclose some
strategic data to the competence.

Usage
=====

To hide sale lines from the report:

- Go to a sales order/quotation/invoice and create some lines with price
  equal to 0.
- In the lines, click on the column selector to reveal the *Display in
  report* column.
- Toggle it on or off depending on your will.
- Go to the portal view: you won't see those hidden lines.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
