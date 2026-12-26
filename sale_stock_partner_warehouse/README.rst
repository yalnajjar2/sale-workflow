
=============================
sale stock partner wharehouse
=============================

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
