
=======================
Sale Commercial Partner
=======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:c949a704084cf07281af17f7e315404db76d84681c8c2abd3f162baa1ab53c04
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds 2 technical fields on sale orders:

- a related stored field *Customer Entity* (commercial_partner_id),
- a related stored field *Invoice Entity*
  (commercial_partner_invoice_id).

*purchase_commercial_partner* located in the `purchase-workflow

**Table of contents**

.. contents::
   :local:

Usage
=====

You can group by *Commercial Entity*:

- in *Sales > Orders > Quotations*,
- in *Sales > Orders > Orders*,
- in *Sales > Reporting > Sales* (it is a native feature in this menu)


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
