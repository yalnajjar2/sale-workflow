
====================
Sale Cancel Restrict
====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:d6fc1d587d23ca49b379b705098375f16d63432555b14c21c4ddd6270a2e2c4a
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

When you try to cancel a sales order, if there is some delivery done or
an invoice not cancelled will prevent the sales order from being
cancelled.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, you need to:

- Enable Sale Cancel Confirmed Invoice at Sales -> Settings -> Enable
  Sale Cancel Restrict.
- Click at "Cancel Order" button from a sales order which state equal to
  Sales Order
- It will show an alert that prevents the sale order from being
  cancelled.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
