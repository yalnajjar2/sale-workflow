
============================
Sale Order Amount to Invoice
============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:2f1582d8ca58f6a3d223cbeaf1a73643ffecf7228b704633b5689944f4e39b28
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds "Amount to Invoice" for quotations/sales orders. It is
displayed:

- In order lines. You need to show this field because it's hidden by
  default
- In the quotation form view
- In the quotation list view. You need to show this field because it's
  hidden by default

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

Sometimes you would like to see total amount to invoice for all your
sales orders.

Configuration
=============

No configuration is required.

Usage
=====

You need to click the list view setting (the last column in the list
view) and enable "Amount to Invoice" to show this filed in the list
view. Same thing for the quotation order lines.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
