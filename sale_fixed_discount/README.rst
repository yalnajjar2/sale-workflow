
===================
Sale Fixed Discount
===================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:769388b1bf964fb8aa11e8a13d65fbabeb4d30731501c817873c6fc4a9248078
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of Sales to allow you to apply
fixed amount discount at sales order line level.

The module also extends the sales order report to show fixed discount.

**Table of contents**

.. contents::
   :local:

Installation
============

This module depends on module 'account_invoice_fixed_discount',
available in

Configuration
=============

To configure this module, you need to:

1. Go to *Sales > Configuration > Settings*.
2. In the *Pricing* section select *Discounts* option to grant discounts
   on sales order lines.

Usage
=====

To use this module, you need to:

1. Go to *Sales*.
2. Create a Sales Order and specify the type of discount and
   fixed/percent discount in a line.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
