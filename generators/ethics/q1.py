QS = []
def Q(t, s, q, c, w, e): QS.append((t, s, q, c, w, e))
F="foundations"
Q(F,"A Kingston startup can build an app that rates tenants from their social media photos for landlords. Its lawyer confirms no Jamaican law specifically bans it. The founders are ready to launch.",
 "Which question from the course framework has the team still not answered?",
 "Should we, the ethical question",["Can we, the technical question","May we, the legal question","Who pays, the commercial question"],
 "Feasibility and legal permission are settled, but whether it is right to build it is a separate ethical question. Legal approval alone does not make a system ethical.")
Q(F,"A Jamaican telco's privacy policy, written in broad terms, technically allows it to collect customers' contacts, location history and browsing data. The service only needs a phone number and billing address.",
 "How is this practice best classified?",
 "Legal but potentially unethical",["Legal and ethical, because the policy allows it","Ethical but illegal","Clearly illegal, because the policy is too long"],
 "The notes use excess collection permitted by a privacy policy as the classic legal but unethical example. It may also cross into illegality under data minimisation duties.")
Q(F,"A university student discovers a flaw in a hospital booking system by logging in without permission, then reports it privately so it can be fixed before criminals find it.",
 "Which statement best describes the student's actions?",
 "Ethical in intent, but it may still break the Cybercrimes Act",["Fully legal because the motive was good","Unethical and harmless at the same time","Legal because no data was sold"],
 "Good intentions do not change the law. Unauthorised access is an offence under the Cybercrimes Act 2015, so ethical motives can still create legal problems.")
Q(F,"At a bank meeting, a manager says: Ethics is optional. If the law doesn't require it, we don't need to think about it.",
 "Which response best reflects the course's view of ethics and law?",
 "Law sets the minimum we must do; ethics asks what we should do beyond it",["Ethics and law are identical, so the manager is right","Ethics always overrides law in court","Law only applies once an ethics review fails"],
 "Law is the enforceable must, while ethics is the should. Many harmful practices are legal, so meeting the law is not the same as acting responsibly.")
Q(F,"A credit union's IT director says Responsible AI is just a slogan the marketing team uses.",
 "Which description of Responsible AI matches the course notes?",
 "Practical use of ethics, governance, risk management and technical controls",["A legal requirement that replaces data protection law","A marketing term for safe-sounding products","Another name for AI safety testing only"],
 "Responsible AI is the hands-on implementation of ethical principles through governance, risk management and technical controls. It is broader than safety testing and is not itself a law.")
Q(F,"An overseas vendor selling an AI chatbot to a Jamaican bank asks which AI law it must comply with in Jamaica.",
 "What is the most accurate answer?",
 "No AI-specific statute exists, so existing laws such as the Data Protection Act apply",["The Jamaica Artificial Intelligence Act 2025 governs all chatbots","No law applies until an AI statute is passed","Only the UNESCO Recommendation applies, as binding law"],
 "Jamaica has no standalone AI law. AI is regulated through existing laws like the Data Protection Act 2020 and Cybercrimes Act 2015, so it is not unregulated.")
Q(F,"A student writing a report states that Jamaica's National AI Policy Recommendations of February 2025 make it a criminal offence to deploy biased AI.",
 "What is wrong with this statement?",
 "The Recommendations are policy direction, not binding law",["They were published in 2015, not 2025","They only apply to government ministries","They were replaced by the EU AI Act in Jamaica"],
 "The notes separate current law, developing policy and ethical guidelines. The Recommendations are developing policy and create no criminal offences.")
Q(F,"A ministry consultant cites the UNESCO Recommendation on the Ethics of AI as a law that fines Jamaican companies for unfair algorithms.",
 "How should the UNESCO Recommendation be correctly described?",
 "A non-binding global ethics framework that countries draw on",["A binding treaty enforced by UNESCO courts","A Jamaican statute passed in 2021","A US standard published by NIST"],
 "The 2021 UNESCO Recommendation was the first global standard on AI ethics, but it is normative guidance, not enforceable law.")
Q(F,"A team at a public hospital in Mandeville is planning an AI triage tool. Before writing any code, they document where it will be used, who it affects and what could go wrong.",
 "Which NIST AI RMF function are they carrying out?",
 "Map",["Govern","Measure","Manage"],
 "Map identifies the context and risks of a specific system before it is built. Measure comes later, when risks are analysed and tracked.")
Q(F,"After building the triage tool, the team tests its accuracy separately for rural and urban patients and tracks the gap each month.",
 "Which NIST AI RMF function does this activity represent?",
 "Measure",["Map","Govern","Manage"],
 "Measure analyses and tracks identified risks, including bias and performance across groups. Map is the earlier step of identifying the context and risks.")
Q(F,"A telco's board approves an AI risk policy, assigns roles and requires every AI project to report risks to a committee.",
 "Which NIST AI RMF function does this represent?",
 "Govern",["Map","Measure","Manage"],
 "Govern builds an organisation-wide culture and structure for AI risk management. It is not tied to one system's testing.")
Q(F,"Having found a rural accuracy gap, the hospital funds extra local data collection and schedules quarterly checks to confirm the gap closes.",
 "Which NIST AI RMF function does this represent?",
 "Manage",["Govern","Map","Measure"],
 "Manage puts resources into treating identified risks and monitoring them over time. Measure only finds and tracks the risk.")
Q(F,"A Jamaican tourism company launches a customer-service chatbot for European visitors. Users are not told they are talking to an AI.",
 "Under the EU AI Act's risk tiers, which obligation is most relevant?",
 "A limited-risk transparency duty to disclose that it is an AI",["An outright ban as unacceptable risk","No obligation, because chatbots are always minimal risk","High-risk conformity checks for credit scoring"],
 "The transparency or limited-risk tier covers disclosure duties such as labelling chatbots and deepfakes. It is not banned and not high risk.")
Q(F,"A Caribbean bank wants to use an AI credit-scoring model for customers in the European Union.",
 "How does the EU AI Act classify this use?",
 "High risk, with strict obligations before deployment",["Minimal risk, because banks are already regulated","Unacceptable risk, so it is banned","Limited risk, needing only a chatbot label"],
 "Credit scoring is listed as high risk under the EU AI Act. It is allowed, but only with strict obligations before deployment.")
Q(F,"A government proposes an AI system that scores every citizen's trustworthiness from their social behaviour and limits services for low scorers.",
 "Under the EU AI Act's risk structure, where would such a system fall?",
 "Unacceptable risk, banned outright",["High risk, allowed with documentation","Limited risk, allowed with a label","Minimal risk, largely unregulated"],
 "The top tier of the EU AI Act covers practices banned outright, and social scoring of citizens by public authorities is the classic example.")
Q(F,"A hospital AI ranks patients for surgery using only a risk score. Staff stop reading patients' histories and refer to people by their score number.",
 "Which principle is most directly at risk?",
 "Human dignity",["Sustainability","Robustness","Accessibility"],
 "Human dignity means treating people as ends in themselves, not just data points. Reducing a patient to a risk score alone is the notes' example of this failure.")
Q(F,"A school software company finds an unresolved bug that sometimes gives students wrong exam grades. The CEO refuses to release the product until it is fixed.",
 "Which principle best explains the CEO's decision?",
 "Non-maleficence",["Beneficence","Sustainability","Inclusiveness"],
 "Non-maleficence is the baseline duty to avoid harm, such as refusing to deploy a system with a known unresolved problem. Beneficence is the separate duty to actively do good.")
Q(F,"An edtech firm designs its AI tutor around evidence of what improves learning, rather than what keeps students clicking longest.",
 "Which principle does this design choice reflect?",
 "Beneficence",["Non-maleficence","Data minimisation","Human-in-command"],
 "Beneficence means actively aiming to do good, such as designing an AI tutor that genuinely improves learning outcomes. Non-maleficence is only about avoiding harm.")
Q(F,"An Operations Manager argues: Launching the loan AI now helps 85,000 members get faster loans. The rural approval gap hurts fewer people, so the overall benefit wins.",
 "Which ethical theory is the manager relying on?",
 "Utilitarianism",["Deontology","Virtue ethics","Care ethics"],
 "Weighing total benefits against total harms to maximise overall good is utilitarian reasoning. A key weakness is that it can overlook harm to a smaller group.")
Q(F,"A compliance officer says: Whatever the business benefits, we have a duty to tell members the truth about how decisions are made. Breaking that rule is wrong in itself.",
 "Which ethical theory does this reasoning reflect?",
 "Deontology",["Utilitarianism","Virtue ethics","Justice ethics"],
 "Deontology judges actions by duties and rules, regardless of outcomes. A utilitarian would instead weigh the consequences.")
Q(F,"A trainer asks staff facing a launch decision: What would an honest, courageous professional do here, and what would they be proud of later?",
 "Which ethical lens is the trainer using?",
 "Virtue ethics",["Rights-based ethics","Utilitarianism","Deontology"],
 "Virtue ethics asks what a person of good character and integrity would do. It focuses on the person's character rather than rules or outcomes.")
Q(F,"A St. Elizabeth farmer who has repaid every loan for 12 years is declined by an AI with no explanation. A counsellor focuses on the relationship of trust between the credit union and this vulnerable member.",
 "Which ethical lens is the counsellor using?",
 "Care ethics",["Utilitarianism","Deontology","Legal positivism"],
 "Care ethics centres relationships, responsibility and protecting the vulnerable. Utilitarianism would look at total outcomes instead.")
Q(F,"An engineer notes a loan model is 86 percent accurate for rural applicants and 88 percent for urban ones, yet rural approval is 49 percent against 71 percent. She argues the burden falls unfairly on one group.",
 "Which ethical lens best supports her argument?",
 "Justice or fairness ethics",["Virtue ethics","Utilitarianism","Care ethics"],
 "Justice ethics asks whether benefits and burdens are shared fairly between groups. It explains how a model can be accurate yet still unfair.")
Q(F,"A member argues that she is entitled to know why the AI refused her and to challenge the result, whatever it costs the credit union.",
 "Which ethical lens is she using?",
 "Rights-based ethics",["Utilitarianism","Virtue ethics","Care ethics"],
 "Rights-based ethics protects entitlements such as the right to an explanation and to contest a decision, even when that is costly.")
Q(F,"A UTech student uses a generative AI tool to brainstorm essay ideas. The course policy allows AI for idea generation, and she writes the essay herself.",
 "How is her use best classified?",
 "Legal and ethical",["Legal but unethical","Illegal and unethical","Unclear and needing investigation"],
 "The notes classify brainstorming that is allowed by institutional policy as A, legal and ethical. The work and judgement remain hers.")
Q(F,"Another student submits an essay written entirely by an AI tool as his own work.",
 "How is this best classified?",
 "Potentially illegal and unethical, an academic integrity breach",["Legal and ethical, since AI tools are public","Legal but ethical, because he paid for the tool","Ethically neutral, because no one was harmed"],
 "The notes classify this as C. Presenting AI work as your own is dishonest and breaches academic integrity, whatever the tool's terms say.")
Q(F,"A news chatbot generates a false claim that a named Montego Bay businessman was arrested for fraud.",
 "How is this best classified, and why?",
 "Potentially illegal and unethical, as it may be defamatory",["Legal and ethical, because AI cannot defame","Legal but unethical, because no human typed it","Unclear, because chatbots have no owners"],
 "False statements about a real person can engage defamation and data-accuracy duties. The organisation running the chatbot remains answerable.")
Q(F,"A health information chatbot gives a user incorrect advice about medication doses. It is unclear how the app was marketed or what disclaimers it showed.",
 "Which classification fits best?",
 "Unclear, needing investigation of marketing and disclaimers",["Legal and ethical, since users should check","Ethical but illegal","Automatically a criminal offence by the developer"],
 "The notes say legal exposure here depends on how the system was marketed and what disclaimers existed, so it needs further investigation.")
Q(F,"An AI startup demo shows its loan model works exactly as designed and hits its accuracy target, but it denies loans to a whole community for reasons unrelated to creditworthiness.",
 "What central danger of AI does this illustrate?",
 "A system can be technically successful yet ethically harmful",["The model is simply not accurate enough","AI cannot be used in lending at all","The demo data was too small to matter"],
 "The module's central concern is that a system can work exactly as designed and still hurt people. Technical success does not answer the ethical question.")
Q(F,"A Jamaican developer says monitoring new AI regulations is someone else's job, since Jamaica has no AI statute yet.",
 "What does the course say about this attitude?",
 "Monitoring regulatory change is a professional responsibility",["It is correct until an AI statute is passed","Only lawyers need to follow AI regulation","Foreign AI laws never affect Jamaican firms"],
 "The notes stress that the law will change and that tracking it is a professional duty, not an optional interest. Existing laws also already apply.")
Q(F,"A Jamaican credit union's AI system sends loan agreements that members sign electronically on their phones. A member later claims an e-signature is not legally valid.",
 "Which existing Jamaican law is most relevant to this question?",
 "The Electronic Transactions Act",["The Cybercrimes Act","The National AI Policy Recommendations","The UNESCO Recommendation"],
 "The Electronic Transactions Act 2006, amended in 2023, gives legal recognition to electronic signatures and records.")
