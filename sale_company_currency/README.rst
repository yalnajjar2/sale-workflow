
===============================
Company Currency in Sale Orders
===============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:e4b6f48991340993002e416339bd29b8da306b507cb82e4212bcc5525361adf0
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds functional fields to show sale order in the company
currency: amount total.

1. For tree view, when you have SO in multiple currencies, Odoo sums
   them up regardless the different currencies. This module adds a
   column & sums in the company's currency.
2. The field is also shown in form view after the total.

**Table of contents**

.. contents::
   :local:


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
