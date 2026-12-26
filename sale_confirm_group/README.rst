
=======================
Sale Confirmation Group
=======================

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
