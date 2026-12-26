
==============
Sale Sub State
==============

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
