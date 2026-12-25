
=========================
Sale Product Multiple Qty
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:ee06e41eadde1c7342003f153839c7c12e8f1bc3be7082747c2ee1b3e4078a68
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Sales Product Multiple Quantity
===============================

This module adds a **Sales Multiple** unit of measure on products.

When a Sales Multiple is set, sales order line quantities entered in the
sale order form are proposed **rounded UP** to the nearest multiple of
the selected unit of measure. This is useful for products that must be
sold in fixed pack sizes (boxes, bundles, pallets, etc.).

The rounding is performed by converting the entered quantity to the
Sales Multiple UoM, rounding the number of packs **UP**, and converting
the result back to the order line UoM.

For example, with a Sales Multiple of *Pack of 100*:

- ordering 15 packs of 5 units (75 units) is rounded to 20 packs (100
  units);
- ordering 55 packs of 5 units (275 units) is rounded to 60 packs (300
  units).

For UoMs that share *Unit(s)* as common reference, the proposed sale
quantity is kept as an integer count of the sale order line UoM. For
dimensional UoMs, such as kilograms or meters, fractional rounded
quantities are preserved.

The rounding is intentionally limited to the sale order form.
Programmatic values written through imports, RPC calls, or custom code
are not automatically changed by this module.

**Table of contents**

.. contents::
   :local:

Usage
=====

Usage
=====

To use this module:

1. Create one or more UoMs that represent the sales multiples you want
   to sell by (for example, *Pack of 100*).
2. On the product form, set the **Sales Multiple** field to the desired
   UoM.
3. In the sale order form, select the product and enter a line quantity.
4. The entered quantity is proposed **rounded UP** to the nearest valid
   multiple.

If no Sales Multiple is set on the product, no rounding is applied.

For UoMs based on *Unit(s)*, the proposed quantity is rounded up to an
integer count of the sale order line UoM. For dimensional UoMs,
fractional quantities can be proposed.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
