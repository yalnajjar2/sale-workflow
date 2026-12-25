
=========================
Sale Order Split Strategy
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:8f842d7c9a612ac32681f32525611e81a6dd5b9700bf676c680a3fa567f8ac6f
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Alpha-red.png
    :alt: Alpha
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module provides the possibility to define split strategies to be
applied on sales order for splitting.

This is useful (but not only) when a sales order from external sources
(webshop, edi) includes products that need to be shipped by different
standards (temperature/environment) and so with different carriers.

.. IMPORTANT::
   This is an alpha version, the data model and design can change at any time without warning.
   Only for development or testing purpose, do not use in production.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module you first need to create splitting strategies to
apply on sales order.

::

   Sales -> Configuration -> Split Startegies

The splitting is based on an ir.filter applied on sale.order.line.

Then on sales order, the Split Strategy field allows to select the
corresponding strategy. After which a button ``Split`` is available on
the form to split an order.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
