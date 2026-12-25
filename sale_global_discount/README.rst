
====================
Sale Global Discount
====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:00d11c94c4777bfcd469d5ff7c16d819d84334db27561d7c80d0eaaf548e0505
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Apply global financial discounts to sales that will be transmited to
invoices and accounting.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure this module please refer to configure section of the
base_global_discount module.

Usage
=====

To use this module, you need to:

1. See usage section of the base_global_discount module.
2. Create a new sale order and choose a partner.
3. If the partner has customer global discounts set, those will be
   applied to the order by default.
4. Otherwise, you can set them manually from the header of the sale
   order.
5. In the order footer, you can see the computed discounts.
6. When you create an invoice from the order, the proper global
   discounts will be applied on it.

Known issues / Roadmap
======================

- Not all the taxes combination can be compatible with global discounts.
  An error is raised in that cases.
- Currently, taxes in invoice lines are mandatory with global discounts.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
