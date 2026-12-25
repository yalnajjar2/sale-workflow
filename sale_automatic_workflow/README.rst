
=======================
Sale Automatic Workflow
=======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:81e9b27340b55fedbe8f35c909ab30c1b7613f48ea592f955fe2726263e7e166
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Create workflows with more or less automatization and apply it on sales
orders.

A workflow can:

- Apply default values:

  - Shipping Policy (Deliver each product when available or Deliver all
    products at once)
  - Set the invoice's date to the sale order's date
  - Set a sales team

- Apply automatic actions:

  - Validate the order (only if paid, always, never)
  - Send order confirmation mail (only when order confirmed)
  - Create an invoice
  - Validate the invoice
  - Confirm the picking

This module is used by Magentoerpconnect and Prestashoperpconnect. It is
well suited for other E-Commerce connectors as well.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, you need to:

1. Go to \*Sale > Configuration > Automatic Workflow > Automatic
   Workflow
2. You can create/edit/delete automatic workflow


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
