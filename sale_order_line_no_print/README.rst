
================================
Sale order line hidden in report
================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:9dcc432f6098fb4eed9001189652411aa9a99839dd746e9952382dcd20cecb35
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module allows to hide some order lines from the reports and portal
views that the final customer has access to.

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

In some ocassions the salesman wants to hide some info that's no
relevant for the customer but that it's needed for other documents
(delivery info, pack items, etc.) as they don't want to disclose some
strategic data to the competence.

Usage
=====

To hide sale lines from the report:

- Go to a sales order/quotation/invoice and create some lines with price
  equal to 0.
- In the lines, click on the column selector to reveal the *Display in
  report* column.
- Toggle it on or off depending on your will.
- Go to the portal view: you won't see those hidden lines.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
