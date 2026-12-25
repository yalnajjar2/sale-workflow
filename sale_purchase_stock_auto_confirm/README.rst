
================================
Sale purchase stock auto confirm
================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:2844a6333bc6402da508850e10dfc96c638f2c381f79db8f89fdbade3f83940e
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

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
