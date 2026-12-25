
==============================
Sale Order Carrier Auto Assign
==============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:7f3c42299b4970178c20ee0ab6a0e9a16aec11f9de0d9d52f057edb6e22fd1d0
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module assigns automatically delivery carrier on sale order create
or confirmation.

You may also have a look at the module delivery_auto_refresh in
delivery-carrier repository that assigns the carrier on creation and
automatically refresh the cost line while editing the sales quotation.

**Table of contents**

.. contents::
   :local:

Configuration
=============

#. Go to *Settings > Sales > Shipping*.

- Enable on creation: only the carrier will be set when changing
  partner.
- Enable on confirmation: the carrier and delivery line will be set.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
