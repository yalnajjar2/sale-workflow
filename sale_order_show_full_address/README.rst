
============================
Sale Order Show Full Address
============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:65fa5ab91b07045524fb235d9d479292625c14116dc3946ecfed36399c31c4d4
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Shows the complete invoice address and delivery address on sales orders,
the same way Odoo already shows the address of the customer.

**Table of contents**

.. contents::
   :local:

Usage
=====

The invoice address and the delivery address are only visible on the
sales order when the user belongs to the *Delivery Address* group,
granted by the *Customer Addresses* setting in *Settings > Invoicing >
Customer Invoices*.

Open a quotation or a sales order. Under *Invoice Address* and *Delivery
Address* the complete address of the selected contact is shown, and it
is updated as soon as another contact is picked, before saving.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
