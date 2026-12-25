
===========================
Sale Order General Discount
===========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:4ecb8e503a50bdb455e0afaf4db597e731d417d612828a29f59b13629af493db
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module allows to set a general discount in a sales order. This
general discount is set to each line order in the standard discount
field.

You can configure:

- a default general discount on customers
- On each product define if general discount is applied

**Table of contents**

.. contents::
   :local:

Installation
============

You need to install sale_management module for accessing the needed
menus.

Usage
=====

To use this module, you need to:

1. Create a sale order and set a discount, this discount will be set in
   all lines.
2. You can set a discount in a partner.
3. On product you can define if you apply general discount on sale order
   line linked to that product


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
