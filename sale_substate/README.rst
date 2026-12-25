
==============
Sale Sub State
==============

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:48a9440709aa258e19a4c780eecedf9d2a50337795c289eec261afb3caf55bbc
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module allows to add a substate to sale order. For each sale order
state you can define a substate. With this module substates can be
defined allowing to extend the sales workflow. For example, you can add
substate "waiting for legal documents" if the order cannot be validated
without this document (sell a car for example).

**Table of contents**

.. contents::
   :local:

Usage
=====

1. | Go to \*\* Settings > Technical > Sub State Configuration \*\* and
     Add "Base Substate".
   | If necessary you can add "Target State values" (ex define a
     substate for "cancel" state). Substate sequence is very important.

2. Create a sale order and check if the substate are displayed on the
   header of form view. Check if you can't set substate defined for sale
   if sate is a quotation.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
