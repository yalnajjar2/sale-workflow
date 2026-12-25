
======================================
Sale Automatic Workflow - Payment Mode
======================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:81d2f4149e72e05db7bdde7a0a596fa5b4abcecb508984b16fd885f90a69c98c
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module is a glue for **Account Payment Sale** (of the

When a payment mode is associated with an automatic workflow, this one
is automatically selected for the sales orders using this method.

**Table of contents**

.. contents::
   :local:

Installation
============

As soon as both **Account Payment Mode** and **Sale Automatic Workflow**
are installed, this module is installed.

Configuration
=============

The automatic workflow associated to a payment mode can be chosen in the
configuration of the payment modes in the Invoicing configuration menu.

Usage
=====

When a payment mode is selected on a sales order, if it has an automatic
workflow, the sales order will use it.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
