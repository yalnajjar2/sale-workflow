
===================
Sale Order Priority
===================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:e43ac41173834880ae53be9a915b623d0a5ca5a971bb63f8cc901b592faa19ba
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds the field *Priority* in sale order lines and sale
orders: priority of the sale order is computed as the maximum of the
priorities of its lines, setting the priority in the order sets the
priority of all its lines accordingly.

When a picking is created as a result of sale order confirmation, the
created procurement inherits the priority of the order, then the stock
moves and the picking inherit the procurement's priority.

**Table of contents**

.. contents::
   :local:


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
