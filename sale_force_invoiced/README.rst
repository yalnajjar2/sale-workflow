
===================
Sale Force Invoiced
===================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:03958775991c19c15915ee0cd95642be9b3770fb47caca0eea458cdad878de76
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds the possibility for users to force the invoice status
of the sales orders to 'Invoiced', even when not all the quantities
ordered or delivered have been invoiced.

This feature useful in the following scenario:

- The customer disputes the quantities to be invoiced for, after the
  products have been delivered to her/him, and you agree to reduce the
  quantity to invoice (without sending a refund).
- When migrating from a previous Odoo version, in some cases there is
  less quantity invoiced to what was delivered, and you don't want these
  old sales orders to appear in your 'To Invoice' list.

**Table of contents**

.. contents::
   :local:

Usage
=====

1. Create a sales order and confirm it.
2. Deliver the products/services.
3. Create an invoice and reduce the invoiced quantity. The sales order
   invoicing status is 'To Invoice'.
4. Check the field 'Force Invoiced'. The sales order invoicing status
   and Sale Order Line invoicing status will be 'Invoiced'.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
