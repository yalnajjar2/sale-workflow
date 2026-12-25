
=======================
Sale Confirmation Group
=======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:5365f3cb1ba6d0b270b99c620f25462dc86668e90da786cc1457f5a1c9424f4b
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module allows configuring a list of groups per-company who are
granted permission to confirm sale orders:

1. button "Confirm" in sale views is always hidden for users not in
   those groups
2. if users outside those groups try to confirm a SO, an error is raised

**Table of contents**

.. contents::
   :local:

Configuration
=============

- go to Sales / Configuration / Settings
- scroll until you find the "Use SO Confirmation Groups" checkbox
- if you want to restrict SO confirmation permission:

  - activate the checkbox
  - add at least 1 security group to the list below the checkbox

- if you don't want to restrict SO confirmation permission:

  - deactivate the checkbox, or remove all security groups from the list
    below the checkbox


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
