
====================
Sale Order Line Date
====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:c8b8e3d7c77f60b0093bc4365565dd6c7965892ff5d1a2a82d1104c1f3d57590
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a commitment date to each sale order line and propagate
it to stock moves and pickings. The commitment date of the wholesale
order is computed based on each sale order line date and the sale order
shipping policy. It can't be modified.

**Table of contents**

.. contents::
   :local:

Usage
=====

Create a Quotation or a Sales Order and it fills the requested date in
the sale order line


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
