
===================
Sale Minimum Amount
===================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:0cd31a8f6900c1c6ed3df4012e37a028b3c4718ab3aca87d6b5bf29698a240e6
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module enforces a minimum untaxed Sale Order amount per customer by
automatically applying a Sale Approval Block Reason when the amount is
below the configured threshold.

**Table of contents**

.. contents::
   :local:

Usage
=====

If the untaxed amount of a Sale Order is below the configured minimum,
the order is automatically blocked and cannot be confirmed until the
approval block is released or the amount exceeds the minimum.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
