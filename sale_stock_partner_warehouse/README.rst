
=============================
sale stock partner wharehouse
=============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:dab1ca6196dce3ff9195f3f444faab35f4dc2c0bdb835ccb5e5191476af066d6
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Allow to choose by default a warehouse on SO based on a Partner
parameter.

If the warehouse parameter is completed, then this value would be the
default one on the sale. If empty, then the warehouse on sale would be
the standard default warehouse.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To set a company-wide default that prioritizes the shipping address’s
warehouse (falling back to the customer’s):

- Go to Sales → Configuration → Settings
- Enable "Prioritize Shipping Partner in Sale Warehouse Proposal"

On the partner, choose the default warehouse.

Create a sale.order with this partner, the default warehouse is the one
from the partner.

Usage
=====

You need at least to manage 2 different warehouses.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
