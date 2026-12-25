
=======================
Sale Stock Picking Note
=======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:3842b1d8f19b8c9fb915723de2db3b61acf67b5bdee0430bc9dfb4cd1de60435
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends sales order to include both a external (customer)
and internal picking note that will be transferred to the picking.

**Table of contents**

.. contents::
   :local:

Usage
=====

1. Go to Sales > Orders > Customers.
2. Create new customer and set **Picking Internal Note** and **Picking
   Customer Comments** in *Sales & Purchase* tab.
3. Go to Sales > Orders > Orders.
4. Create new sale order with storable products and select customer
   created before.
5. Go to *Other information* tab.
6. Fields **Picking Internal Note** and **Picking Customer Comments**
   will be filled with values from customer.
7. Can update the **Picking Internal Note** and **Picking Customer
   Comments** you want to.
8. Confirm the Sale Order and go to the created picking.
9. On the "Comments" tab, you will see both the internal note and
   customer comments.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
