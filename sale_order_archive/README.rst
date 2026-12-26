
==================
Sale Order Archive
==================

On a system with a high volume of sales, the number of sale orders
displayed in the list view can become huge. This module allows to
archive Sale Orders that are in status Locked or Cancelled.

If a sale order is archived, it will be hidden from the sale orders list
view.

This module only depends on module sale, but it could be used in
archive old sale orders.

**Table of contents**

.. contents::
   :local:

Installation
============

You need to install *sale_management* module for accessing the needed
menus.

Usage
=====

To archive sale orders, you need to:

1. Open the tree view of sale orders.
2. Select a sale order (in status Locked or Cancelled) you want to
   archive.
3. Click on Action > Archive. Confirm.
4. The sale order is now archived.

To unarchive sale orders, you need to:

1. Open the tree view of sale orders.
2. In the filter box select the Archived filter. The list of archived
   sale orders will be displayed.
3. Select the sale order (in status Locked or Cancelled) you want to
   restore to Active.
4. Click on the Action > Unarchive.
5. The sale order is now active.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
