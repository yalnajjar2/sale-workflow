
====================
Sales Fully Invoiced
====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:c6e704d5f8058cc9a3199a881069cb5e1261d3cefe579aac7ad2d43e211aaa66
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

The standard invoice_status field shows information about the status
invoices related to a sales Order. However, it may happen that
invoice_status is "invoiced" while the invoices are still in draft.

This module introduces a field, Fully Invoiced, that considers the
status of the invoices.

**Table of contents**

.. contents::
   :local:

Usage
=====

1. Filter the list of Sale Orders by Fully Invoice Validated


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
