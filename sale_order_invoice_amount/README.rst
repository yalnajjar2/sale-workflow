
=========================
Sale Order Invoice Amount
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:db66e9646cddfbe626d3a1e74a5ce3e3f0d48a6bfaf7cbffe691a345e1b3988d
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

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
