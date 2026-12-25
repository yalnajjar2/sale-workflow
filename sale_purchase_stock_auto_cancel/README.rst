
===============================
Sale purchase stock auto cancel
===============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:ba9675925dd6ad62e7c8f63c3b09becebe1f784abb626401d28b322ceb6ea9d4
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a company-level option to automatically cancel purchase
orders generated from sales orders (through Dropship or MTO rules) when
the corresponding sales order is canceled.

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

In some cases, a sales order can automatically generate a purchase order
when the products use a Dropship or MTO logistics route. If the original
sales order is canceled, users expect these purchase orders to be
canceled automatically.

Usage
=====

- Go to ``Sales > Configuration > Settings``.
- Search and enable the option ``POs Auto Cancelation``.
- Create a sale order and add a line with a product that uses the MTO or
  Dropship route.
- Confirm the sale order.
- A new purchase order is created.
- Cancel the sales order. The purchase order will be canceled
  automatically as well.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
