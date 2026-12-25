
=====================
Sale Line Name Option
=====================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:79ba9607f9e16222c07d3e24f92dd7c6f03e413e93c08056c49ecacfccca8b09
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds an option to display the product description without
the reference code in the sale order line.

Note: The standard behavior removes duplicate product display names from
the product description in the Product column only on the user
interface. However, since the product code has been removed from the
description, the product name will still appear in the Product column
description because it is not identical to the product display name.

**Table of contents**

.. contents::
   :local:

Configuration
=============

- Go to Sales → Configuration → Settings
- Enable “No Product Code in Sale Line Name” to hide the product code in
  sale order lines.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
