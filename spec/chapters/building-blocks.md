# Where Building Blocks Fit In

{% hint style="warning" %}
Status of this page: **draft**.
{% endhint %}

This chapter applies those arrangements to the Identity, Wallet, eSignature, Consent and Registries Building Blocks (BBs). It explains what each BB needs to operate separately, where their responsibilities intersect, and which actions are necessary to bring the trust framework (TF) into operation.

A BB can be deployed independently while still relying on supporting services, authoritative information and accountable organisations. Independence therefore means that the selected service can operate without deploying all five BBs together. It does not mean that the service has no dependencies. A dependency may be provided by another BB or an existing service, provided that the adopted specification and framework rules permit it.

The minimum requirements below are a proposed operating baseline for this reference architecture. They complement the GovStack specifications; they do not replace their technical conformance requirements. Each implementation must record the specification versions, assurance profiles and external dependencies it adopts. Only the BBs and interactions needed for the agreed use case belong in its mandatory implementation scope.

## 4.1 A common foundation for every Building Block

Each BB needs a clear service boundary: what it does, who operates it, who may use it, and what another party may rely on. The framework authority owns the common rules. Providers remain responsible for delivering their services within those rules, including services they subcontract.

| **Foundation** | **Minimum arrangement** |
| --- | --- |
| Authority and accountability | A defined purpose, authority to perform the activity, accountable service owner and operator, and applicable participation obligations. |
| Rules and assurance | A versioned service profile covering permitted users, data, assurance, interfaces, reliance conditions and acceptance criteria. |
| Secure operation | Controlled administrative access, protected keys and data, monitoring, recovery, continuity arrangements and incident contacts. |
| Trust information | A reliable way to identify counterparties and check the authority, keys and status relevant to their services. |
| Evidence and user protection | Proportionate records of decisions and changes, retention rules, accessible support, correction procedures and complaint routes. |

These foundations can use shared infrastructure. The implementation should identify who supplies each dependency and what happens if it becomes unavailable. Operating funding, staffing and support hours must also be assigned before launch; software availability alone does not establish an operational service.

## 4.2 What each Building Block needs to function separately

### 4.2.1 Identity

The Identity BB supports foundational identity functions for natural persons, including enrolment, identity lifecycle management, authentication and authorised verification. Its specification distinguishes these functions from issuing verifiable credentials through the Wallet BB. [\[34\]](../resources/references.md#r34)

**Minimum operating needs.** The identity provider needs accepted evidence sources, proofing and enrolment procedures, rules for identifiers and duplicate resolution, and an assurance profile. It also needs secure authenticator management, recovery, suspension and revocation procedures, controlled partner access, and an accountable route for correcting identity records.

**Responsible roles and evidence.** The identity provider operates the service; source custodians remain responsible for their source records. The framework authority defines the assurance and reliance rules. Evidence should show which checks support an identity decision, which assurance was achieved, and how recovery or a changed identity record affects later use.

**Separate operation.** Authentication or identity verification can serve an application directly. A wallet is not inherently necessary for that use case. A registry or another authorised source may supply evidence, but its accuracy, permitted use and availability must be established.

### 4.2.2 Wallet

The Wallet BB concerns digital credential services. Its operation involves distinct issuer, holder and verifier functions; the provider of the holder’s wallet does not automatically become the issuer of every credential it contains. [\[35\]](../resources/references.md#r35)

**Minimum operating needs.** The ecosystem needs authorised issuers, defined credential meanings and formats, compatible issuance and presentation interfaces, and a way to establish the relevant parties’ authority and keys. The holder’s wallet needs protected storage, control over presentations, and lifecycle arrangements for device loss, recovery and migration. Holder binding, validity and status checks must follow the selected credential profile.

**Responsible roles and evidence.** The issuer stands behind the claims it issues. The wallet provider protects wallet functions and keys under its control. The verifier checks the presentation and decides whether it satisfies the service’s requirements. Issuance and verification evidence should identify the applicable profile and decision without unnecessarily retaining the full credential.

**Separate operation.** A wallet can connect to existing identity and credential services. Cryptographic protection of a credential does not inherently require deployment of the document eSignature BB. A user approving a presentation is also not, by itself, evidence that every subsequent use of the data has valid consent.

### 4.2.3 eSignature

The eSignature BB provides capabilities for creating and validating electronic signatures and associated trust services. Certificate management, protected signing operations and validation are relevant parts of its specification. [\[36\]](../resources/references.md#r36)

**Minimum operating needs.** The implementation needs a defined signature or seal profile, an accepted basis for binding a person or organisation to signing authority, protected signing keys, and controlled activation of signing. Where certificates are used, it needs the applicable registration, certification and certificate status services. Validation must apply the selected trust policy. Trusted timestamps and preservation services are required where the profile or intended evidential use calls for them.

**Responsible roles and evidence.** The signatory authorises the signing act. The signing service operator protects the operation; the registration authority, certification authority and other trust service providers perform their assigned functions. The relying party or validation service records the validation result and relevant policy. Successful cryptographic validation does not alone establish authority to commit an organisation.

**Separate operation.** A signing service may use an existing approved identity service and operate without a wallet. Integration must still preserve the required identity, authority and signing controls.

### 4.2.4 Consent

The Consent BB supports the management of data policies and agreements, consent requests, capture, withdrawal, queries and audit records. [\[37\]](../resources/references.md#r37) The framework must first establish which processing activities actually rely on consent and which have another applicable basis. For one example, see Articles 6 and 7 of the GDPR. [\[38\]](../resources/references.md#r38)

**Minimum operating needs.** Where consent applies, the service needs an identified consenter, a clear purpose, the relevant data and parties, the policy version, and an effective means to give, refuse and withdraw consent. It needs to communicate changes to the systems that use the data. Where representation is supported, the implementation must also establish the representative’s authority; it should not assume the BB supplies that authority.

**Responsible roles and evidence.** The responsible data controller defines the processing purpose and basis. The consent service operator maintains reliable consent records and status. Data providers and consumers enforce the resulting restrictions in their own processing. A stored consent record is insufficient if those systems continue to act on an obsolete decision.

**Separate operation.** Consent management can support existing applications without a wallet. It still needs an appropriate way to bind the consent action to the person concerned. Withdrawal must reach affected processing systems; it does not automatically undo earlier transactions or determine every record’s retention period.

### 4.2.5 Registries

The Registries BB provides capabilities for maintaining and accessing structured records. Its specification is evolving, so implementations must explicitly select their version and separate registry capabilities from related registration and workflow functions. [\[39\]](../resources/references.md#r39)

**Minimum operating needs.** A registry needs a custodian, a defined subject and schema, accepted sources, and rules for creating, changing, correcting and accessing records. Provenance, record versions, quality controls, access decisions, recovery and change histories must be available at the level needed by the service. The framework must establish whether, and for which claims, the registry is authoritative.

**Responsible roles and evidence.** The registry custodian owns the records and their correction process. The technical operator protects storage and access. Authorised contributors remain accountable for the changes they submit. Consumers need enough information to judge the source, currency and permitted use of a retrieved record.

**Separate operation.** A registry can serve applications directly, subject to its access rules. A database does not become an authoritative source merely because it implements the BB. Similarly, using registry technology to store framework participants does not give that database the power to approve them.

### 4.2.6 Note on Information Mediator Building Block

The Information Mediator Building Block (IM BB) can support exchanges between participating services through controlled service access, discovery and exchange records. For example, it may support an issuer retrieving attributes from an authoritative registry or a service receiving notifications of relevant status changes. These capabilities help implement decisions about which systems may communicate and provide evidence of their exchanges. Its role concerns communication between applications and services, rather than interactions between users and their wallets or other user-facing applications. [\[40\]](../resources/references.md#r40)

Where an implementation uses the IM, the trust framework should identify the responsible operator and the applicable participation, access, evidence and incident-management obligations. It should also define how framework decisions about admission, suspension or withdrawal affect service permissions, who implements those changes and how quickly they must take effect. Exchange records may support audit and dispute resolution whereas the framework should establish their retention, permitted use and evidential significance.

Registration with the IM and permission to access a service do not, by themselves, establish an organisation’s authority to issue credentials or determine the conditions under which others may rely on them. Similarly, successful delivery of a message does not establish the accuracy, assurance or legal effect of its contents. Those questions remain governed by the framework’s role, assurance and reliance rules. The IM therefore serves as supporting infrastructure where the selected architecture requires it, while this reference architecture focuses on the governance arrangements that make reliance on identity information and trust services justified and accountable.

## 4.3 Where the Building Blocks intersect

An intersection occurs when one service relies on a claim, decision or status produced by another. An API defines how information moves; the trust framework defines why the recipient may rely on it, what it must check and who answers for an error. The following handoffs apply when the corresponding functions are in scope.

<figure><img src="../.gitbook/assets/bb_in_ra.png" alt="Connections between the Identity, Wallet, eSignature, Consent and Registries Building Blocks"><figcaption><p>Figure 4.1. Where the Building Blocks intersect.</p></figcaption></figure>

| **Intersection** | **What crosses the boundary** | **Responsibility at the handoff** |
| --- | --- | --- |
| Identity and Wallet | An identity or authentication result used to bind a holder to a credential. | The identity provider states assurance and scope. The issuer checks that the result supports the intended issuance and holder binding. |
| Identity and eSignature | Evidence linking a signatory to an identity and, where needed, an organisation. | The identity provider supplies evidence. The registration or signing service checks the required binding; organisational signing authority needs its own basis. |
| Identity and Consent | Evidence linking a consent action to the person concerned. | The identity service supports the link. The controller and consent operator ensure that the action covers the correct purpose, data and person. |
| Registries and Identity | Source records used in proofing or later identity updates. | The custodian supplies authorised, traceable records. The identity provider evaluates their quality, currency and evidential weight. |
| Registries and Wallet | Attributes used to issue or update credentials. | The custodian maintains the source. The issuer determines whether it may issue the claim and how source changes affect existing credentials. |
| Wallet and eSignature | A credential used to support a signing process, or a wallet initiating that process. | The signing service checks the credential and signing authority. The signatory still authorises the particular signing act. This integration is conditional. |
| Consent and data services | A consent decision or withdrawal affecting release or use of data. | The consent service communicates status. Each affected provider or consumer enforces it before the relevant processing continues. |
| All BBs and framework trust information | Approved roles, service scope, keys, assurance and changes of status. | The decision authority approves status. The register operator publishes it. Each consuming service checks it under the agreed freshness policy. |

The last row is a shared framework function, not a requirement that every deployment use the Registries BB as its trust register. As the [governance chapter](governance-model.md#trust-list) explains, participant approval, service approval and an individual credential’s or certificate’s status are different facts. A recipient may need more than one check.

Each implemented handoff needs an agreed meaning for the data, a versioned interface, permitted purposes, authenticated participants, freshness limits and an error response. The profile must also say how corrections and status changes propagate. An unchanged API can still produce an unsafe result if the parties interpret an attribute or assurance level differently.

Trust anchors must be established through an authenticated provisioning or verification process. A directory cannot establish its own authority simply by listing its own key. Availability rules should state whether cached status is acceptable, for how long, and when a transaction must stop or enter an authorised alternative process. These choices should reflect the use case and privacy requirements; universal live queries are not assumed. [\[5\]](../resources/references.md#r05) [\[41\]](../resources/references.md#r41)

## 4.4 The bigger picture

<figure><img src="../.gitbook/assets/trust_framework_overview.svg" alt="Trust framework governance, shared trust services and Building Block roles"><figcaption></figcaption></figure>

The graph brings together **who governs trust** and **how the building blocks use that trust**.

The upper layer shows governance and assurance. Law, regulation, or intergovernmental agreements establish the basis for the framework. The Trust Framework Authority defines its rules, accreditation assesses compliance, and the regulator provides oversight. The framework operator manages participation, while the trust list records approved participants, their scope, and trust anchors.

**Shared trust framework services connect the two layers.** They provide common rules for approved roles, trusted keys, assurance, participant status, and changes across all five building blocks.

The lower layer shows operational relationships:

- **Registries** supply authoritative records and attributes.

- **Identity** establishes who a person is and provides identity assurance.

- **The credential issuer** uses relevant attributes to issue credentials to the wallet. [\[42\]](../resources/references.md#r42)

- **Wallet** supports holding and presenting credentials, alongside verification functions.

- **eSignature** supports signing and related trust services, including RA, CA, and TSP roles.

- **Consent** communicates consent status and withdrawal for processing that relies on consent.

Users interact with these services, and relying parties verify the resulting credentials or signed documents. The arrows show selected relationships rather than a mandatory sequence. The credential issuer, RA, CA, and TSP represent roles whose allocation can vary between deployments.

## 4.5 Minimum process for establishing the trust framework

The following sequence turns the decisions in the [reference architecture](reference-architecture.md) and [governance](governance-model.md) chapters into an operational framework. Each step has a lead role and a tangible completion result. Tasks may be prepared in parallel, but approval and activation must respect their dependencies. One organisation may hold several roles where permitted; the decisions and responsibilities must remain distinguishable.

| **Step and lead role** | **Minimum action** | **Completion evidence** |
| --- | --- | --- |
| 1. Define scope (Framework authority or scheme owner) | Select the first use case, jurisdictions, users, BB functions and external dependencies. Define what relying parties may rely on and the consequences of failure. | Approved scope and risk assessment, including excluded uses. |
| 2. Establish authority (Scheme owner with the competent legal or policy authority) | Confirm the basis for the rules, participation, data use, recognition, remedies and enforcement. Put the necessary instruments in place. | Effective rulebook and applicable legal, administrative or contractual instruments. |
| 3. Allocate roles (Scheme owner) | Appoint the operator, admission decision maker, assessment function and trust register operator. Assign provider, custodian and relying party responsibilities, funding and escalation routes. | Named role owners with documented powers, resources and conflict controls. |
| 4. Adopt profiles (Scheme owner, advised by providers and relying parties) | Approve assurance, data meanings, interfaces, key management, status, privacy and retention requirements. Define acceptance, failure and change rules for each handoff. | Versioned profiles, dependency register and measurable acceptance criteria. |
| 5. Prepare services (Framework operator and each service provider) | Configure infrastructure, keys, authenticated trust anchors, access controls, status services and support. Prepare recovery and incident procedures. Providers submit their role evidence. | Configured test environment, service documentation and provider evidence packages. |
| 6. Assess readiness (Authorised assessment function) | Evaluate the required evidence and test compliance. Apply independent assessment or certification where the scheme requires it. Record and resolve blocking findings. | Assessment report against the adopted scope and version, with blocking findings closed. |
| 7. Decide admission (Authorised admission decision maker) | Approve or reject each participant and service for specified roles, scope and assurance. Confirm that participation obligations are effective. | Recorded decision, conditions, effective date and review date. Assessment alone is not admission. |
| 8. Publish and configure trust (Trust register operator and participating providers) | Publish approved service metadata, keys and status under controlled change. Configure consumers to obtain and verify the information. Mark test and production services clearly. | Verified publication and distribution. Approved, published and operational states are distinguishable. |
| 9. Test the complete service (Framework operator with providers and relying parties) | Test the user journey, reliance checks, status changes, recovery, complaints and incident escalation. Include rejection and outage cases as well as successful transactions. | Accepted test results, assigned residual risks and no unresolved launch blockers. |
| 10. Authorise and activate (Scheme owner; operator executes) | Approve release for the tested scope. Activate production services and required status, support and monitoring. Schedule reviews and ensure users can obtain help. | Recorded launch decision and operational handover. Steps 1 to 9 are satisfied for the released scope. |

Negative tests should include an unapproved service, a revoked or expired credential, incorrect recipient binding where the profile requires it, stale source information, withdrawn consent, and an unavailable status service. Add signature validation and unauthorised signing tests when signing is in scope. Verify that the failure reaches the correct accountable role and produces the required service response.

A smaller framework may combine administrative functions and use proportionate evidence. It still needs explicit approval, trustworthy publication, effective checks and a means to correct failures. External accreditation is conditional on the chosen model; an accountable compliance decision is part of this minimum baseline.

## 4.6 Minimum process for a service transaction

The proof-of-address example from the [reference architecture](reference-architecture.md#id-2.1-a-practical-example) shows the responsibilities in use. An authorised issuer draws on a registry, issues a credential to a wallet, and a public service verifies the credential. Issuance and presentation are separate events; a new identity proofing exercise is not assumed for every presentation.

| **Step** | **Role and required action** | **Result or decision** |
| --- | --- | --- |
| 1. Define the request | Relying party: identify the minimum address information and assurance required, its permitted purpose and the acceptable credential profile. | A justified, understandable request to the user. |
| 2. Establish the holder | Identity provider and issuer: establish or reuse an acceptable identity result and bind the credential request to the intended holder. | Evidence sufficient for issuance under the agreed profile. |
| 3. Check the source | Registry custodian: supply the authorised address record and relevant provenance. Issuer: check currency, meaning and authority to issue. | An eligible claim or a rejection with a correction route. |
| 4. Issue the credential | Issuer: create and protect the credential, set validity and applicable status information, and deliver it through the approved issuance process. Wallet: receive and protect it. | A credential the holder can use within its defined scope. |
| 5. Present the information | Wallet and holder: check the relying party request under the profile and authorise the selected disclosure. Where processing relies on consent, capture valid consent through the agreed service. | A presentation limited to the justified request, with any necessary consent evidence. |
| 6. Verify and decide | Relying party or its verifier: check issuer authority, proof integrity, validity, required status and holder binding, recipient binding and freshness as applicable. Apply the service’s eligibility rules separately. | An acceptance or rejection with a traceable reason. Valid proof does not automatically establish eligibility. |
| 7. Sign if required | Signatory and signing service: perform a distinct authorised signing step if the application requires a signature. Relying party: validate it under the adopted policy. | A signature and validation evidence, only where this step is required. |
| 8. Complete and record | Relying party and relevant operators: deliver the result, retain proportionate evidence, communicate rejection or correction options, and apply access and retention controls. | An accountable service outcome and an accessible remedy. |

Steps 2 to 4 can precede the public service request if the holder already has a suitable credential. The verifier then evaluates that credential at presentation. Consent and eSignature are conditional branches, not compulsory stages of every wallet transaction. A direct registry query can also support a service without a wallet, but source authority, permitted access and reliance checks still need to be defined.

## 4.7 Minimum responsibilities after launch

Trust remains valid only if changes reach the parties whose decisions depend on them. The framework operator coordinates this process, while providers and custodians remain responsible for their own systems. The rulebook must set notification, response and status freshness deadlines rather than leaving them to informal cooperation.

| **Event** | **Lead role and minimum response** |
| --- | --- |
| Source record correction | Registry custodian corrects the record and communicates the change through authorised channels. Issuer evaluates affected credentials and updates, revokes or reissues them under the profile. Relying parties apply the agreed currency rules. |
| Consent withdrawal | Consent operator records and communicates withdrawal. The controller and affected providers or consumers enforce it for processing dependent on that consent and determine applicable retention duties. |
| Key or service compromise | Affected provider contains the incident and reports it. The authorised decision maker determines service restrictions; status operators publish changes. Consumers apply the required restrictions and preserve relevant evidence. |
| Wallet loss or recovery | Wallet provider applies the approved recovery process. Issuers rebind or reissue credentials where required. Recovery must preserve the required assurance rather than merely restore access to copied data. |
| Participant suspension or exit | Decision maker records the affected scope and effective time. Operator and register operator disable or update services as required, notify affected parties and maintain necessary historical evidence and continuity arrangements. |
| Scheduled review or material change | Scheme owner and assessment function review continued compliance. Providers report significant changes. Operator coordinates version transitions, testing and updates before changed services are accepted. |

A change in current service status does not by itself answer whether an earlier signature or transaction remains valid. The relevant policy must distinguish present permission to operate from historical evidence and validation at the relevant time. Status history and retention arrangements therefore form part of the operational design. For certificate-based examples, see the revocation and validation provisions in RFC 5280 and the qualified-signature validation provisions in eIDAS. [\[5\]](../resources/references.md#r05) [\[9\]](../resources/references.md#r09)

## 4.8 The minimum operating test

Before launch, the scheme owner should be able to answer five questions for every in-scope interaction: who is authorised to act, what evidence supports the action, what the recipient must check, who changes or withdraws that authority and what happens when a check fails. Each answer needs a named owner, an implemented procedure and evidence that the procedure works.

The minimum deliverable is therefore more than a set of connected BBs. It consists of an effective rulebook, assigned roles, versioned service profiles, assessed and admitted participants, verified trust information, tested transactions, and working change and incident procedures.
