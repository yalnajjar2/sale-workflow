
================
Sale Elaboration
================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:61849ac77740c0859e783bd5092767561b1a19e9db612578fdd03a5b7a822695
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of sales orders to allow to set an
elaboration on lines that will add an extra order line with an
elaboration product linked to it when the delivery order is validated.

An **elaboration** is a process that needs to be done over the product,
usually on picking/handling phase. It doesn't modify too much the
product for needing an specific product, but it adds a surcharge on the
final price.

If the elaboration has a defined route, selecting the elaboration, it is
set on the order line, which will result in the generation of multiple
delivery notes depending on the established route.

**Table of contents**

.. contents::
   :local:

Use Cases / Context
===================

This module was created to meet the need of providing the customer with
products that are not transformed into something new, but rather require
a simple preparation process. Example: Scaling a fish

Configuration
=============

To configure this module you need to:

1. Go to *Sale > Configuration > Elaborations > Sale Elaboration*.
2. Create a new record.
3. Set a product linked to the elaboration.
4. If you use Multi-Step Routes, you can also select a route to procure
   this elaboration.
5. Go to *Settings > Inventory > Traceability* and select *Display
   Elaboration notes on Delivery Slips* if you want to show elaborations
   on Delivery Slips or *Display Elaboration notes on Picking
   Operations* if you want to show elaborations on Picking Operations.

You can define elaboration profiles to limit the elaborations that can
be selected for each product.

If you want to prevent the elaboration note from being filled
automatically from the selected elaborations, set the system parameter
``sale_elaboration.auto_notes`` to a falsey value in *Settings >
Technical > Parameters > System Parameters*.

To set the profile globally for a product category:

1. Go to *Inventory > Configuration > Product Categories* and choose
   one.
2. In the **Logistics** sections, you can set the desired **Elaboration
   profile**.

If you want to set an specific elaboration profile for a product:

1. Go to *Sale > Configuration > Elaborations > Sale Elaboration
   Profile*.
2. Create a new record.
3. Select the elaborations included to the profile.
4. Set the elaboration to the related products.

Usage
=====

1. Go to *Sale > Quotations*.
2. Create a sales order.
3. Add a new line.
4. Select an elaboration in the line. If the product has an elaboration
   profile selected, you will just be able to select the elaborations
   set on the profile.
5. Confirm the sales order.
6. Go to the picking created by this sales order and validate it.
7. Print Delivery Slip and Picking Operations.
8. Go back to the sales order. A new line is created with the product
   linked to the elaboration.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
