
============================
Sale Force Invoiced Quantity
============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:acd48ae1e77d70954c23f0cd6e0934f55d60c3042d51870e0175ea353c77b3f1
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module add a new "Force Invoiced" field to sales order lines. This
field is used as modifier when computing quantity to be invoiced.

Current behaviour:

- quantity to invoice = delivered - invoiced

and

- quantity to invoice = product quantity - invoiced

Implemented behaviour:

- quantity to invoice = delivered - invoiced - force invoiced quantity

and

- quantity to invoice = product quantity - invoiced - force invoiced
  quantity

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

This module implements additional featured for the `Sale Force
module.

It covers the following scenarios:

- A customer disputes quantities to be invoiced for, after the products
  have been delivered to her/him, and you agree to deduct some amount
  from the one to be invoiced.
- You would like to fix some issues with quantities invoiced cause by
  incorrect data entry.

Configuration
=============

No configuration is required.

Usage
=====

Open a sales order and add an amount into the "Force Invoiced Quantity"
field. Amount to invoice will be adjusted accordingly. This field is
optional so you can hide it if you don't need it.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
