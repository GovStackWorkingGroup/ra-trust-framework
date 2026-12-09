---
title: Reference Architecture
status: draft
---

This chapter explains how a trust framework works in practice and how deployers can define its boundaries. It introduces the main actors and elements, illustrates their relationships, and provides a starting checklist for implementation.

## Why a trust framework is needed

A trust framework gives organisations a shared basis for relying on information and services provided by others. It answers practical questions: who may participate, what each participant promises to do, what evidence supports those promises, and what happens when a participant fails to meet them. The rules become useful when organisations can apply them consistently and check whether they are being followed.

Without shared arrangements, every organisation may need to establish its own checks and agreements with every other organisation. A framework can reduce this duplication by providing common participation requirements, recognised evidence of compliance and a way to discover a participant’s current status. It also makes the limits of reliance explicit: approval for one service or level of assurance does not imply approval for every use.

The framework may bring together legislation, participation agreements, operational policies and technical specifications. It does not need to be a single document. What matters is that participants can identify the applicable provisions, the authority behind them, and how inconsistencies or changes are handled.

**A practical example**

Consider a person applying for a public service using a digital proof of address. An authorised issuer creates the credential, the person holds it in a wallet, and the receiving agency checks it before using it in the application. The receiving agency is the relying party because it relies on information issued by another organisation.

The agency needs more than a file that its software can read. It needs to know whether the issuer may provide that type of information, what checks supported its issuance, whether the credential remains valid, and whether the information is suitable for this application. The person needs to understand what information the agency requests and how to correct an error or raise a complaint.

The trust framework sets the conditions for these decisions. It cannot guarantee that every statement is correct or that every participant will behave properly. It establishes the evidence, responsibilities and remedies that make reliance manageable. A cryptographic check can establish integrity and a relationship to a key; the framework explains why the organisation behind that key is acceptable for the intended purpose.

## Actors and their relationships

The main service roles are providers that issue identity information or attestations, users who hold or present them, and relying parties that verify and use them. Wallet providers, signature and seal providers, authoritative information sources and technical operators support these interactions where the service requires them.

Governance and oversight roles establish the rules, manage participation and assess compliance. These roles may belong to several institutions. An organisation may perform more than one role, but the framework should make its responsibilities and any conflicts of interest clear.

![](../assets/actors_and_relationships.png)

In this illustrative model, an issuer and a relying party enter participation agreements with a governance entity under a common rulebook. The governance entity need not process the credential exchange. Trust information services make the relevant status and verification information available; the operator, publication arrangements and access controls depend on the implementation.

The diagram simplifies the ecosystem. Wallet providers and other service providers may also need participation agreements. Users need appropriate protections and service terms even when they do not sign the framework’s participation agreement. Separate institutions may perform supervision and conformity assessment. Frameworks based on legislation or mixed legal arrangements can organise these relationships differently.

**Define the framework boundary first**

The boundary states what the framework governs and the purposes for which participants may rely on its services. Define services and use cases first, then map them to the relevant GovStack Building Blocks. Listing Building Blocks alone leaves questions about permitted use, eligibility and accountability unanswered.

For example, a Wallet Building Block may support several credential types, while a particular trust framework covers only proof of address for specified public services. The implementation should document that distinction and make exclusions visible.

Use the following to agree the boundary before drafting detailed participation rules. Record the decision, its basis and its owner for each item. Requirements will depend on the implementer's jurisdiction, sector and service risks.

|  |  |
| --- | --- |
| **Scope decision** | **What the implementation should document** |
| Services and purposes | Covered services, accepted uses, exclusions and the Building Blocks that support them. Distinguish framework coverage from statutory regulation. |
| Geography and jurisdiction | Where providers and relying parties may operate; applicable law, governing law for agreements, and any conditions for recognition across borders. |
| Sector and users | Target sectors and service users, sector-specific obligations, and whether a sector profile is needed. |
| Entities and representation | Whether coverage includes natural persons, legal persons, representatives or other entities. Define evidence of authority where someone acts for another. |
| Participant eligibility | Eligible public and private organisations, roles they may perform, and geographical or other restrictions on admission. |
| Rights and obligations | Operational, technical, security, privacy and incident-management duties for each role, including protections for users. |
| Assurance and reliance | Required evidence and assurance for each use, validity and status checks, and the limits of permitted reliance. |
| Accountability and remedy | Responsibility for errors, loss and misuse; liability arrangements; complaint and dispute routes; and the bodies responsible for decisions. |

 

Geography involves more than a country name. Matching technical protocols does not by itself establish recognition between frameworks. Cross-border arrangements should address the basis for acceptance, assurance equivalence, accountability, supervision and the exchange of status information.

**Scope decisions and framework layers**

Use the following checklist to agree the boundary before drafting detailed participation rules. Record the decision, its basis and its owner for each item. Requirements will depend on the implementer’s jurisdiction, sector and service risks.

|  |  |
| --- | --- |
| **Scope decision** | **What the implementation should document** |
| Services and purposes | Covered services, accepted uses, exclusions and the Building Blocks that support them. Distinguish framework coverage from statutory regulation. |
| Geography and jurisdiction | Where providers and relying parties may operate; applicable law, governing law for agreements, and any conditions for recognition across borders. |
| Sector and users | Target sectors and service users, sector-specific obligations, and whether a sector profile is needed. |
| Entities and representation | Whether coverage includes natural persons, legal persons, representatives or other entities. Define evidence of authority where someone acts for another. |
| Participant eligibility | Eligible public and private organisations, roles they may perform, and geographical or other restrictions on admission. |
| Rights and obligations | Operational, technical, security, privacy and incident-management duties for each role, including protections for users. |
| Assurance and reliance | Required evidence and assurance for each use, validity and status checks, and the limits of permitted reliance. |
| Accountability and remedy | Responsibility for errors, loss and misuse; liability arrangements; complaint and dispute routes; and the bodies responsible for decisions. |


Geography involves more than a country name. Matching technical protocols does not by itself establish recognition between frameworks. Cross-border arrangements should address the basis for acceptance, assurance equivalence, accountability, supervision and the exchange of status information.

## Assess risks and select proportionate controls

Assess risk across the service and its participants. Consider what happens if an identity is wrongly established, a source record is inaccurate, an approved issuer exceeds its authority, a verifier requests excessive data, a wallet is compromised or a status change arrives too late. Include exclusion, surveillance, misuse of legitimate access and loss of service, alongside fraud and technical compromise. 

The scheme owner should maintain a risk register linking each harmful outcome to affected people and organisations, likelihood and impact, a risk owner, preventive and corrective controls, evidence of effectiveness and residual risk. Providers and relying parties contribute their service risks; the scheme owner determines how shared risks are accepted and escalated. Record who may accept residual risk and when reassessment is required.

|  |  |  |
| --- | --- | --- |
| **Risk scenario** | **Decision or control to define** | **Evidence to review** |
| An issuer uses an outdated source record | Source authority, acceptable age of data, correction notifications and the response for affected credentials. | Source agreement, freshness rule and a tested correction scenario. |
| A legitimate verifier requests excessive attributes | Permitted purpose, minimum disclosure and responsibility for enforcing the request profile. | Approved request profile, privacy assessment and rejection tests. |
| A key or service is compromised | Containment, authority to suspend, status publication deadlines and consumer response. | Incident procedure, role contacts and an exercised compromise scenario. |
| A person cannot use or recover a wallet | Accessible alternatives and recovery checks that preserve the required assurance. | User testing, recovery evidence and a functioning support route. |

**A common core with controlled profiles**

Where several sectors share the same foundations, a common core can define terminology, participation, status publication, incident handling and minimum protections. A sector profile can add requirements for a particular use, such as stronger assurance or specialised attributes.

The framework should define who approves profiles, how participants identify the applicable version, and how conflicting requirements are resolved. The architecture remains neutral about which entity categories and sectors an implementation must include; their inclusion should follow the use cases and applicable requirements.

**Elements that make the framework work**

The scope decisions lead to a connected set of rules and operating arrangements. The following overview identifies the principal elements and the later sections that should develop them. Section titles serve as navigation labels until the full chapter sequence is agreed.

|  |  |  |
| --- | --- | --- |
| **Element** | **What it establishes** | **Later section** |
| Policies and legal agreements | The basis for participation, enforceable duties, permitted reliance, liability and remedies. | Policies and Legal Agreements |
| Governance and operation | Decision-making, accountable bodies, shared services, funding, change control, disputes and trust-mark ownership and use. | Governance Model |
| Participation and compliance | Admission, evidence of compliance, periodic review, corrective action, suspension and exit. | Certification and Compliance |
| Identity and service assurance | The confidence needed in identity proofing, authentication, attributes, wallets and other services. | Identity Assurance Framework |
| Technical trust and interoperability | Shared meanings, protocols, schemas, trust anchors, participant and credential status, and revocation mechanisms. | Technical Standards and Protocols |
| Security and privacy | Role-specific safeguards, appropriate disclosure, incident response, continuity, records and user protection. | Security and Privacy Requirements |
| Implementation examples | How the elements fit together for particular services and institutional settings. | Use Cases and Case Studies |


Governance needs a sustainable operating model, but the architecture does not prescribe a non-profit body or a particular funding source. Funding shared infrastructure is a separate question from prices charged for individual services. Likewise, certification of a participant, certification of a product and ongoing supervision address different questions and should not be treated as interchangeable.

**Illustration from eIDAS**

The EU eIDAS framework illustrates how related provisions can address different parts of the model. In Regulation (EU) No 910/2014, as amended, Articles 1 and 2 establish subject matter and scope; Article 5b addresses wallet relying-party registration; Articles 5c and 20 address wallet certification and supervision of qualified trust service providers; Article 22 addresses trusted lists; and Articles 46a and 46b establish supervisory arrangements. \[2\]

This is an illustration of how to locate framework elements, not a complete implementation checklist. A case study should also identify relevant implementing acts and technical specifications, their versions and their application dates. The EU categories and institutional arrangements do not become universal requirements of this reference architecture.

**Practical tools and further exploration**

A deployer can turn this overview into a small set of working documents. These records connect the framework’s boundaries to implementation responsibilities and provide a basis for reviewing readiness.

A scope statement using the decisions in Section 2.4, including explicit exclusions and any planned extensions.

A role and responsibility matrix identifying the accountable institution, required evidence and supporting service for each role.

A rules and evidence register linking each obligation to its legal or contractual basis, responsible participant, compliance evidence and review process.

A participant lifecycle map covering admission, status publication, review, suspension and exit, including the effect on existing credentials.

A gap and decision log recording missing arrangements, dependencies, owners and decisions still required.

Related GovStack Building Block specifications should guide the technical implementation. The following sources provide different perspectives for further exploration; none substitutes for defining the implementation’s own scope and responsibilities.

NIST IR 8149, Developing Trust Frameworks to Support Identity Federations (2018), introduces trust frameworks in the context of identity federation. It is a useful starting point for federation-based services. \[3\]

The UK digital verification services trust framework, version 1.0, provides an example of rules supporting service certification. Record the applicable version and commencement conditions when developing a case study. \[4\]

The iSHARE Trust Framework, version 3.0, offers a data-sharing perspective focused on identification, authentication and authorisation to business data attributes. \[5\]

Icebreaker One describes the relationship between a shared trust framework and use-case-specific schemes. This provides a useful comparison for the common-core and profile approach. \[6\]

**References**

\[2\] European Union. Regulation (EU) No 910/2014, consolidated text dated 18 October 2024, incorporating Regulation (EU) 2024/1183. <https://eur-lex.europa.eu/eli/reg/2014/910/2024-10-18/eng>

\[3\] Temoshok, D. and Abruzzi, C. (2018). Developing Trust Frameworks to Support Identity Federations. NIST IR 8149. <https://doi.org/10.6028/NIST.IR.8149>

\[4\] UK Government. UK digital verification services trust framework (1.0), publication updated 9 June 2026. <https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0> 

\[5\] iSHARE. iSHARE Trust Framework, version 3.0. <https://framework.ishare.eu/> 

\[6\] Icebreaker One. Trust Framework, version dated 5 March 2025. <https://ib1.org/definitions/trust-framework/>
