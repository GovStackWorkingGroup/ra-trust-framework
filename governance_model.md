---
title: Governance Model
status: draft
---

The trust framework must be legally and operationally enforceable (see definition above). Technical interoperability alone is not sufficient: participants must know who is allowed to participate, which role they are allowed to perform, which rules apply to them, how their compliance is checked, what they are liable for, and what happens if they fail to follow the rules.

The legal model should be designed so that the trust framework can scale. A participant should not need to sign a separate bilateral contract with every other participant making the process cumbersome. Instead, the preferred model is a common set of framework rules, supported by accession agreements, role schedules, certification requirements, and technical policies. This is consistent with the way identity federation trust frameworks are often used to support multilateral agreements, shared responsibilities, information protection, relying party relationships, interoperability, and liability management.

The trust framework should require each participant to comply with all laws applicable to its role, jurisdiction, sector, and processing activity. The framework should require analysis of the following legal areas:

| Legal area | Why it matters |
| --- | --- |
| Digital identity law | Defines recognition, assurance, identity proofing, and use of identity credentials |
| Electronic signature and trust service law | Defines legal effect of signatures, seals, timestamps, validation, preservation, and qualified trust services |
| Data protection and privacy law | Defines lawful basis, data minimisation, user rights, controller/processor obligations, security, and breach notification |
| Cybersecurity law | Defines security controls, incident reporting, critical infrastructure duties, and supervisory powers |
| Administrative law | Defines how public services may rely on digital identity, signatures, consent, and registries |
| Evidence and records law | Defines whether digital records, credentials, logs, and signatures are admissible and how long they must be retained |
| Consumer protection law | Protects users from misleading claims, unfair terms, exclusion, or hidden data practices |
| Competition law | Prevents the trust framework from fixing prices, restricting entry, allocating markets, or becoming a cartel |
| Sector-specific law | Applies in sectors such as finance, health, education, telecoms, taxation, social protection, migration, and business registries |
| Accessibility and non-discrimination law | Requires inclusive access, alternative channels, and reasonable accommodation |
| AML/CFT and KYC law | Applies where identity verification is used for financial services or regulated onboarding |

## Models for trust framework

1. Statutory model

Under a statutory model, legislation or binding regulation recognises the framework, establishes the competent authority, defines the regulated activities and gives legal consequences to compliance or non-compliance. Participation may be mandatory for a regulated service or voluntary in form but necessary to obtain a protected status, public register entry, trust mark or legal presumption.

The United Kingdom Digital Verification Services Trust Framework is a current example. Version 1.0 sets rules for services seeking certification and was published under section 28 of the Data (Use and Access) Act 2025 as the first revised statutory publication. As of 10 July 2026, the final 1.0 publication is scheduled to enter into force when the first conformity assessment body is accredited to certify against it, no earlier than 1 September 2026 \[1\].

The European Digital Identity framework is another statutory example. Regulation (EU) 2024/1183 amended eIDAS and establishes the legal framework for interoperable European Digital Identity Wallets and new or expanded trust services, supported by implementing acts on certification, interoperability, trust infrastructure and technical specifications \[2\]\[3\].

1. Administrative or government-policy model

Under an administrative or government-policy model, a ministry, regulator or digital-government agency issues an official policy, scheme rulebook, service rule or programme requirement. The instrument may not itself be legislation, but it becomes binding through approval, accreditation, procurement, API access, grant conditions, public-service terms or programme participation.

Australia’s former Trusted Digital Identity Framework illustrated this approach before the Digital ID Act 2024 commenced. It operated as a government accreditation and federation policy. Australia has since moved to a stronger statutory and operational structure: the Act commenced on 30 November 2024 and is supported by accreditation rules, system rules and data standards \[4\]. Administrative models remain useful for pilots and public-sector programmes, provided that the issuing authority has a clear legal basis and users retain enforceable rights.

1. Contractual model

Under a contractual model, common rules become binding through one accession or participation agreement with the framework authority or operator. The participant accepts the core rules, relevant role schedule, technical profiles, security and privacy requirements, audit rules, change-management process, dispute-resolution mechanism, liability allocation and trust-mark conditions. This avoids requiring every participant to contract separately with every other participant.

The InCommon Federation is a strong example. Its participation agreement and referenced operating policies legally bind participants to common responsibilities and practice standards for creating, transmitting and using identity assertions; the federation operator authenticates participants, maintains signed trust-registry metadata, administers certifications and coordinates cross-participant incidents \[5\]\[6\]. REFEDS provides a broader directory of research and education federations using related approaches \[7\].

1. Hybrid statutory-contractual model

A hybrid model uses law to establish authority, status, rights, supervision or minimum obligations, while contracts and operational rulebooks govern onboarding, detailed role duties, technical change, service levels, liability between participants and day-to-day enforcement. This often provides the best balance for high-assurance public-private ecosystems, but it requires careful hierarchy rules so that participants know which instrument prevails.

The United Kingdom Open Banking ecosystem illustrates a regulatory-operational hybrid. The regulatory mandate and payment-services framework are complemented by standards, conformance processes, onboarding and the Open Banking Directory, which Open Banking Limited describes as a trust framework of regulated providers at the centre of the ecosystem \[8\].

Australia’s current Digital ID system is also hybrid: legislation establishes the accreditation scheme, regulators, safeguards and enforcement powers, while rules and data standards govern participation and technical operation \[4\]. Finland’s strong electronic identification trust network combines statutory duties and supervision with broker relationships that remain based on bilateral contracts; it therefore demonstrates both the value and the scaling cost of leaving some operational relationships outside the common rulebook \[9\].

1. Regional mutual-recognition and interoperability model

Under a regional mutual-recognition model, jurisdictions keep their national identity systems but agree to recognise defined credentials, authentication results, signatures or assurance levels from one another. The model normally uses common technical profiles, assurance mapping, metadata, trust lists, a gateway or broker, incident coordination and rules allocating cross-border liability. It is appropriate where sovereignty must be preserved and there is no single supranational legislator.

Consider that this is a trust network of trust networks. Individual participants need to first join a national trust network which can then decide to join a superstructure with their peers.

idLAC / Red GEALC is an emerging example in Latin America and the Caribbean. It is building a regional broker model through which a person can use a national digital identity to access services in another country. Public materials report technical feasibility and early mutual-recognition demonstrations, but the legal effect of the model still depends on national law, intergovernmental commitments and formal operating instruments \[10\]\[11\].

eduGAIN is a complementary example from research and higher education. It is an interfederation service governed through a policy framework, signed declarations, consolidated metadata and shared governance. On 10 July 2026, its public status page listed 84 participant federations \[12\]\[13\]. eduGAIN demonstrates scalable policy and metadata federation, but it does not by itself create state-to-state legal recognition of identity credentials.

1. Voluntary self-regulatory or consortium model

Under a voluntary consortium model, an industry association, non-profit body, public-private partnership or multi-stakeholder group develops the framework. It becomes effective through market adoption, membership conditions, procurement, certification, relying-party demand or incorporation into contracts. This model supports rapid iteration and broad expertise, but its enforceability extends only as far as the adoption instruments and market incentives behind it.

The DIACC Pan-Canadian Trust Framework is an example. DIACC describes the PCTF as an open public resource, freely available for review and adoption, developed under neutral governance and designed for public- and private-sector interoperability \[14\].

1. Accreditation or certification model (is usally part of the above as a trust assurance)

Accreditation and certification answer the question “How do we know a participant satisfies the rules?” They do not, by themselves, answer who has authority to make the rules, how non-participants are affected, what legal effect a transaction has, how liability is allocated or which court or regulator can impose remedies. They should therefore be designed as an assurance layer within one of the governance models above.

The Kantara Initiative Identity Assurance Framework is a certification-based example. Kantara issues trust marks following assessment and maintains a Trust Status List of approved providers, applicants and assessors \[15\]\[16\]. Australia similarly links accreditation to statutory obligations, data standards, a trust mark and regulator oversight \[4\].

NIST Special Publication 800-63-4 is a reference standard, not a complete legal trust framework. It defines risk-based requirements and guidance for identity proofing, authentication and federation. It becomes binding only when incorporated into law, procurement, accreditation, contracts or another enforceable instrument \[17\].

**Choosing the appropriate model**

Decision-makers should select a combination of models rather than search for a single label. The questions below identify the dominant governance layer and the overlays that are normally required.

|  |  |  |  |
| --- | --- | --- | --- |
| **Model** | **Strengths** | **Trade-offs / risks** | **Best fit and caution** |
| **Statutory** | High legal certainty; uniform minimum rights and duties; public enforcement; can create legal presumptions and official registers. | Legislative delay; rigidity; jurisdictional limits; risk of over-specification; substantial regulatory and compliance cost. | Nationwide or economy-wide high-risk services, public powers, mandatory recognition, qualified trust services. Avoid relying on statute alone for fast-changing operations. |
| **Administrative / government policy** | Fast to launch and amend; strong policy control; suitable for procurement and public-service pilots. | May have weaker permanence or private-sector reach; authority may be contested; rights and remedies can be fragmented. | Government programmes and staged pilots. Use a migration path to statute or contract where long-term reliance or private participation grows. |
| **Contractual** | Flexible; scalable multilateral accession; can cross sectors and borders; detailed liability and operating rules. | Binds only signatories; governing-law and enforcement issues; weaker public legitimacy; possible bargaining imbalance. | Sector-led federations where no enabling law exists. Add objective admission, audit, user protection and competition safeguards. |
| **Hybrid statutory-contractual** | Combines legal recognition and public oversight with adaptable operational rules and participant-level remedies. | Complex hierarchy; overlapping regulators; higher setup cost; risk of inconsistent instruments. | Mature public-private ecosystems and high-assurance national systems. Often the preferred default when transactions have significant legal or financial consequences. |
| **Regional mutual recognition** | Preserves sovereignty; enables cross-border scale; builds on existing national investment; can use gateways or federated metadata. | Difficult assurance equivalence; cross-border liability and dispute problems; weakest-link risk; slow political coordination. | Federation of sovereign national systems. Needs an intergovernmental or equivalent binding layer plus common assurance, trust-list and incident rules. |
| **Voluntary consortium** | Rapid innovation; broad expertise; technology neutrality; useful for standards and market coordination. | Limited coercive power; capture and competition risks; inconsistent uptake; reliance may be unclear. | Emerging markets, pre-legislative work and industry consensus. Do not use as the sole foundation for mandatory public decisions or high legal presumptions. |
| **Certification / accreditation overlay** | Independent evidence; measurable controls; market signal; supports procurement and ongoing surveillance. | Cost and entry barriers; checkbox compliance; assessor-quality risk; scope confusion; point-in-time evidence. | Use with any model where relying parties need comparable assurance. Never treat the certificate or trust mark as a substitute for legal effect, liability or user rights. |

## Actors

Roles should be defined functionally. One organisation may perform several roles, but each role must have a separate scope, control set, evidence requirement and liability allocation. Combining roles is not inherently wrong; the risk arises when responsibilities, conflicts of interest or audit boundaries are unclear.

![](../assets/ra_actors.png)

|  |  |
| --- | --- |
| **Actor** | **Core responsibility** |
| **Legislature / intergovernmental parties** | Create the legal basis, recognition rules, powers, remedies and cross-border commitments. Define which elements may be delegated. |
| **Trust Framework Authority / scheme owner** | Owns the rulebook; approves roles and versions; decides admission policy; controls the trust mark; appoints or recognises the operator and assurance bodies. |
| **Framework operator** | Runs onboarding, metadata, directories, service operations, monitoring, change management, incident coordination, suspension and exit processes. |
| **Regulator / supervisor** | Exercises statutory oversight, investigates breaches, orders remediation, imposes sanctions and coordinates with privacy, cybersecurity and sector regulators. |
| **Accreditation body / conformity assessment body** | Assesses competence or conformity against defined criteria. Independence, scope, surveillance frequency and consequences of findings must be specified. |
| **Registration Authority (RA)** | Identifies and authenticates applicants; validates evidence; approves, rejects, renews or initiates revocation requests. An RA is an optional PKI component to which a CA can delegate these functions \[18\]\[19\]. |
| **Certification Authority (CA)** | Issues and signs public-key certificates; protects CA keys; publishes certificate status; operates or controls revocation and certificate-policy processes. A CA may be one service within a broader TSP. |
| **Trust Service Provider (TSP)** | Provides one or more trust services, such as certificates for signatures or seals, timestamps, validation, preservation, electronic delivery or remote-signing services. The legally recognised service scope must be explicit. |
| **Trust-list / register operator** | Publishes authoritative, authenticated information about approved participants, service type, status, scope, assurance level, trust anchors, suspension, revocation and status history. |
| **Certified-document / signing service** | Provides the document workflow, signature activation, evidence package, validation or preservation. It may rely on a separate CA/TSP and must not overstate the legal effect of the resulting signature. |
| **User / holder / signatory** | Applies for or holds a credential, authorises a signature, presents attributes and exercises rights. The framework must address accessibility, delegation, recovery, complaints and alternatives. |
| **Relying party / verifier** | Makes a decision based on a credential, assertion or signed document. It must validate scope, status, assurance, intended use, time and transaction context - not only the cryptographic chain. |


**Trust list**

A trust list is an authenticated, maintained source of information used to decide whether a participant or service is trusted for a defined purpose. At minimum, it should identify the legal entity and service, the approved role and scope, assurance or qualification status, relevant certificates or identifiers, effective dates, suspension or revocation status, status history, governing policy and authoritative contact points.

A trust list is not automatically a legal register. Its effect depends on the instrument behind it. A list may have constitutive legal effect, evidential value, contractual effect inside a federation or only software-product effect. The rulebook must therefore state what a listing means, who may rely on it, whether reliance is mandatory or discretionary, how quickly status changes are published and which source prevails if a vendor trust store differs from an official register.

**EU Trusted Lists**

Under eIDAS, EU Member States establish, maintain and publish trusted lists of qualified trust service providers and their qualified services. These lists have constitutive effect: a provider and service are qualified only if they appear as qualified in a trusted list. The lists are signed or sealed and suitable for automated processing \[20\]. This is a statutory trust-list model, not merely a software convenience.

**Adobe ATL**

Adobe Certified Document Services (CDS) is a vendor trust programme enabled by an Adobe root certificate. It allows PDF signatures made with eligible certificates to validate automatically in Acrobat and Reader. Adobe introduced CDS in 2005; it preceded the Adobe Approved Trust List (AATL) \[21\]\[22\].

AATL is a broader Adobe programme under which Acrobat and Reader periodically obtain trusted root information for participating CAs and TSPs. A signature chaining to an AATL certificate can appear trusted in Adobe software. That product trust does not, by itself, establish that the signature is qualified, legally equivalent to a handwritten signature, valid for every transaction, or compliant with the law of every jurisdiction.

Adobe also integrates a supported subset of EU trusted-list information into Acrobat products. The underlying qualified status comes from the official Member State trusted lists and eIDAS—not from Adobe. A provider can therefore appear in both an official statutory list and a vendor trust programme, but the two listings have different legal sources and effects.

## References

**\[1\] **[UK Government, “UK digital verification services trust framework (1.0)”](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0). Published 3 March 2026; updated 9 June 2026.

**\[2\] **[Regulation (EU) 2024/1183 amending Regulation (EU) No 910/2014 as regards the European Digital Identity Framework](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1183). Official Journal, 30 April 2024.

**\[3\] **[Consolidated Regulation (EU) No 910/2014 (eIDAS), as amended](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02014R0910-20241018). Consolidated text dated 18 October 2024.

**\[4\] **[Australian Government, “Digital ID Act 2024”](https://www.digitalidsystem.gov.au/what-is-digital-id/digital-id-act-2024). Overview of commencement, governance, accreditation, rules and standards.

**\[5\] **[InCommon, “Trusted Relationships for Access Management”](https://incommon.org/federation/trust-model). Participation agreement, trust registry and operator responsibilities.

**\[6\] **[InCommon, “Federation Policies & Practices”](https://incommon.org/federation/fopp). Federation Operating Policies and Practices.

**\[7\] **[REFEDS, “Federations”](https://refeds.org/federations). Directory of research and education identity federations.

**\[8\] **[Open Banking Limited, “Open Banking Directory”](https://www.openbanking.org.uk/directory/). Trust framework of regulated providers and directory functions.

**\[9\] **[Finnish Transport and Communications Agency Traficom, “Electronic identification”](https://www.kyberturvallisuuskeskus.fi/en/our-activities/regulation-and-supervision/electronic-identification). Finnish trust network roles, supervision and bilateral brokering contracts.

**\[10\] **[Red GEALC, “Firma y autenticación digital / servicios transfronterizos”](https://www.redgealc.org/lineas-de-trabajo/servicios-transfronterizos/). Regional digital-identity broker and cross-border services.

**\[11\] **[Red GEALC, “Se presentaron avances de idLAC en Washington DC”](https://www.redgealc.org/contenido-general/noticias/se-presentaron-avances-de-idlac-en-washington-dc/). 28 April 2026 update on technical feasibility and planned participation.

**\[12\] **[eduGAIN, “Membership and status”](https://technical.edugain.org/status). Current participant-federation status.

**\[13\] **[eduGAIN, “Policy Framework documents”](https://technical.edugain.org/documents). Constitution, declaration, profiles and operating materials.

**\[14\] **[Digital ID & Authentication Council of Canada, “Pan-Canadian Trust Framework”](https://diacc.ca/trust-framework/). Open public resource and governance approach.

**\[15\] **[Kantara Initiative, “Identity Assurance Program / NIST 800-63 Certification”](https://kantarainitiative.org/us-identity-certification-program/). Trust mark and assessment programme.

**\[16\] **[Kantara Initiative, “Trust Status List”](https://kantarainitiative.org/trust-status-list/). Approved providers, applicants and assessors.

**\[17\] **[NIST, “SP 800-63-4 Digital Identity Guidelines”](https://pages.nist.gov/800-63-4/). Identity proofing, authentication and federation requirements and guidance.

**\[18\] **[IETF, RFC 9483, “Lightweight Certificate Management Protocol (CMP) Profile”](https://www.rfc-editor.org/rfc/rfc9483.html). Concise CA and RA definitions.

**\[19\] **[IETF, RFC 3647, “Internet X.509 Public Key Infrastructure Certificate Policy and Certification Practices Framework”](https://www.rfc-editor.org/rfc/rfc3647.html). PKI roles and CP/CPS structure.

**\[20\] **[European Commission, “List of qualified trust service providers in the EU”](https://digital-strategy.ec.europa.eu/en/policies/eu-trusted-lists). Constitutive effect and publication of national trusted lists.

**\[21\] **[Adobe, “Certified Document Services”](https://helpx.adobe.com/acrobat/kb/certified-document-services.html). CDS history and relationship to AATL.

**\[22\] **[Adobe, “Adobe Trust Services”](https://helpx.adobe.com/acrobat/kb/trust-services.html). AATL, EUTL support, qualified timestamp service and CDS.
