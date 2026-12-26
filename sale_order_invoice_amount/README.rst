
=========================
Sale Order Invoice Amount
=========================

This module adds the ``amount_invoiced`` and ``amount_to_invoice``
fields to the sale order views:

- In the form view, those fields are added in the tax totals summary,
  above the total order amount.
- In the list view, the fields are added as user optional fields.

**Table of contents**

.. contents::
   :local:

Known issues / Roadmap
======================

In version 17 of this module and earlier ones, the ``amount_invoiced``
and ``amount_to_invoice`` fields were added to the sale order model as
new computed fields.

Since version 18, these fields are provided directly by Odoo, but they
remain hidden in the interface, so this module now focuses on displaying
them in the sale order views.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
