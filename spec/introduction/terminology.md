# Terminology

Shared terms such as Building Block and credential are defined in the GovStack Architecture and ID-Related BB Common Terminology: See GovStack Architecture [\[1\]](../resources/references.md#r01) and ID-Related BB Common Terminology [\[50\]](../resources/references.md#r50) in the References appendix.

## trust framework

legally enforceable set of specifications, rules, and agreements that governs an identity system

* **Origin:** adopted
* **Source:** ITU-T X.1252, Baseline identity management terms and definitions. See References [\[3\]](../resources/references.md#r03).

## rulebook

set of rules governing participation, operation and permitted reliance within a trust framework

* **Origin:** govstack
* **Source:** [Governance Model](../chapters/governance-model.md)
* **Related terms:** [trust framework](#trust-framework), [participation agreement](#participation-agreement)

## participation agreement

agreement through which a participant accepts the framework rules and obligations applicable to its role

* **Origin:** govstack
* **Source:** [Governance Model: Contractual model](../chapters/governance-model.md#id-3.-contractual-model)
* **Notes:**
  * A framework based on legislation can establish some obligations directly in law.
* **Related terms:** [rulebook](#rulebook), [participant approval](#participant-approval)

## trust framework authority

body responsible for the framework rules and for the decisions assigned to it by the governing instrument

* **Origin:** govstack
* **Source:** [Governance Model: Actors](../chapters/governance-model.md#id-3.3-actors)
* **Notes:**
  * The governance chapter also uses the designation scheme owner.
  * The authority can appoint a framework operator to run shared services and administer processes.
* **Related terms:** [framework operator](#framework-operator), [rulebook](#rulebook)

## framework operator

organisation responsible for the day-to-day operation of shared framework services and administration of participant processes

* **Origin:** govstack
* **Source:** [Governance Model: Actors](../chapters/governance-model.md#id-3.3-actors)
* **Related terms:** [trust framework authority](#trust-framework-authority), [trust register operator](#trust-register-operator)

## participant approval

decision by an authorised body admitting an organisation to the framework for one or more specified roles

* **Origin:** govstack
* **Source:** [Where Building Blocks Fit In: Minimum process for establishing the trust framework](../chapters/building-blocks.md#id-4.5-minimum-process-for-establishing-the-trust-framework)
* **Related terms:** [service approval](#service-approval), [conformity assessment](#conformity-assessment)

## service approval

decision by an authorised body permitting a participant to operate a specified service within an approved scope

* **Origin:** govstack
* **Source:** [Where Building Blocks Fit In: Where the Building Blocks intersect](../chapters/building-blocks.md#id-4.3-where-the-building-blocks-intersect)
* **Notes:**
  * The framework can record separately whether a service is approved, whether its status is published and whether the service is operational.
* **Related terms:** [participant approval](#participant-approval), [service profile](#service-profile), [trust list](#trust-list)

## service profile

versioned description of the scope, permitted uses, data, interfaces, assurance and acceptance conditions for a service

* **Origin:** govstack
* **Source:** [Where Building Blocks Fit In: A common foundation for every Building Block](../chapters/building-blocks.md#id-4.1-a-common-foundation-for-every-building-block)
* **Related terms:** [service approval](#service-approval), [status freshness](#status-freshness)

## sector profile

set of rules or technical choices that extends a common trust framework for a particular sector or use

* **Origin:** govstack
* **Source:** [Reference Architecture: A common core with controlled profiles](../chapters/reference-architecture.md#id-2.5-a-common-core-with-controlled-profiles)
* **Related terms:** [trust framework](#trust-framework), [service profile](#service-profile)

## conformity assessment

evaluation of evidence to determine whether a participant, product or service meets specified criteria

* **Origin:** govstack
* **Source:** [Governance Model: Accreditation or certification as an assurance layer](../chapters/governance-model.md#id-7.-accreditation-or-certification-as-an-assurance-layer)
* **Notes:**
  * An assessment result can inform an admission decision.
* **Related terms:** [conformity assessment body](#conformity-assessment-body), [certification](#certification), [participant approval](#participant-approval)

## conformity assessment body

organisation that conducts conformity assessment within a defined scope

* **Abbreviation:** CAB
* **Origin:** govstack
* **Source:** [Case Studies: UK digital verification services trust framework](../chapters/case-studies.md#uk-digital-verification-services-trust-framework)
* **Related terms:** [conformity assessment](#conformity-assessment), [accreditation](#accreditation)

## accreditation

formal recognition of a body's or service provider's competence to carry out specified activities under a defined scheme

* **Origin:** govstack
* **Source:** [Governance Model: Accreditation or certification as an assurance layer](../chapters/governance-model.md#id-7.-accreditation-or-certification-as-an-assurance-layer)
* **Notes:**
  * The UK case applies accreditation to conformity assessment bodies. The Australian example uses accreditation for providers. The scheme determines who can be accredited and for which activities.
* **Related terms:** [conformity assessment body](#conformity-assessment-body), [certification](#certification)

## certification

formal attestation by a certification body that a product, service or participant meets specified criteria within a defined scope

* **Origin:** govstack
* **Source:** [Governance Model: Accreditation or certification as an assurance layer](../chapters/governance-model.md#id-7.-accreditation-or-certification-as-an-assurance-layer)
* **Notes:**
  * A framework can use certification as evidence in a separate approval decision.
* **Related terms:** [conformity assessment](#conformity-assessment), [service approval](#service-approval), [trust mark](#trust-mark)

## trust mark

designation or symbol issued under framework rules to communicate a specified status or assurance claim

* **Origin:** govstack
* **Source:** [Governance Model: Accreditation or certification as an assurance layer](../chapters/governance-model.md#id-7.-accreditation-or-certification-as-an-assurance-layer)
* **Related terms:** [certification](#certification), [trust list](#trust-list)

## trust list

authenticated source of information about the identity, approved scope and status of participants or services for a defined purpose

* **Origin:** govstack
* **Source:** [Governance Model: Trust list](../chapters/governance-model.md#trust-list)
* **Notes:**
  * Its legal effect comes from the governing instrument. Participant and service status answer different questions from the validity of a credential or certificate.
* **Related terms:** [service approval](#service-approval), [trust register operator](#trust-register-operator), [trust anchor](#trust-anchor)

## trust register operator

organisation responsible for publishing and maintaining authoritative trust-list information based on framework decisions

* **Origin:** govstack
* **Source:** [Governance Model: Actors](../chapters/governance-model.md#id-3.3-actors)
* **Related terms:** [trust list](#trust-list), [framework operator](#framework-operator)

## trust anchor

trusted public key and associated information established independently and used as the starting point for verifying cryptographic evidence

* **Origin:** adapted
* **Source:** RFC 5280, section 6.1.1(d), Trust Anchor Information, and [Where Building Blocks Fit In: Where the Building Blocks intersect](../chapters/building-blocks.md#id-4.3-where-the-building-blocks-intersect). See References [\[5\]](../resources/references.md#r05).
* **Notes:**
  * The definition generalises the RFC's certification-path validation input to also cover verification of signed trust information.
* **Related terms:** [trust list](#trust-list)

## status freshness

degree to which published status information is current enough to support a decision under the applicable service profile

* **Origin:** govstack
* **Source:** [Where Building Blocks Fit In: Minimum responsibilities after launch](../chapters/building-blocks.md#id-4.7-minimum-responsibilities-after-launch)
* **Related terms:** [trust list](#trust-list), [service profile](#service-profile)

## relying party

entity that uses presented or asserted evidence as a basis for a decision in a particular transaction or service context

* **Abbreviation:** RP
* **Origin:** adapted
* **Source:** ITU-T X.1252, clause 6.76, and [Governance Model: Actors](../chapters/governance-model.md#id-3.3-actors). See References [\[3\]](../resources/references.md#r03).
* **Notes:**
  * The definition extends the ITU-T identity context to cover credentials, assertions and signed documents. A relying party can delegate verification and retain responsibility for its service decision.
* **Related terms:** [service profile](#service-profile)
