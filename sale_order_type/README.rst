
===============
Sale Order Type
===============

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:2652a8f472197c1fa3a3c43a98389bfa8ab973ab503f7d5b1d50cb32bf23227c
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a typology for the sales orders. In each different
type, you can define, invoicing and refunding journal, a warehouse, a
stock route, a sequence, the shipping policy, the invoicing policy, a
payment term, a pricelist and an incoterm.

You can see sale types as lines of business.

You are able to select a sales order type by partner so that when you
add a partner to a sales order it will get the related info to it.

When no partner or context default applies, the first available sale
order type by sequence is used as the default.

Additionally, it adds a warning message to notify users when there is a
mismatch between the partner's default pricelist and the effective
pricelist set by the sales order type. This ensures clarity when
creating sales orders, as the effective pricelist (determined by the
sales order type) will take precedence over the partner's default
pricelist. The warning is only visible for companies without a parent
and when there is a mismatch between the two pricelists.

|Pricelist Conflict Warning Note|


**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure Sale Order Types you need to:

1. Go to **Sales > Configuration > Sales Orders Types**
2. Create a new sale order type with all the settings you want
3. Use the drag handle in the list view to define the priority of the
   sale order types. The first matching type for the current company is
   used as the default when no partner or context default applies.

Usage
=====

1. Go to **Sales > Sales Orders** and create a new sale order. Select
   the new type you have created before and all settings will be
   propagated.
2. You can also define a type for a particular partner if you go to
   *Sales & Purchases* and set a sale order type.
3. When no type is set on the partner and no default is provided in the
   context, the sale order uses the first available type according to
   the sequence configured on sale order types.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
