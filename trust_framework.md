---
title: Trust Framework Reference Architecture
status: draft
---

# Trust Framework Reference Architecture

## Contents

- [Part 0. Front matter and scope](#part-0-front-matter-and-scope)
  - [Introduction](#introduction)
    - [Goal](#goal)
    - [Audience](#audience)
    - [Scope of this document](#scope-of-this-document)
  - [Why a trust framework is needed](#why-a-trust-framework-is-needed)
  - [Define the framework boundary first](#define-the-framework-boundary-first)
  - [Scope decisions and framework layers](#scope-decisions-and-framework-layers)
- [Part 1. Domain reference model](#part-1-domain-reference-model)
  - [Actors and their relationships](#actors-and-their-relationships)
  - [Actors](#actors)
  - [Elements that make the framework work](#elements-that-make-the-framework-work)
- [Part 2. Principles](#part-2-principles)
  - [A common core with controlled profiles](#a-common-core-with-controlled-profiles)
- [Part 3. Capability mapping](#part-3-capability-mapping)
  - [Where Building Blocks fit in](#where-building-blocks-fit-in)
    - [A common foundation for every Building Block](#a-common-foundation-for-every-building-block)
    - [What each Building Block needs to function separately](#what-each-building-block-needs-to-function-separately)
      - [Identity](#identity)
      - [Wallet](#wallet)
      - [eSignature](#esignature)
      - [Consent](#consent)
      - [Registries](#registries)
      - [Note on Information Mediator Building Block](#note-on-information-mediator-building-block)
- [Part 4. Architecture views](#part-4-architecture-views)
  - [Governance model](#governance-model)
    - [Models for trust framework](#models-for-trust-framework)
      - [1. Statutory model](#1-statutory-model)
      - [2. Administrative or government-policy model](#2-administrative-or-government-policy-model)
      - [3. Contractual model](#3-contractual-model)
      - [4. Hybrid statutory-contractual model](#4-hybrid-statutory-contractual-model)
      - [5. Regional mutual-recognition and interoperability model](#5-regional-mutual-recognition-and-interoperability-model)
      - [6. Voluntary self-regulatory or consortium model](#6-voluntary-self-regulatory-or-consortium-model)
      - [7. Accreditation or certification model (is usally part of the above as a trust assurance)](#7-accreditation-or-certification-model-is-usally-part-of-the-above-as-a-trust-assurance)
    - [Choosing the appropriate model](#choosing-the-appropriate-model)
  - [Trust list](#trust-list)
    - [EU Trusted Lists](#eu-trusted-lists)
    - [Adobe ATL](#adobe-atl)
  - [Where the Building Blocks intersect](#where-the-building-blocks-intersect)
  - [The bigger picture](#the-bigger-picture)
- [Part 5. Interfaces and data profiles](#part-5-interfaces-and-data-profiles)
- [Part 6. Domain cross-functional concerns](#part-6-domain-cross-functional-concerns)
  - [Assess risks and select proportionate controls](#assess-risks-and-select-proportionate-controls)
  - [Minimum responsibilities after launch](#minimum-responsibilities-after-launch)
- [Part 7. Patterns and worked examples](#part-7-patterns-and-worked-examples)
  - [A practical example](#a-practical-example)
  - [Illustration from eIDAS](#illustration-from-eidas)
  - [Minimum process for establishing the trust framework](#minimum-process-for-establishing-the-trust-framework)
  - [Minimum process for a service transaction](#minimum-process-for-a-service-transaction)
  - [The minimum operating test](#the-minimum-operating-test)
- [Part 8. Case studies]
  - [European Digital Identity Wallet under eIDAS](#european-digital-identity-wallet-under-eidas)
  - [UK digital verification services trust framework](#uk-digital-verification-services-trust-framework)


## Part 0. Front matter and scope

### Introduction

The **Trust Framework Reference Architecture** describes the arrangement of rules, roles and artefacts a government needs so that digital identities, attestations, signatures and seals can be *relied upon* outside the system that produced them. Like every GovStack Reference Architecture, it is reusable guidance for a class of systems rather than a specification of a product: it does not replace the Identity, Wallet, eSignature, Consent or Registries Building Blocks, but names what must exist *around* them — a legal mandate, accreditation and supervision, published trust status, cryptographic anchors — for their outputs to carry trust across organisational and jurisdictional boundaries. In developing this reference architecture, the working group considered four interoperability viewpoints: governance (legal and organisational), semantic, technical and infrastructure. The [GovStack Interoperability Architecture](https://specs.govstack.global/architecture/4-interoperability-architecture) and [Chapter 2 of the Public Administration Ecosystem Reference Architecture (PAERA)](https://paera.govstack.global/2.-state-of-digital-transformation) informed this work.

#### Goal

Goal of this document is to help deployers of Cross-Functional ID building blocks to understand what non-technical structures needs to be developed besides deploying the building blocks.

Trust Framework is a legally enforceable set of specifications, rules, and agreements that  
governs an identity system. ([ITU-T X.1252](https://www.itu.int/rec/T-REC-X.1252))

This document does not intend to be a template for a trust framework. Instead, it introduces aspects that a trust framework needs to cover. This document is work in progress.

The actual materialisation of a trust framework may take several approaches. In many countries, there are laws that lay the foundations of a trust framework (e.g. eIDAS in EU). It is also entirely possible to establish a trust framework based on contractual agreements between the participants.

There is a separate document on [Trust Framework Requirements in Identity Management and Related Systems](https://govstack-global.atlassian.net/wiki/spaces/GH/pages/2173501444).

#### Audience

The primary audience is organisations deploying GovStack Cross-Functional ID Building Blocks. The document also supports public authorities responsible for digital identity policy, governance and supervisory bodies, system operators, and organisations acting as identity providers, issuers, wallet providers, trust service providers or relying parties.

Architects, legal and policy specialists, security and privacy teams, and assurance professionals can use the document as a shared basis for design decisions. Users are also central to the framework: its rules should make clear how their interests, rights and routes to redress are addressed, even when they are not parties to a participation agreement.

#### Scope of this document

The document focuses on governance and institutional arrangements, including the operational and technical dependencies needed to make them effective. It addresses participation, accountability, assurance, oversight and the publication of trustworthy information about participants and services. Technical matters enter the scope where they give effect to those arrangements, for example through trust anchors, participant registries, status information and revocation mechanisms.

Each implementation should explicitly define the services, jurisdictions, sectors and categories of entity it covers. The reference architecture does not assume that every framework covers the same entities or requires every role. Natural persons, legal persons, representatives and other entities should be included where the intended use cases justify them. Sector-specific requirements can extend a common framework through clearly governed profiles.

Concretely, the instrument covers seven areas of concern: (1) **governance, accreditation, certification and supervision** — the competent national authority, accreditation and conformity assessment bodies, supervisory bodies, and the rulebooks, certifications and trust marks they produce; (2) **registration, notification and publication of trust status** — registrars, national registries, trusted lists and lists of trusted lists, access and registration certificates; (3) **identity and attribute provision** — providers of person identification data and of qualified, public-body and non-qualified attestations, the authentic sources behind them, and issuance, validity and revocation; (4) **wallet provision and assurance** — wallet solutions, units and instances, their secure cryptographic components, and the attestations that vouch for them; (5) **relying-party interaction** — how a verifier establishes it is entitled to ask, how a user consents to disclose, and how intermediaries and wallet-to-wallet exchanges fit; (6) **signature and seal services** — trust service providers, qualified certificates, and local or remote creation devices; and (7) **the PKI and cryptographic trust layer** — certification authorities, trust anchors, certificate policies and practice statements, and status and revocation mechanisms. For each area the architecture names the roles, the artefacts exchanged between them, and the contracts those exchanges imply — so a country can ask which of its institutions play each role, which roles are unfilled, and which Building Blocks implement the technical parts. It deliberately does **not** prescribe a particular legal regime, standard or protocol profile, nor any national implementation; those are documented separately as *instances* of the architecture.

These areas describe concerns to address, rather than a requirement to create seven separate organisations or systems. An implementation may combine roles where appropriate, while making accountability and potential conflicts of interest explicit.

This document does not replace Building Block specifications, identity assurance frameworks, security standards or applicable privacy requirements. Instead, it identifies where the trust framework needs to select, reference and govern their use.

This chapter explains how a trust framework works in practice and how deployers can define its boundaries. It introduces the main actors and elements, illustrates their relationships, and provides a starting checklist for implementation.

### Why a trust framework is needed

A trust framework gives organisations a shared basis for relying on information and services provided by others. It answers practical questions: who may participate, what each participant promises to do, what evidence supports those promises, and what happens when a participant fails to meet them. The rules become useful when organisations can apply them consistently and check whether they are being followed.

Without shared arrangements, every organisation may need to establish its own checks and agreements with every other organisation. A framework can reduce this duplication by providing common participation requirements, recognised evidence of compliance and a way to discover a participant’s current status. It also makes the limits of reliance explicit: approval for one service or level of assurance does not imply approval for every use.

The framework may bring together legislation, participation agreements, operational policies and technical specifications. It does not need to be a single document. What matters is that participants can identify the applicable provisions, the authority behind them, and how inconsistencies or changes are handled.

### Define the framework boundary first

The boundary states what the framework governs and the purposes for which participants may rely on its services. Define services and use cases first, then map them to the relevant GovStack Building Blocks. Listing Building Blocks alone leaves questions about permitted use, eligibility and accountability unanswered.

For example, a Wallet Building Block may support several credential types, while a particular trust framework covers only proof of address for specified public services. The implementation should document that distinction and make exclusions visible.

Use the following to agree the boundary before drafting detailed participation rules. Record the decision, its basis and its owner for each item. Requirements will depend on the implementer's jurisdiction, sector and service risks.

| **Scope decision**          | **What the implementation should document**                                                                                                               |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Services and purposes       | Covered services, accepted uses, exclusions and the Building Blocks that support them. Distinguish framework coverage from statutory regulation.          |
| Geography and jurisdiction  | Where providers and relying parties may operate; applicable law, governing law for agreements, and any conditions for recognition across borders.         |
| Sector and users            | Target sectors and service users, sector-specific obligations, and whether a sector profile is needed.                                                    |
| Entities and representation | Whether coverage includes natural persons, legal persons, representatives or other entities. Define evidence of authority where someone acts for another. |
| Participant eligibility     | Eligible public and private organisations, roles they may perform, and geographical or other restrictions on admission.                                   |
| Rights and obligations      | Operational, technical, security, privacy and incident-management duties for each role, including protections for users.                                  |
| Assurance and reliance      | Required evidence and assurance for each use, validity and status checks, and the limits of permitted reliance.                                           |
| Accountability and remedy   | Responsibility for errors, loss and misuse; liability arrangements; complaint and dispute routes; and the bodies responsible for decisions.               |

Geography involves more than a country name. Matching technical protocols does not by itself establish recognition between frameworks. Cross-border arrangements should address the basis for acceptance, assurance equivalence, accountability, supervision and the exchange of status information.

### Scope decisions and framework layers

Use the following checklist to agree the boundary before drafting detailed participation rules. Record the decision, its basis and its owner for each item. Requirements will depend on the implementer’s jurisdiction, sector and service risks.

| **Scope decision**          | **What the implementation should document**                                                                                                               |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Services and purposes       | Covered services, accepted uses, exclusions and the Building Blocks that support them. Distinguish framework coverage from statutory regulation.          |
| Geography and jurisdiction  | Where providers and relying parties may operate; applicable law, governing law for agreements, and any conditions for recognition across borders.         |
| Sector and users            | Target sectors and service users, sector-specific obligations, and whether a sector profile is needed.                                                    |
| Entities and representation | Whether coverage includes natural persons, legal persons, representatives or other entities. Define evidence of authority where someone acts for another. |
| Participant eligibility     | Eligible public and private organisations, roles they may perform, and geographical or other restrictions on admission.                                   |
| Rights and obligations      | Operational, technical, security, privacy and incident-management duties for each role, including protections for users.                                  |
| Assurance and reliance      | Required evidence and assurance for each use, validity and status checks, and the limits of permitted reliance.                                           |
| Accountability and remedy   | Responsibility for errors, loss and misuse; liability arrangements; complaint and dispute routes; and the bodies responsible for decisions.               |

Geography involves more than a country name. Matching technical protocols does not by itself establish recognition between frameworks. Cross-border arrangements should address the basis for acceptance, assurance equivalence, accountability, supervision and the exchange of status information.

### Terminology

| Term | Meaning in this reference architecture |
| --- | --- |
| Authoritative source | Entity responsible for maintaining the recognised record for a defined claim. A registry may hold that record. |
| Credential issuer | Entity authorised to issue a credential containing specified claims. It may obtain those claims from a separate authoritative source. |
| Holder | Person or entity that holds a credential and can present it. The holder may differ from the credential subject. |
| Holder binding | Evidence linking a credential or presentation to the holder authorised to use it, as required by the applicable profile. |
| Wallet provider | Entity responsible for supplying or operating a wallet solution. Credential issuance is a separate role. |
| Verifier | Entity or service that checks a credential or presentation and reports the result. |
| Relying party | Entity that uses verified evidence to make a decision. A relying party may perform verification itself or use a separate verifier. |
| Trust list or trust register | Authoritative publication of participants or services, approved scopes and current status. It may also publish verification information. |
| Trust anchor | Key or other trusted starting point used to validate cryptographic evidence under the applicable profile. |
| Level of assurance (LoA) | Defined degree of confidence in a specified process or result under a named scheme. The scheme determines what each level covers. |

See [Actors](#actors) for governance and PKI roles, including the Registration Authority (RA), Certification Authority (CA) and Trust Service Provider (TSP). See the [EUDI Wallet Architecture and Reference Framework](https://eudi.dev/latest/main/03-roles-within-the-eudi-wallet-ecosystem/) for roles specific to that ecosystem.

## Part 1. Domain reference model

### Actors and their relationships

The main service roles are providers that issue identity information or attestations, users who hold or present them, and relying parties that verify and use them. Wallet providers, signature and seal providers, authoritative information sources and technical operators support these interactions where the service requires them.

Governance and oversight roles establish the rules, manage participation and assess compliance. These roles may belong to several institutions. An organisation may perform more than one role, but the framework should make its responsibilities and any conflicts of interest clear.

In this illustrative model, an issuer and a relying party enter participation agreements with a governance entity under a common rulebook. The governance entity need not process the credential exchange. Trust information services make the relevant status and verification information available; the operator, publication arrangements and access controls depend on the implementation.

The diagram simplifies the ecosystem. Wallet providers and other service providers may also need participation agreements. Users need appropriate protections and service terms even when they do not sign the framework’s participation agreement. Separate institutions may perform supervision and conformity assessment. Frameworks based on legislation or mixed legal arrangements can organise these relationships differently.

### Actors

Roles should be defined functionally. One organisation may perform several roles, but each role must have a separate scope, control set, evidence requirement and liability allocation. Combining roles is not inherently wrong; the risk arises when responsibilities, conflicts of interest or audit boundaries are unclear.

| **Actor**                                           | **Core responsibility**                                                                                                                                                                                                         |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Legislature / intergovernmental parties**         | Create the legal basis, recognition rules, powers, remedies and cross-border commitments. Define which elements may be delegated.                                                                                               |
| **Trust Framework Authority / scheme owner**        | Owns the rulebook; approves roles and versions; decides admission policy; controls the trust mark; appoints or recognises the operator and assurance bodies.                                                                    |
| **Framework operator**                              | Runs onboarding, metadata, directories, service operations, monitoring, change management, incident coordination, suspension and exit processes.                                                                                |
| **Regulator / supervisor**                          | Exercises statutory oversight, investigates breaches, orders remediation, imposes sanctions and coordinates with privacy, cybersecurity and sector regulators.                                                                  |
| **Accreditation body / conformity assessment body** | Assesses competence or conformity against defined criteria. Independence, scope, surveillance frequency and consequences of findings must be specified.                                                                         |
| **Registration Authority (RA)**                     | Identifies and authenticates applicants; validates evidence; approves, rejects, renews or initiates revocation requests. An RA is an optional PKI component to which a CA can delegate these functions \[18\]\[19\].            |
| **Certification Authority (CA)**                    | Issues and signs public-key certificates; protects CA keys; publishes certificate status; operates or controls revocation and certificate-policy processes. A CA may be one service within a broader TSP.                       |
| **Trust Service Provider (TSP)**                    | Provides one or more trust services, such as certificates for signatures or seals, timestamps, validation, preservation, electronic delivery or remote-signing services. The legally recognised service scope must be explicit. |
| **Trust-list / register operator**                  | Publishes authoritative, authenticated information about approved participants, service type, status, scope, assurance level, trust anchors, suspension, revocation and status history.                                         |
| **Certified-document / signing service**            | Provides the document workflow, signature activation, evidence package, validation or preservation. It may rely on a separate CA/TSP and must not overstate the legal effect of the resulting signature.                        |
| **User / holder / signatory**                       | Applies for or holds a credential, authorises a signature, presents attributes and exercises rights. The framework must address accessibility, delegation, recovery, complaints and alternatives.                               |
| **Relying party / verifier**                        | Makes a decision based on a credential, assertion or signed document. It must validate scope, status, assurance, intended use, time and transaction context - not only the cryptographic chain.                                 |

### Elements that make the framework work

The scope decisions lead to a connected set of rules and operating arrangements. The following overview identifies the principal elements and the later sections that should develop them. Section titles serve as navigation labels until the full chapter sequence is agreed.

| **Element**                          | **What it establishes**                                                                                                   | **Later section**                 |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| Policies and legal agreements        | The basis for participation, enforceable duties, permitted reliance, liability and remedies.                              | Policies and Legal Agreements     |
| Governance and operation             | Decision-making, accountable bodies, shared services, funding, change control, disputes and trust-mark ownership and use. | Governance Model                  |
| Participation and compliance         | Admission, evidence of compliance, periodic review, corrective action, suspension and exit.                               | Certification and Compliance      |
| Identity and service assurance       | The confidence needed in identity proofing, authentication, attributes, wallets and other services.                       | Identity Assurance Framework      |
| Technical trust and interoperability | Shared meanings, protocols, schemas, trust anchors, participant and credential status, and revocation mechanisms.         | Technical Standards and Protocols |
| Security and privacy                 | Role-specific safeguards, appropriate disclosure, incident response, continuity, records and user protection.             | Security and Privacy Requirements |
| Implementation examples              | How the elements fit together for particular services and institutional settings.                                         | Use Cases and Case Studies        |

Governance needs a sustainable operating model, but the architecture does not prescribe a non-profit body or a particular funding source. Funding shared infrastructure is a separate question from prices charged for individual services. Likewise, certification of a participant, certification of a product and ongoing supervision address different questions and should not be treated as interchangeable.

## Part 2. Principles

### A common core with controlled profiles

Where several sectors share the same foundations, a common core can define terminology, participation, status publication, incident handling and minimum protections. A sector profile can add requirements for a particular use, such as stronger assurance or specialised attributes.

The framework should define who approves profiles, how participants identify the applicable version, and how conflicting requirements are resolved. The architecture remains neutral about which entity categories and sectors an implementation must include; their inclusion should follow the use cases and applicable requirements.

## Part 3. Capability mapping

### Where Building Blocks fit in

This chapter applies those arrangements to the Identity, Wallet, eSignature, Consent and Registries Building Blocks (BBs). It explains what each BB needs to operate separately, where their responsibilities intersect, and which actions are necessary to bring the trust framework (TF) into operation.

A BB can be deployed independently while still relying on supporting services, authoritative information and accountable organisations. Independence therefore means that the selected service can operate without deploying all five BBs together. It does not mean that the service has no dependencies. A dependency may be provided by another BB or an existing service, provided that the adopted specification and framework rules permit it.

The minimum requirements below are a proposed operating baseline for this reference architecture. They complement the GovStack specifications; they do not replace their technical conformance requirements. Each implementation must record the specification versions, assurance profiles and external dependencies it adopts. Only the BBs and interactions needed for the agreed use case belong in its mandatory implementation scope.

#### A common foundation for every Building Block

Each BB needs a clear service boundary: what it does, who operates it, who may use it, and what another party may rely on. The framework authority owns the common rules. Providers remain responsible for delivering their services within those rules, including services they subcontract.

| **Foundation**               | **Minimum arrangement**                                                                                                                 |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Authority and accountability | A defined purpose, authority to perform the activity, accountable service owner and operator, and applicable participation obligations. |
| Rules and assurance          | A versioned service profile covering permitted users, data, assurance, interfaces, reliance conditions and acceptance criteria.         |
| Secure operation             | Controlled administrative access, protected keys and data, monitoring, recovery, continuity arrangements and incident contacts.         |
| Trust information            | A reliable way to identify counterparties and check the authority, keys and status relevant to their services.                          |
| Evidence and user protection | Proportionate records of decisions and changes, retention rules, accessible support, correction procedures and complaint routes.        |

These foundations can use shared infrastructure. The implementation should identify who supplies each dependency and what happens if it becomes unavailable. Operating funding, staffing and support hours must also be assigned before launch; software availability alone does not establish an operational service.

#### What each Building Block needs to function separately

##### Identity

The Identity BB supports foundational identity functions for natural persons, including enrolment, identity lifecycle management, authentication and authorised verification. Its specification distinguishes these functions from issuing verifiable credentials through the Wallet BB. \[22\]

**Minimum operating needs.** The identity provider needs accepted evidence sources, proofing and enrolment procedures, rules for identifiers and duplicate resolution, and an assurance profile. It also needs secure authenticator management, recovery, suspension and revocation procedures, controlled partner access, and an accountable route for correcting identity records.

**Responsible roles and evidence.** The identity provider operates the service; source custodians remain responsible for their source records. The framework authority defines the assurance and reliance rules. Evidence should show which checks support an identity decision, which assurance was achieved, and how recovery or a changed identity record affects later use.

**Separate operation.** Authentication or identity verification can serve an application directly. A wallet is not inherently necessary for that use case. A registry or another authorised source may supply evidence, but its accuracy, permitted use and availability must be established.

##### Wallet

The Wallet BB concerns digital credential services. Its operation involves distinct issuer, holder and verifier functions; the provider of the holder’s wallet does not automatically become the issuer of every credential it contains. \[23\]

**Minimum operating needs.** The ecosystem needs authorised issuers, defined credential meanings and formats, compatible issuance and presentation interfaces, and a way to establish the relevant parties’ authority and keys. The holder’s wallet needs protected storage, control over presentations, and lifecycle arrangements for device loss, recovery and migration. Holder binding, validity and status checks must follow the selected credential profile.

**Responsible roles and evidence.** The issuer stands behind the claims it issues. The wallet provider protects wallet functions and keys under its control. The verifier checks the presentation and decides whether it satisfies the service’s requirements. Issuance and verification evidence should identify the applicable profile and decision without unnecessarily retaining the full credential.

**Separate operation.** A wallet can connect to existing identity and credential services. Cryptographic protection of a credential does not inherently require deployment of the document eSignature BB. A user approving a presentation is also not, by itself, evidence that every subsequent use of the data has valid consent.

##### eSignature

The eSignature BB provides capabilities for creating and validating electronic signatures and associated trust services. Certificate management, protected signing operations and validation are relevant parts of its specification. \[24\]

**Minimum operating needs.** The implementation needs a defined signature or seal profile, an accepted basis for binding a person or organisation to signing authority, protected signing keys, and controlled activation of signing. Where certificates are used, it needs the applicable registration, certification and certificate status services. Validation must apply the selected trust policy. Trusted timestamps and preservation services are required where the profile or intended evidential use calls for them.

**Responsible roles and evidence.** The signatory authorises the signing act. The signing service operator protects the operation; the registration authority, certification authority and other trust service providers perform their assigned functions. The relying party or validation service records the validation result and relevant policy. Successful cryptographic validation does not alone establish authority to commit an organisation.

**Separate operation.** A signing service may use an existing approved identity service and operate without a wallet. Integration must still preserve the required identity, authority and signing controls.

##### Consent

The Consent BB supports the management of data policies and agreements, consent requests, capture, withdrawal, queries and audit records. \[25\] The framework must first establish which processing activities actually rely on consent and which have another applicable basis.

**Minimum operating needs.** Where consent applies, the service needs an identified consenter, a clear purpose, the relevant data and parties, the policy version, and an effective means to give, refuse and withdraw consent. It needs to communicate changes to the systems that use the data. Where representation is supported, the implementation must also establish the representative’s authority; it should not assume the BB supplies that authority.

**Responsible roles and evidence.** The responsible data controller defines the processing purpose and basis. The consent service operator maintains reliable consent records and status. Data providers and consumers enforce the resulting restrictions in their own processing. A stored consent record is insufficient if those systems continue to act on an obsolete decision.

**Separate operation.** Consent management can support existing applications without a wallet. It still needs an appropriate way to bind the consent action to the person concerned. Withdrawal must reach affected processing systems; it does not automatically undo earlier transactions or determine every record’s retention period.

##### Registries

The Registries BB provides capabilities for maintaining and accessing structured records. Its specification is evolving, so implementations must explicitly select their version and separate registry capabilities from related registration and workflow functions. \[26\]

**Minimum operating needs.** A registry needs a custodian, a defined subject and schema, accepted sources, and rules for creating, changing, correcting and accessing records. Provenance, record versions, quality controls, access decisions, recovery and change histories must be available at the level needed by the service. The framework must establish whether, and for which claims, the registry is authoritative.

**Responsible roles and evidence.** The registry custodian owns the records and their correction process. The technical operator protects storage and access. Authorised contributors remain accountable for the changes they submit. Consumers need enough information to judge the source, currency and permitted use of a retrieved record.

**Separate operation.** A registry can serve applications directly, subject to its access rules. A database does not become an authoritative source merely because it implements the BB. Similarly, using registry technology to store framework participants does not give that database the power to approve them.

##### Note on Information Mediator Building Block

A cusious and GovStack-informed reader may be asking whether The Information Mediator Building Block (IM BB further in the text) should be a part of this chapter as well. The IM BB can support exchanges between participating services through controlled service access, discovery and exchange records. For example, it may support an issuer retrieving attributes from an authoritative registry or a service receiving notifications of relevant status changes. These capabilities help implement decisions about which systems may communicate and provide evidence of their exchanges. Its role concerns communication between applications and services, rather than interactions between users and their wallets or other user-facing applications.

Where an implementation uses the IM, the trust framework should identify the responsible operator and the applicable participation, access, evidence and incident-management obligations. It should also define how framework decisions about admission, suspension or withdrawal affect service permissions, who implements those changes and how quickly they must take effect. Exchange records may support audit and dispute resolution whereas the framework should establish their retention, permitted use and evidential significance.

Registration with the IM and permission to access a service do not, by themselves, establish an organisation’s authority to issue credentials or determine the conditions under which others may rely on them. Similarly, successful delivery of a message does not establish the accuracy, assurance or legal effect of its contents. Those questions remain governed by the framework’s role, assurance and reliance rules. The IM therefore serves as supporting infrastructure where the selected architecture requires it, while this reference architecture focuses on the governance arrangements that make reliance on identity information and trust services justified and accountable.

## Part 4. Architecture views

### Governance model

The trust framework must be legally and operationally enforceable (see definition above). Technical interoperability alone is not sufficient: participants must know who is allowed to participate, which role they are allowed to perform, which rules apply to them, how their compliance is checked, what they are liable for, and what happens if they fail to follow the rules.

The legal model should be designed so that the trust framework can scale. A participant should not need to sign a separate bilateral contract with every other participant making the process cumbersome. Instead, the preferred model is a common set of framework rules, supported by accession agreements, role schedules, certification requirements, and technical policies. This is consistent with the way identity federation trust frameworks are often used to support multilateral agreements, shared responsibilities, information protection, relying party relationships, interoperability, and liability management.

The trust framework should require each participant to comply with all laws applicable to its role, jurisdiction, sector, and processing activity. The framework should require analysis of the following legal areas:

| **Legal area**                             | **Why it matters**                                                                                                               |
|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Digital identity law                       | Defines recognition, assurance, identity proofing, and use of identity credentials                                               |
| Electronic signature and trust service law | Defines legal effect of signatures, seals, timestamps, validation, preservation, and qualified trust services                    |
| Data protection and privacy law            | Defines lawful basis, data minimisation, user rights, controller/processor obligations, security, and breach notification        |
| Cybersecurity law                          | Defines security controls, incident reporting, critical infrastructure duties, and supervisory powers                            |
| Administrative law                         | Defines how public services may rely on digital identity, signatures, consent, and registries                                    |
| Evidence and records law                   | Defines whether digital records, credentials, logs, and signatures are admissible and how long they must be retained             |
| Consumer protection law                    | Protects users from misleading claims, unfair terms, exclusion, or hidden data practices                                         |
| Competition law                            | Prevents the trust framework from fixing prices, restricting entry, allocating markets, or becoming a cartel                     |
| Sector-specific law                        | Applies in sectors such as finance, health, education, telecoms, taxation, social protection, migration, and business registries |
| Accessibility and non-discrimination law   | Requires inclusive access, alternative channels, and reasonable accommodation                                                    |
| AML/CFT and KYC law                        | Applies where identity verification is used for financial services or regulated onboarding                                       |

#### Models for trust framework

##### 1. Statutory model

Under a statutory model, legislation or binding regulation recognises the framework, establishes the competent authority, defines the regulated activities and gives legal consequences to compliance or non-compliance. Participation may be mandatory for a regulated service or voluntary in form but necessary to obtain a protected status, public register entry, trust mark or legal presumption.

The United Kingdom Digital Verification Services Trust Framework is a current example. Version 1.0 sets rules for services seeking certification and was published under section 28 of the Data (Use and Access) Act 2025 as the first revised statutory publication. As of 10 July 2026, the final 1.0 publication is scheduled to enter into force when the first conformity assessment body is accredited to certify against it, no earlier than 1 September 2026 \[1\].

The European Digital Identity framework is another statutory example. Regulation (EU) 2024/1183 amended eIDAS and establishes the legal framework for interoperable European Digital Identity Wallets and new or expanded trust services, supported by implementing acts on certification, interoperability, trust infrastructure and technical specifications \[2\]\[3\].

##### 2. Administrative or government-policy model

Under an administrative or government-policy model, a ministry, regulator or digital-government agency issues an official policy, scheme rulebook, service rule or programme requirement. The instrument may not itself be legislation, but it becomes binding through approval, accreditation, procurement, API access, grant conditions, public-service terms or programme participation.

Australia’s former Trusted Digital Identity Framework illustrated this approach before the Digital ID Act 2024 commenced. It operated as a government accreditation and federation policy. Australia has since moved to a stronger statutory and operational structure: the Act commenced on 30 November 2024 and is supported by accreditation rules, system rules and data standards \[4\]. Administrative models remain useful for pilots and public-sector programmes, provided that the issuing authority has a clear legal basis and users retain enforceable rights.

##### 3. Contractual model

Under a contractual model, common rules become binding through one accession or participation agreement with the framework authority or operator. The participant accepts the core rules, relevant role schedule, technical profiles, security and privacy requirements, audit rules, change-management process, dispute-resolution mechanism, liability allocation and trust-mark conditions. This avoids requiring every participant to contract separately with every other participant.

The InCommon Federation is a strong example. Its participation agreement and referenced operating policies legally bind participants to common responsibilities and practice standards for creating, transmitting and using identity assertions; the federation operator authenticates participants, maintains signed trust-registry metadata, administers certifications and coordinates cross-participant incidents \[5\]\[6\]. REFEDS provides a broader directory of research and education federations using related approaches \[7\].

##### 4. Hybrid statutory-contractual model

A hybrid model uses law to establish authority, status, rights, supervision or minimum obligations, while contracts and operational rulebooks govern onboarding, detailed role duties, technical change, service levels, liability between participants and day-to-day enforcement. This often provides the best balance for high-assurance public-private ecosystems, but it requires careful hierarchy rules so that participants know which instrument prevails.

The United Kingdom Open Banking ecosystem illustrates a regulatory-operational hybrid. The regulatory mandate and payment-services framework are complemented by standards, conformance processes, onboarding and the Open Banking Directory, which Open Banking Limited describes as a trust framework of regulated providers at the centre of the ecosystem \[8\].

Australia’s current Digital ID system is also hybrid: legislation establishes the accreditation scheme, regulators, safeguards and enforcement powers, while rules and data standards govern participation and technical operation \[4\]. Finland’s strong electronic identification trust network combines statutory duties and supervision with broker relationships that remain based on bilateral contracts; it therefore demonstrates both the value and the scaling cost of leaving some operational relationships outside the common rulebook \[9\].

##### 5. Regional mutual-recognition and interoperability model

Under a regional mutual-recognition model, jurisdictions keep their national identity systems but agree to recognise defined credentials, authentication results, signatures or assurance levels from one another. The model normally uses common technical profiles, assurance mapping, metadata, trust lists, a gateway or broker, incident coordination and rules allocating cross-border liability. It is appropriate where sovereignty must be preserved and there is no single supranational legislator.

Consider that this is a trust network of trust networks. Individual participants need to first join a national trust network which can then decide to join a superstructure with their peers.

idLAC / Red GEALC is an emerging example in Latin America and the Caribbean. It is building a regional broker model through which a person can use a national digital identity to access services in another country. Public materials report technical feasibility and early mutual-recognition demonstrations, but the legal effect of the model still depends on national law, intergovernmental commitments and formal operating instruments \[10\]\[11\].

eduGAIN is a complementary example from research and higher education. It is an interfederation service governed through a policy framework, signed declarations, consolidated metadata and shared governance. On 10 July 2026, its public status page listed 84 participant federations \[12\]\[13\]. eduGAIN demonstrates scalable policy and metadata federation, but it does not by itself create state-to-state legal recognition of identity credentials.

##### 6. Voluntary self-regulatory or consortium model

Under a voluntary consortium model, an industry association, non-profit body, public-private partnership or multi-stakeholder group develops the framework. It becomes effective through market adoption, membership conditions, procurement, certification, relying-party demand or incorporation into contracts. This model supports rapid iteration and broad expertise, but its enforceability extends only as far as the adoption instruments and market incentives behind it.

The DIACC Pan-Canadian Trust Framework is an example. DIACC describes the PCTF as an open public resource, freely available for review and adoption, developed under neutral governance and designed for public- and private-sector interoperability \[14\].

##### 7. Accreditation or certification model (is usally part of the above as a trust assurance)

Accreditation and certification answer the question “How do we know a participant satisfies the rules?” They do not, by themselves, answer who has authority to make the rules, how non-participants are affected, what legal effect a transaction has, how liability is allocated or which court or regulator can impose remedies. They should therefore be designed as an assurance layer within one of the governance models above.

The Kantara Initiative Identity Assurance Framework is a certification-based example. Kantara issues trust marks following assessment and maintains a Trust Status List of approved providers, applicants and assessors \[15\]\[16\]. Australia similarly links accreditation to statutory obligations, data standards, a trust mark and regulator oversight \[4\].

NIST Special Publication 800-63-4 is a reference standard, not a complete legal trust framework. It defines risk-based requirements and guidance for identity proofing, authentication and federation. It becomes binding only when incorporated into law, procurement, accreditation, contracts or another enforceable instrument \[17\].

#### Choosing the appropriate model

Decision-makers should select a combination of models rather than search for a single label. The questions below identify the dominant governance layer and the overlays that are normally required.

| **Model**                                 | **Strengths**                                                                                                                      | **Trade-offs / risks**                                                                                                        | **Best fit and caution**                                                                                                                                                    |
|-------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Statutory**                             | High legal certainty; uniform minimum rights and duties; public enforcement; can create legal presumptions and official registers. | Legislative delay; rigidity; jurisdictional limits; risk of over-specification; substantial regulatory and compliance cost.   | Nationwide or economy-wide high-risk services, public powers, mandatory recognition, qualified trust services. Avoid relying on statute alone for fast-changing operations. |
| **Administrative / government policy**    | Fast to launch and amend; strong policy control; suitable for procurement and public-service pilots.                               | May have weaker permanence or private-sector reach; authority may be contested; rights and remedies can be fragmented.        | Government programmes and staged pilots. Use a migration path to statute or contract where long-term reliance or private participation grows.                               |
| **Contractual**                           | Flexible; scalable multilateral accession; can cross sectors and borders; detailed liability and operating rules.                  | Binds only signatories; governing-law and enforcement issues; weaker public legitimacy; possible bargaining imbalance.        | Sector-led federations where no enabling law exists. Add objective admission, audit, user protection and competition safeguards.                                            |
| **Hybrid statutory-contractual**          | Combines legal recognition and public oversight with adaptable operational rules and participant-level remedies.                   | Complex hierarchy; overlapping regulators; higher setup cost; risk of inconsistent instruments.                               | Mature public-private ecosystems and high-assurance national systems. Often the preferred default when transactions have significant legal or financial consequences.       |
| **Regional mutual recognition**           | Preserves sovereignty; enables cross-border scale; builds on existing national investment; can use gateways or federated metadata. | Difficult assurance equivalence; cross-border liability and dispute problems; weakest-link risk; slow political coordination. | Federation of sovereign national systems. Needs an intergovernmental or equivalent binding layer plus common assurance, trust-list and incident rules.                      |
| **Voluntary consortium**                  | Rapid innovation; broad expertise; technology neutrality; useful for standards and market coordination.                            | Limited coercive power; capture and competition risks; inconsistent uptake; reliance may be unclear.                          | Emerging markets, pre-legislative work and industry consensus. Do not use as the sole foundation for mandatory public decisions or high legal presumptions.                 |
| **Certification / accreditation overlay** | Independent evidence; measurable controls; market signal; supports procurement and ongoing surveillance.                           | Cost and entry barriers; checkbox compliance; assessor-quality risk; scope confusion; point-in-time evidence.                 | Use with any model where relying parties need comparable assurance. Never treat the certificate or trust mark as a substitute for legal effect, liability or user rights.   |

### Trust list

A trust list is an authenticated, maintained source of information used to decide whether a participant or service is trusted for a defined purpose. At minimum, it should identify the legal entity and service, the approved role and scope, assurance or qualification status, relevant certificates or identifiers, effective dates, suspension or revocation status, status history, governing policy and authoritative contact points.

A trust list is not automatically a legal register. Its effect depends on the instrument behind it. A list may have constitutive legal effect, evidential value, contractual effect inside a federation or only software-product effect. The rulebook must therefore state what a listing means, who may rely on it, whether reliance is mandatory or discretionary, how quickly status changes are published and which source prevails if a vendor trust store differs from an official register.

#### EU Trusted Lists

Under eIDAS, EU Member States establish, maintain and publish trusted lists of qualified trust service providers and their qualified services. These lists have constitutive effect: a provider and service are qualified only if they appear as qualified in a trusted list. The lists are signed or sealed and suitable for automated processing \[20\]. This is a statutory trust-list model, not merely a software convenience.

#### Adobe ATL

Adobe Certified Document Services (CDS) is a vendor trust programme enabled by an Adobe root certificate. It allows PDF signatures made with eligible certificates to validate automatically in Acrobat and Reader. Adobe introduced CDS in 2005; it preceded the Adobe Approved Trust List (AATL) \[21\]\[22\].

AATL is a broader Adobe programme under which Acrobat and Reader periodically obtain trusted root information for participating CAs and TSPs. A signature chaining to an AATL certificate can appear trusted in Adobe software. That product trust does not, by itself, establish that the signature is qualified, legally equivalent to a handwritten signature, valid for every transaction, or compliant with the law of every jurisdiction.

Adobe also integrates a supported subset of EU trusted-list information into Acrobat products. The underlying qualified status comes from the official Member State trusted lists and eIDAS—not from Adobe. A provider can therefore appear in both an official statutory list and a vendor trust programme, but the two listings have different legal sources and effects.

### Where the Building Blocks intersect

An intersection occurs when one service relies on a claim, decision or status produced by another. An API defines how information moves; the trust framework defines why the recipient may rely on it, what it must check and who answers for an error. The following handoffs apply when the corresponding functions are in scope.

**Figure 4.1. Where the Building Blocks intersect.**

| **Intersection**                        | **What crosses the boundary**                                                        | **Responsibility at the handoff**                                                                                                                               |
|-----------------------------------------|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Identity and Wallet                     | An identity or authentication result used to bind a holder to a credential.          | The identity provider states assurance and scope. The issuer checks that the result supports the intended issuance and holder binding.                          |
| Identity and eSignature                 | Evidence linking a signatory to an identity and, where needed, an organisation.      | The identity provider supplies evidence. The registration or signing service checks the required binding; organisational signing authority needs its own basis. |
| Identity and Consent                    | Evidence linking a consent action to the person concerned.                           | The identity service supports the link. The controller and consent operator ensure that the action covers the correct purpose, data and person.                 |
| Registries and Identity                 | Source records used in proofing or later identity updates.                           | The custodian supplies authorised, traceable records. The identity provider evaluates their quality, currency and evidential weight.                            |
| Registries and Wallet                   | Attributes used to issue or update credentials.                                      | The custodian maintains the source. The issuer determines whether it may issue the claim and how source changes affect existing credentials.                    |
| Wallet and eSignature                   | A credential used to support a signing process, or a wallet initiating that process. | The signing service checks the credential and signing authority. The signatory still authorises the particular signing act. This integration is conditional.    |
| Consent and data services               | A consent decision or withdrawal affecting release or use of data.                   | The consent service communicates status. Each affected provider or consumer enforces it before the relevant processing continues.                               |
| All BBs and framework trust information | Approved roles, service scope, keys, assurance and changes of status.                | The decision authority approves status. The register operator publishes it. Each consuming service checks it under the agreed freshness policy.                 |

The last row is a shared framework function, not a requirement that every deployment use the Registries BB as its trust register. As [Chapter 3](#trust-list) explains, participant approval, service approval and an individual credential’s or certificate’s status are different facts. A recipient may need more than one check.

### The bigger picture

The graph brings together **who governs trust** and **how the building blocks use that trust**.

The upper layer shows governance and assurance. Law, regulation, or intergovernmental agreements establish the basis for the framework. The Trust Framework Authority defines its rules, accreditation assesses compliance, and the regulator provides oversight. The framework operator manages participation, while the trust list records approved participants, their scope, and trust anchors.

**Shared trust framework services connect the two layers.** They provide common rules for approved roles, trusted keys, assurance, participant status, and changes across all five building blocks.

The lower layer shows operational relationships:

- **Registries** supply authoritative records and attributes.

- **Identity** establishes who a person is and provides identity assurance.

- **The credential issuer** uses relevant attributes to issue credentials to the wallet.

- **Wallet** supports holding and presenting credentials, alongside verification functions.

- **eSignature** supports signing and related trust services, including RA, CA, and TSP roles.

- **Consent** communicates consent status and withdrawal for processing that relies on consent.

Users interact with these services, and relying parties verify the resulting credentials or signed documents. The arrows show selected relationships rather than a mandatory sequence. The credential issuer, RA, CA, and TSP represent roles whose allocation can vary between deployments.

## Part 5. Interfaces and data profiles

Each implemented handoff needs an agreed meaning for the data, a versioned interface, permitted purposes, authenticated participants, freshness limits and an error response. The profile must also say how corrections and status changes propagate. An unchanged API can still produce an unsafe result if the parties interpret an attribute or assurance level differently.

Trust anchors must be established through an authenticated provisioning or verification process. A directory cannot establish its own authority simply by listing its own key. Availability rules should state whether cached status is acceptable, for how long, and when a transaction must stop or enter an authorised alternative process. These choices should reflect the use case and privacy requirements; universal live queries are not assumed.

## Part 6. Domain cross-functional concerns

### Assess risks and select proportionate controls

Assess risk across the service and its participants. Consider what happens if an identity is wrongly established, a source record is inaccurate, an approved issuer exceeds its authority, a verifier requests excessive data, a wallet is compromised or a status change arrives too late. Include exclusion, surveillance, misuse of legitimate access and loss of service, alongside fraud and technical compromise.

The scheme owner should maintain a risk register linking each harmful outcome to affected people and organisations, likelihood and impact, a risk owner, preventive and corrective controls, evidence of effectiveness and residual risk. Providers and relying parties contribute their service risks; the scheme owner determines how shared risks are accepted and escalated. Record who may accept residual risk and when reassessment is required.

| **Risk scenario**                                   | **Decision or control to define**                                                                             | **Evidence to review**                                                  |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| An issuer uses an outdated source record            | Source authority, acceptable age of data, correction notifications and the response for affected credentials. | Source agreement, freshness rule and a tested correction scenario.      |
| A legitimate verifier requests excessive attributes | Permitted purpose, minimum disclosure and responsibility for enforcing the request profile.                   | Approved request profile, privacy assessment and rejection tests.       |
| A key or service is compromised                     | Containment, authority to suspend, status publication deadlines and consumer response.                        | Incident procedure, role contacts and an exercised compromise scenario. |
| A person cannot use or recover a wallet             | Accessible alternatives and recovery checks that preserve the required assurance.                             | User testing, recovery evidence and a functioning support route.        |

### Levels of assurance for credential presentation

For each use case, the framework should state what the relying party needs confidence in and what evidence it will accept. A profile should distinguish how the issuer established the identity or attribute, how the presenter demonstrates their relationship to the credential where required, and how the verifier checks issuer authority, credential integrity, validity and status. Select the required assurance based on the consequences of accepting an invalid claim or the wrong person.

| Presentation setting | What the profile should specify |
| --- | --- |
| In person | Which checks the verifier performs on the credential and which checks, if any, a trained attendant performs in person. If the check takes place offline, define the maximum age of cached trust and status information and when verification must be deferred. |
| Online | How the wallet identifies the requester where required, how the verifier binds the response to the intended request and session, and what proof of holder binding is needed. A link on the same device and a QR code scanned from a second device can both support an online transaction. |

The presentation setting does not assign an assurance level. In-person checks contribute evidence only when the profile defines the procedure and the verifier carries it out. Where a deployment adopts an external assurance scheme, it should name the scheme and version, record which checks its levels cover, and document any equivalence before accepting assurance from another scheme. See [NIST SP 800-63-4](https://pages.nist.gov/800-63-4/sp800-63/dirm/) and [Commission Implementing Regulation (EU) 2015/1502](https://eur-lex.europa.eu/eli/reg_impl/2015/1502/oj) for examples of different approaches.

### Minimum responsibilities after launch

Trust remains valid only if changes reach the parties whose decisions depend on them. The framework operator coordinates this process, while providers and custodians remain responsible for their own systems. The rulebook must set notification, response and status freshness deadlines rather than leaving them to informal cooperation.

| **Event**                           | **Lead role and minimum response**                                                                                                                                                                                                              |
|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Source record correction            | Registry custodian corrects the record and communicates the change through authorised channels. Issuer evaluates affected credentials and updates, revokes or reissues them under the profile. Relying parties apply the agreed currency rules. |
| Consent withdrawal                  | Consent operator records and communicates withdrawal. The controller and affected providers or consumers enforce it for processing dependent on that consent and determine applicable retention duties.                                         |
| Key or service compromise           | Affected provider contains the incident and reports it. The authorised decision maker determines service restrictions; status operators publish changes. Consumers apply the required restrictions and preserve relevant evidence.              |
| Wallet loss or recovery             | Wallet provider applies the approved recovery process. Issuers rebind or reissue credentials where required. Recovery must preserve the required assurance rather than merely restore access to copied data.                                    |
| Participant suspension or exit      | Decision maker records the affected scope and effective time. Operator and register operator disable or update services as required, notify affected parties and maintain necessary historical evidence and continuity arrangements.            |
| Scheduled review or material change | Scheme owner and assessment function review continued compliance. Providers report significant changes. Operator coordinates version transitions, testing and updates before changed services are accepted.                                     |

A change in current service status does not by itself answer whether an earlier signature or transaction remains valid. The relevant policy must distinguish present permission to operate from historical evidence and validation at the relevant time. Status history and retention arrangements therefore form part of the operational design.

## Part 7. Patterns and worked examples

### A practical example

Consider a person applying for a public service using a digital proof of address. An authorised issuer creates the credential, the person holds it in a wallet, and the receiving agency checks it before using it in the application. The receiving agency is the relying party because it relies on information issued by another organisation.

The agency needs more than a file that its software can read. It needs to know whether the issuer may provide that type of information, what checks supported its issuance, whether the credential remains valid, and whether the information is suitable for this application. The person needs to understand what information the agency requests and how to correct an error or raise a complaint.

The trust framework sets the conditions for these decisions. It cannot guarantee that every statement is correct or that every participant will behave properly. It establishes the evidence, responsibilities and remedies that make reliance manageable. A cryptographic check can establish integrity and a relationship to a key; the framework explains why the organisation behind that key is acceptable for the intended purpose.

### Illustration from eIDAS

The EU eIDAS framework illustrates how related provisions can address different parts of the model. In Regulation (EU) No 910/2014, as amended, Articles 1 and 2 establish subject matter and scope; Article 5b addresses wallet relying-party registration; Articles 5c and 20 address wallet certification and supervision of qualified trust service providers; Article 22 addresses trusted lists; and Articles 46a and 46b establish supervisory arrangements. \[2\]

This is an illustration of how to locate framework elements, not a complete implementation checklist. A case study should also identify relevant implementing acts and technical specifications, their versions and their application dates. The EU categories and institutional arrangements do not become universal requirements of this reference architecture.

### Minimum process for establishing the trust framework

The following sequence turns the decisions in [Chapters 2](#part-0-front-matter-and-scope) and [3](#part-4-architecture-views) into an operational framework. Each step has a lead role and a tangible completion result. Tasks may be prepared in parallel, but approval and activation must respect their dependencies. One organisation may hold several roles where permitted; the decisions and responsibilities must remain distinguishable.

| **Step and lead role** | **Minimum action** | **Completion evidence** |
| --- | --- | --- |
| 1. Define scope Framework authority or scheme owner | Select the first use case, jurisdictions, users, BB functions and external dependencies. Define what relying parties may rely on and the consequences of failure. | Approved scope and risk assessment, including excluded uses. |
| 2. Establish authority Scheme owner with the competent legal or policy authority | Confirm the basis for the rules, participation, data use, recognition, remedies and enforcement. Put the necessary instruments in place. | Effective rulebook and applicable legal, administrative or contractual instruments. |
| 3. Allocate roles Scheme owner | Appoint the operator, admission decision maker, assessment function and trust register operator. Assign provider, custodian and relying party responsibilities, funding and escalation routes. | Named role owners with documented powers, resources and conflict controls. |
| 4. Adopt profiles Scheme owner, advised by providers and relying parties | Approve assurance, data meanings, interfaces, key management, status, privacy and retention requirements. Define acceptance, failure and change rules for each handoff. | Versioned profiles, dependency register and measurable acceptance criteria. |
| 5. Prepare services Framework operator and each service provider | Configure infrastructure, keys, authenticated trust anchors, access controls, status services and support. Prepare recovery and incident procedures. Providers submit their role evidence. | Configured test environment, service documentation and provider evidence packages. |
| 6. Assess readiness Authorised assessment function | Evaluate the required evidence and test compliance. Apply independent assessment or certification where the scheme requires it. Record and resolve blocking findings. | Assessment report against the adopted scope and version, with blocking findings closed. |
| 7. Decide admission Authorised admission decision maker | Approve or reject each participant and service for specified roles, scope and assurance. Confirm that participation obligations are effective. | Recorded decision, conditions, effective date and review date. Assessment alone is not admission. |
| 8. Publish and configure trust Trust register operator and participating providers | Publish approved service metadata, keys and status under controlled change. Configure consumers to obtain and verify the information. Mark test and production services clearly. | Verified publication and distribution. Approved, published and operational states are distinguishable. |
| 9. Test the complete service Framework operator with providers and relying parties | Test the user journey, reliance checks, status changes, recovery, complaints and incident escalation. Include rejection and outage cases as well as successful transactions. | Accepted test results, assigned residual risks and no unresolved launch blockers. |
| 10. Authorise and activate<br> Scheme owner; operator executes | Approve release for the tested scope. Activate production services and required status, support and monitoring. Schedule reviews and ensure users can obtain help. | Recorded launch decision and operational handover. Steps 1 to 9 are satisfied for the released scope. |

Negative tests should include an unapproved service, a revoked or expired credential, incorrect recipient binding where the profile requires it, stale source information, withdrawn consent, and an unavailable status service. Add signature validation and unauthorised signing tests when signing is in scope. Verify that the failure reaches the correct accountable role and produces the required service response.

A smaller framework may combine administrative functions and use proportionate evidence. It still needs explicit approval, trustworthy publication, effective checks and a means to correct failures. External accreditation is conditional on the chosen model; an accountable compliance decision is part of this minimum baseline.

### The minimum operating test

Before launch, the scheme owner should be able to answer five questions for every in-scope interaction: who is authorised to act, what evidence supports the action, what the recipient must check, who changes or withdraws that authority and what happens when a check fails. Each answer needs a named owner, an implemented procedure and evidence that the procedure works.

The minimum deliverable is therefore more than a set of connected BBs. It consists of an effective rulebook, assigned roles, versioned service profiles, assessed and admitted participants, verified trust information, tested transactions, and working change and incident procedures.

## Case study
### European Digital Identity Wallet under eIDAS

| **Case study field**                       | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name and context**                       | **European Digital Identity (EUDI) Wallet ecosystem.** This case examines the EU legal and architectural framework for individual wallet use across public and private services. It describes the framework and implementation arrangements, rather than confirming deployment in every Member State. ([EU Digital Identity Wallet -](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The%2BEuropean%2BDigital%2BIdentity%2BRegulation?utm_source=chatgpt.com))                                                             |
| **Purpose and scope**                      | The framework supports cross-border digital identification and the exchange of person identification data and electronic attestations of attributes. Wallet functionality also includes access to qualified electronic signing. This case focuses on obtaining and presenting identity information to a relying party. ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1183/oj?utm_source=chatgpt.com))                                                                                                                                                                     |
| **Actors and relationships**               | Principal actors include users, wallet providers, person identification data providers, attestation providers, authentic sources and relying parties. Registrars, certificate authorities, conformity assessment bodies and supervisors support their interactions. One organisation may perform several roles, subject to the applicable conditions. ([European Digital Identity](https://eudi.dev/latest/main/03-roles-within-the-eudi-wallet-ecosystem/?utm_source=chatgpt.com))                                                                                           |
| **Governance and operation**               | EU legislation provides common rules, while Member States organise national responsibilities. Implementing regulations address certification, relying-party registration, notification, security breaches and publication of certified wallet information. The architecture distinguishes institutional decisions from the technical services communicating them. ([EU Digital Identity Wallet -](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The%2BEuropean%2BDigital%2BIdentity%2BRegulation?utm_source=chatgpt.com)) |
| **Legal and contractual basis**            | Regulation (EU) No 910/2014, as amended by Regulation (EU) 2024/1183, establishes the legal foundation. Implementing acts provide more detailed rules. The Architecture and Reference Framework (ARF) describes the technical ecosystem. These instruments have different functions and should retain separate references and versions. ([EU Digital Identity Wallet -](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The%2BEuropean%2BDigital%2BIdentity%2BRegulation?utm_source=chatgpt.com))                           |
| **Assurance and trust information**        | The ecosystem distinguishes service registration, certificates used for authentication, trusted entities and individual attestation status. The ARF explicitly states that registration of an intended use does not itself authorise a relying party to request the corresponding attributes. Registration therefore provides information for reliance without replacing other necessary authority. ([European Digital Identity](https://eudi.dev/latest/main/06-trust-model/?utm_source=chatgpt.com))                                                                        |
| **Capabilities and BB mapping**            | **Analytical mapping:** identity establishment relates to the Identity BB. Issuance, holding and presentation relate to Wallet BB roles. Signing relates to eSignature, while authentic sources have similarities to Registries roles. Publication of service trust information remains a distinct architectural function whose specification coverage needs evaluation.                                                                                                                                                                                                      |
| **Information and transaction flow**       | **Illustrative journey:** an individual obtains person identification data and an attestation from the relevant providers. A relying party requests information. The wallet authenticates the requesting party and supports user approval of disclosure. The recipient evaluates the evidence and then applies its service-specific decision rules. ([European Digital Identity](https://eudi.dev/latest/main/03-roles-within-the-eudi-wallet-ecosystem/?utm_source=chatgpt.com))                                                                                             |
| **Privacy and user control**               | The Regulation provides for selective disclosure, user control and a transaction dashboard. It also supports requests for erasure and reporting suspicious requests. These controls distinguish the user’s presentation decision from the receiving organisation’s wider processing responsibilities. ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1183/oj?utm_source=chatgpt.com))                                                                                                                                                                                      |
| **Changes, incidents and continuity**      | The ARF describes wallet and attestation revocation, relevant key relationships and migration. Migration of device-bound evidence can require reissuance by its provider. Recovery therefore involves more than copying stored credential data to another device. ([European Digital Identity](https://eudi.dev/latest/main/06-trust-model/?utm_source=chatgpt.com))                                                                                                                                                                                                          |
| **Outcomes and limitations**               | The documented outcome is a common legal and architectural basis supported by implementing acts. This case does not establish uniform deployment, adoption or service performance across Member States. Technical references continue to evolve, making version control essential when comparing implementations. ([EU Digital Identity Wallet -](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The%2BEuropean%2BDigital%2BIdentity%2BRegulation?utm_source=chatgpt.com))                                                 |
| **Lessons for the reference architecture** | Separate identity, registration, authority, certification and credential validity in the information model. Connect each to its decision source and lifecycle. The case also shows why wallet recovery, status publication and relying-party checks need explicit interfaces and responsibilities.                                                                                                                                                                                                                                                                            |
| **Sources and versions**                   | [Regulation (EU) 2024/1183](https://eur-lex.europa.eu/eli/reg/2024/1183/oj). [Commission overview of the Regulation and implementing acts](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/915931811/The+European+Digital+Identity+Regulation). ARF [Chapter 3, Roles](https://eudi.dev/latest/main/03-roles-within-the-eudi-wallet-ecosystem/) and [Chapter 6, Trust model](https://eudi.dev/latest/main/06-trust-model/).                                                                                                           |

### UK digital verification services trust framework

| **Case study field**                       | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name and context**                       | **UK digital verification services (DVS) trust framework.** This case examines service certification and registration under the UK framework. The certification scheme records framework version 1.0 and scheme version 1.0.1 as live from **2 September 2026**. ([GOV.UK](https://www.gov.uk/guidance/certification-scheme-for-the-uk-digital-identity-and-attributes-trust-framework?utm_source=chatgpt.com))                                                                                                                             |
| **Purpose and scope**                      | The framework establishes common rules for services that check identities, provide attributes, hold information or support exchanges. It combines a common baseline with supplementary requirements for particular uses. ([GOV.UK](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release?utm_source=chatgpt.com))                                                                                                                |
| **Actors and relationships**               | Certifiable roles include identity, attribute, holder, orchestration and component service providers. Relying parties use their outputs. Relying parties do not themselves need framework certification, but contractual terms connect them to relevant responsibilities. ([GOV.UK](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release?utm_source=chatgpt.com))                                                               |
| **Governance and operation**               | The Office for Digital Identities and Attributes (OfDIA) manages the framework and certification scheme day to day. Conformity assessment bodies (CABs) independently assess services. The UK Accreditation Service (UKAS) accredits CABs. OfDIA maintains the statutory register on behalf of the Secretary of State. ([GOV.UK](https://www.gov.uk/guidance/certification-scheme-for-the-uk-digital-identity-and-attributes-trust-framework?utm_source=chatgpt.com))                                                                       |
| **Legal and contractual basis**            | The framework is published under section 28 of the Data (Use and Access) Act 2025. Contracts with relying parties allocate responsibilities and liability boundaries through flow-down terms. ([GOV.UK](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0?utm_source=chatgpt.com))                                                                                                                                                                                                            |
| **Assurance and trust information**        | Certification provides evidence that a service meets specified criteria. Registration is a separate step. Certificates supporting registration must come from UKAS-accredited CABs. The public register enables users and organisations to find services and check certification information. It does not establish the correctness of every identity or attribute transaction. ([GOV.UK](https://www.gov.uk/guidance/certification-scheme-for-the-uk-digital-identity-and-attributes-trust-framework?utm_source=chatgpt.com))              |
| **Capabilities and BB mapping**            | **Analytical mapping:** identity checking relates to Identity BB capabilities. Attribute provision can involve authoritative sources and credential issuance. Holder services resemble Wallet BB roles. Orchestration and component services illustrate supporting functions requiring separate specification mapping. The public register represents framework trust-information publication. These comparisons do not establish GovStack conformance.                                                                                     |
| **Information and transaction flow**       | **Illustrative journey:** a relying party requests identity or attribute verification. A provider performs the checks and supplies a result. A holder service may support reuse. The relying party applies its service rules. Certification and registration support provider selection alongside transaction-specific checks.                                                                                                                                                                                                              |
| **Privacy and user control**               | The framework distinguishes confirmation that a user understands processing from the controller’s lawful basis. It also requires accessible complaint procedures. ([GOV.UK](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release?utm_source=chatgpt.com))                                                                                                                                                                       |
| **Changes, incidents and continuity**      | Providers report relevant service changes through their CAB. Certificate amendments can require a new registration application. Register guidance links continued listing to valid certification and reapplication before expiry. The framework also provides for removal when certification is suspended or revoked. ([gov.uk](https://www.gov.uk/guidance/join-the-digital-verification-services-register?utm_source=chatgpt.com))                                                                                                        |
| **Outcomes and limitations**               | The case documents an operating certification and registration model. It provides a public mechanism for checking service status. The reviewed sources do not establish quantified reductions in fraud, costs or exclusion. Registration and certification should therefore remain scoped evidence, rather than general guarantees of service quality. ([GOV.UK](https://www.gov.uk/guidance/find-registered-digital-verification-services?utm_source=chatgpt.com))                                                                         |
| **Lessons for the reference architecture** | Separate assessment, certification, registration and transaction verification. Record the service, role, framework version and certification scope. Model how certificate changes affect published status. The contractual treatment of relying parties also shows how obligations can extend to actors outside the certification boundary.                                                                                                                                                                                                 |
| **Sources and versions**                   | [Trust framework version 1.0](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0), published 9 June 2026. [Certification scheme](https://www.gov.uk/guidance/certification-scheme-for-the-uk-digital-identity-and-attributes-trust-framework), updated 21 September 2026. [Register guidance](https://www.gov.uk/guidance/find-registered-digital-verification-services). [Joining and maintaining registration](https://www.gov.uk/guidance/join-the-digital-verification-services-register). |

### African Union Interoperability Framework for Digital ID

| **Case study field** | **Description** |
| --- | --- |
| **Name and context** | The African Union’s *Interoperability Framework for Digital ID* (February 2022) proposes a common basis for recognising digital proof of legal identity across Member States. |
| **Purpose and scope** | The proposal would allow people to prove their legal identity when accessing public or private services in another Member State. Member States retain responsibility for their national identity systems. |
| **Actors and relationships** | Member States endorse authoritative identity sources. An authoritative source may issue a credential itself or mandate another entity to do so. Individuals hold credentials, and relying parties verify them for service decisions. |
| **Governance and operation** | The proposal calls for shared participation rules, governance arrangements endorsed by Member States, and oversight. The detailed arrangements would need to be agreed by participating states. |
| **Legal and contractual basis** | The proposal envisages common rules and possible agreements between participants. Implementations need to establish the authority for issuance, recognition, data sharing and redress in each participating jurisdiction. |
| **Assurance and trust information** | The proposal connects assurance to the authoritative source, the issuance process, and the way a person holds and presents a credential. It also calls for evidence that sources meet minimum participation requirements. |
| **Capabilities and BB mapping** | **Analytical mapping:** Identity and Registries support national identity evidence. Wallet is one possible way to hold and present the credential. Verification depends on trusted information about issuers and their authority. |
| **Information and transaction flow** | **Illustrative journey:** an authorised issuer issues an Interoperable Digital Credential for Identity (IDC-ID) based on national identity records. The holder presents it to a service in another participating state. The verifier checks the credential and applies the service’s acceptance rules. |
| **Privacy and user control** | The proposal calls for minimising the attributes disclosed for a transaction and allowing people to disclose only the information the transaction requires. |
| **Changes, incidents and continuity** | The proposal calls for incident reporting and access to redress. Implementers should specify who communicates changes to issuer authority or credential status and how verifiers act on those changes. |
| **Outcomes and limitations** | The publication sets out a proposed framework and a phased roadmap. This case documents the design. Deployment and legal recognition must be established for the participating jurisdictions and services. |
| **Lessons for the reference architecture** | Cross-border reliance requires a common credential representation, recognised issuer authority and agreed assurance and acceptance rules. Each jurisdiction can retain control over its national identity system. |
| **Sources and versions** | African Union, [*AU Interoperability Framework for Digital ID*](https://au.int/sites/default/files/documents/43393-doc-AU_Interoperability_framework_for_D_ID_English.pdf), February 2022, especially sections 2 and 3. |

### Practical tools and further exploration

A deployer can turn this overview into a small set of working documents. These records connect the framework’s boundaries to implementation responsibilities and provide a basis for reviewing readiness.

A scope statement using the decisions in [Section 2.4](#define-the-framework-boundary-first), including explicit exclusions and any planned extensions.

A role and responsibility matrix identifying the accountable institution, required evidence and supporting service for each role.

A rules and evidence register linking each obligation to its legal or contractual basis, responsible participant, compliance evidence and review process.

A participant lifecycle map covering admission, status publication, review, suspension and exit, including the effect on existing credentials.

A gap and decision log recording missing arrangements, dependencies, owners and decisions still required.

Related GovStack Building Block specifications should guide the technical implementation. The following sources provide different perspectives for further exploration; none substitutes for defining the implementation’s own scope and responsibilities.

NIST IR 8149, Developing Trust Frameworks to Support Identity Federations (2018), introduces trust frameworks in the context of identity federation. It is a useful starting point for federation-based services. \[3\]

The UK digital verification services trust framework, version 1.0, provides an example of rules supporting service certification. Record the applicable version and commencement conditions when developing a case study. \[4\]

The iSHARE Trust Framework, version 3.0, offers a data-sharing perspective focused on identification, authentication and authorisation to business data attributes. \[5\]

Icebreaker One describes the relationship between a shared trust framework and use-case-specific schemes. This provides a useful comparison for the common-core and profile approach. \[6\]
