
=====================
Sale Invoice Blocking
=====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:9d802ad63a781f0e6d10b1d3b1a0b357abb1667de191d688f826e60a062c8c08
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of sales to allow you to block the
creation of invoices from a sales order and give a reason.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure this module, you need to:

1. Go to 'Sales > Configuration > Sales Orders > Invoicing block
   reasons'.
2. Create the different reasons that can lead to block the invoices of a
   sales order.

Usage
=====

To use this module, you need to:

1. Create a new sale order and provide a 'Blocking for invoicing'.
2. When you try to create Regular Invoice if an invoicing blocking
   reason is set on the sale order. It will show blocking reasons.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
