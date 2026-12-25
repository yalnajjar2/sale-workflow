
============
Sale MRP BOM
============

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:367af17c254a99f84c25600d6365685806994a4c1e80165c37c0ccc15af0f4be
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This modules allows to specify a Bill Of Materials directly inside a
sale order line. It is specially useful to select alternative
manufacturing and sub-contracting routings.

**Table of contents**

.. contents::
   :local:

Installation
============



Configuration
=============

To be able to select a specific Bill of Materials in a sale order, the
user needs the special permission: "Allows to define a BOM on sale order
lines".

Usage
=====

When adding a new sale order line, you can eventually select a specific
Bill Of Materials.

|image1|

When confirming the sale order, if the routing is manufacturing then the
production order will be using the specified Bill Of Materials.

|image2|


Known issues / Roadmap
======================




Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
