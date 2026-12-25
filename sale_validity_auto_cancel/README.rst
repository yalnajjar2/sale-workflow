
=========================
Sale Validity Auto-Cancel
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:ec9e0db103914dc5f6cecf003bfb792a0d74db837001e2de6c3837c33c1185ac
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a scheduled action that automatically cancels
quotations after their expiration date.

A company setting can be modified to decide how many days after the
expiration date the quotations are automatically cancelled.

**Table of contents**

.. contents::
   :local:

Configuration
=============

Go to the menu *Sale > Configuration > Settings*, in the section
*Quotations & Sales*, set the *Auto-cancel expired quotations after* in
days.

Usage
=====

By default, the scheduled action *Cancel Expired Quotations* is not
enabled in order to first configure the setting parameter for the number
of days.

Once enabled, the scheduled action will run automatically once a day.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
