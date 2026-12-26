
================================
Sale purchase stock auto confirm
================================

This module adds a company-level option to automatically confirm
purchase orders generated from sale orders (by Dropship or MTO rules).

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

In some cases, a sale order can automatically generate a purchase order
when the products use a Dropship or MTO logistic route, and the user
expects these purchase orders to be confirmed automatically.

Usage
=====

- Go to ``Sales > Configuration > Settings``.
- Search and enable the option ``POs Auto Validation``.
- Create a sale order and add a line with a product that uses the MTO or
  Dropship route.
- Confirm the sale order.

The generated purchase order must be confirmed automatically.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
