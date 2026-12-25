
=========================
Sale Stock Secondary Unit
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:1cd29f6a7cf76f193043f3daf3e9345f8aa8c35ac4bb64f3fc936a863104314f
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of stock secondary unit module and
sale_order_secondary_unit to allow copy secondary sale data to stock
move when a sale order is confirmed.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module you need to:

1. Go to a *Product > General Information tab*.
2. Create any record in "Secondary unit of measure".
3. Set the conversion factor.
4. Go to *Sale > Quotation* and create a sale order with this product.
5. Confirm the sale order.
6. Go to picking from this sale order, you will see secondary unit
   information.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
