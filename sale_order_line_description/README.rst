
===========================
Sale order line description
===========================

This module sets to use only product's sale description field on the
sale order lines, instead of "Ref+Name+Sale Description".

**Table of contents**

.. contents::
   :local:

Configuration
=============

The user has to belong to group_use_product_description_per_so_line.
This is possible by selecting the related option in the following menu:

- *Sales > Configuration > Settings > Quotations & Orders*

Usage
=====

1. Go to **Sales > Configuration > Settings > Quotations & Orders** and
   check "Allow using only the product sale description on the sales
   order lines"\* to use only product sale description on the sales
   order lines.
2. Go to **Setting > Users & Companies > Users** and check you have
   checked the "Use only product purchase description on order lines"
   access right for your user.
3. Add or modify a sale description to any of your products.
4. Create a sale order and add a sale order line with this product and
   check out that now sale order line description only contains the sale
   description you entered.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
