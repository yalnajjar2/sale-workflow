
============
Sale MRP BOM
============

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
