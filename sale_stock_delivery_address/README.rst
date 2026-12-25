
===========================
Sale Stock Delivery Address
===========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:8d9a75838104d51596667e92c436e93dd49206bd5058b9b8d4fed98c66a5e571
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module allows to specify a different delivery address per sales
order line, splitting deliveries if needed. Also, you can specify
different stock locations associated to those addresses, then the sales
order procurements will be run from this location.

**Table of contents**

.. contents::
   :local:

Usage
=====

1. Activate the developer mode

2. Add different addresses to one partner |partner_locations|

3. The rules associated with those destination locations should have the
   "Destination location origin from rule" set to True. When set to True
   the destination location of the stock.move will be the rule.
   Otherwise, it takes it from the picking type. |rule|

4. When entering a sales order line specify a *Destination Address*.
   |sale order destination address| The deliveries will be split with
   two different destination locations: |Transfers|

5. Specify different stock locations associated to those addresses
   |Source Location| The sales order procurements will be run from this
   location |Transfers 2|



Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
