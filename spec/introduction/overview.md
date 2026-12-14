# Overview

{% hint style="warning" %}
Status of this page: **draft**.
{% endhint %}

The **Trust Framework Reference Architecture** describes the arrangement of rules, roles and artefacts a government needs so that digital identities, attestations, signatures and seals can be *relied upon* outside the system that produced them. Like every GovStack Reference Architecture, it is reusable guidance for a class of systems rather than a specification of a product: it does not replace the Identity, Wallet, eSignature, Consent or Registries Building Blocks, but names what must exist *around* them — a legal mandate, accreditation and supervision, published trust status, cryptographic anchors — for their outputs to carry trust across organisational and jurisdictional boundaries. It is described through the four interoperability viewpoints GovStack already uses — **governance** (legal and organisational), **semantic**, **technical** and **infrastructure** — inheriting the GovStack Interoperability Architecture and extending the treatment of Reference Architectures in PAERA chapter 2. [\[1\]](../resources/references.md#r01) [\[2\]](../resources/references.md#r02)

## Goal

Goal of this document is to help deployers of Cross-Functional ID building blocks to understand what non-technical structures needs to be developed besides deploying the building blocks.

> Trust Framework is a legally enforceable set of specifications, rules, and agreements that  
> governs an identity system. [\[3\]](../resources/references.md#r03)

This document does not intend to be a template for a trust framework. Instead, it introduces aspects that a trust framework needs to cover. This document is work in progress.

The actual materialisation of a trust framework may take several approaches. In many countries, there are laws that lay the foundations of a trust framework (e.g. eIDAS in EU). It is also entirely possible to establish a trust framework based on contractual agreements between the participants.

There is a separate document on *Trust Framework Requirements in Identity Management and Related Systems*. [\[4\]](../resources/references.md#r04)

## Audience

The primary audience is organisations deploying GovStack Cross-Functional ID Building Blocks. The document also supports public authorities responsible for digital identity policy, governance and supervisory bodies, system operators, and organisations acting as identity providers, issuers, wallet providers, trust service providers or relying parties.

Architects, legal and policy specialists, security and privacy teams, and assurance professionals can use the document as a shared basis for design decisions. Users are also central to the framework: its rules should make clear how their interests, rights and routes to redress are addressed, even when they are not parties to a participation agreement.
