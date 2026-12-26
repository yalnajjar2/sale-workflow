
===============================
Sale purchase stock auto cancel
===============================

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
