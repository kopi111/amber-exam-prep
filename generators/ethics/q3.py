P="privacy"
Q(P,"A high school in Spanish Town installs an AI attendance system. The vendor's form asks for each student's photo, class and parents' bank details.",
 "Which data protection principle does the bank-details request most clearly breach?",
 "Data minimisation",["Accuracy","Storage limitation","Electronic transactions"],
 "An attendance AI does not need financial records. Data minimisation means collecting only what is necessary for the purpose.")
Q(P,"A college collects students' email addresses for course registration. Marketing later adds every address to a promotional mailing list for a partner company.",
 "Which principle is breached?",
 "Purpose limitation",["Data minimisation","Accuracy","Robustness"],
 "Data collected for registration should not be reused for an unrelated purpose like advertising. This is the notes' own purpose limitation example.")
Q(P,"A telco's support chatbot stores every customer conversation permanently, with no reason given or deletion schedule.",
 "Which principle does this breach?",
 "Storage limitation",["Purpose limitation","Accuracy","Lawful basis only"],
 "Storage limitation means keeping personal data only as long as justified. Keeping chat logs forever with no reason breaks it.")
Q(P,"A recruitment AI holds an applicant's degree as a diploma when she actually has a bachelor's degree. She is automatically screened out.",
 "Which principle has failed?",
 "Accuracy",["Storage limitation","Transparency","Purpose limitation"],
 "Personal data must be correct and kept up to date. A wrong qualification in a recruitment dataset can produce an unfair result.")
Q(P,"A credit union retrains its loan model on members' chats with its website assistant. Its privacy notice only says data may be used for service improvement.",
 "What is the main data protection problem?",
 "Data was reused for a purpose members were not clearly told about",["The chats were too short to be useful","Retraining models is illegal in Jamaica","The notice was written in plain English"],
 "This breaks transparency and purpose limitation. The notes classify secretly using customer conversations to improve a model as likely illegal and unethical.")
Q(P,"A data processor discovers a misconfigured cloud folder exposing 12,000 members' loan records on 20 July and tells the credit union the same day. The credit union reports it to the regulator on 1 September.",
 "What did Jamaica's Data Protection Act require?",
 "Reporting to the Information Commissioner within 72 hours",["Reporting within 30 days","Reporting only if members complain","No report, since a contractor caused it"],
 "The Act requires breach reporting to the Office of the Information Commissioner within 72 hours. Failing to report is a criminal offence carrying up to seven years.")
Q(P,"A Montego Bay hotel's AI booking system suffers a breach that exposes guests' passport details.",
 "To which Jamaican body must the breach be reported?",
 "The Office of the Information Commissioner",["The National AI Task Force","UNESCO","The Electronic Transactions Registry"],
 "Under the Data Protection Act 2020, breaches are reported to the Office of the Information Commissioner, the regulator for personal data.")
Q(P,"To finish a report quickly, a bank analyst pastes a client's account details and complaint history into a free public AI chatbot.",
 "What should the analyst have done instead?",
 "Checked the bank's policy and used only an approved tool",["Pasted the data, but deleted the chat afterwards","Used a VPN to hide the upload","Shortened the text before pasting it"],
 "The notes say never upload confidential customer data to an unapproved AI tool. Deleting the chat later does not undo the disclosure.")
Q(P,"A fitness app notices a user's step pattern changing and infers she may be pregnant. It starts showing baby-product ads without asking her.",
 "What is the main ethical and privacy issue?",
 "Inferring sensitive information and using it without clear consent",["The step counter was not accurate","The ads were too expensive","The app was not open source"],
 "This is the notes' privacy example. Inferred health information is sensitive, and using it for ads without clear consent breaches privacy.")
Q(P,"A hospital research team replaces patient names with codes before sharing data with analysts. The hospital keeps a key that links each code back to a name.",
 "How should this data be described?",
 "Pseudonymised data, which is still personal data",["Fully anonymised data outside the law","Encrypted data that needs no protection","Public data, free to share"],
 "Pseudonymisation can be reversed with the key, so the data is still personal. Anonymisation removes the link entirely.")
Q(P,"A new Jamaican social app shares users' live location with all other users unless the user finds a hidden setting to turn it off.",
 "Which privacy concept does this design violate?",
 "Privacy by default",["Data accuracy","Purpose limitation","Human-in-the-loop"],
 "Privacy by default means the most protective setting applies automatically. Here the user must act to get privacy.")
Q(P,"Before writing any code for a patient app, architects decide to store only the fields the app needs and to encrypt health records from the start.",
 "Which approach are they following?",
 "Privacy by design",["Privacy by default only","Automation bias prevention","Equal opportunity testing"],
 "Privacy by design builds protections into the system's architecture from the beginning rather than adding them later.")
Q(P,"In a design meeting, someone asks: Should this school app be collecting students' home GPS location at all?",
 "Which domain does this question belong to?",
 "Privacy",["Cybersecurity","Model accuracy","Electronic transactions"],
 "Privacy asks whether we should collect or use the information at all. Cybersecurity asks how to protect it from threats.")
Q(P,"After a breach at a Jamaican utility, the IT team focuses on firewalls, encryption and keeping systems available during attacks.",
 "Which domain is the team mainly addressing?",
 "Cybersecurity",["Privacy","Purpose limitation","Data minimisation"],
 "Cybersecurity focuses on confidentiality, integrity, availability and resilience against threats. Privacy concerns whether data should be used at all.")
Q(P,"An engineer worries that a large language model trained on patient letters could repeat a real patient's diagnosis word for word when prompted.",
 "At which stage of the AI data pipeline does this risk mainly arise?",
 "Model development, where the model may memorise sensitive data",["Data collection, where forms are designed","Deployment, where users get logins","Storage, where backups are kept"],
 "The booklet's check at model development is whether the model could reveal or memorise sensitive information.")
Q(P,"A pharmacy chatbot is live. Customers type their symptoms and prescriptions into it to get answers in real time.",
 "Which pipeline stage is this, and what is the key check?",
 "Inference; whether the new inputs are appropriate and protected",["Training; whether labels are accurate","Collection; whether surveys are long enough","Preparation; whether duplicates exist"],
 "Inference is when the AI uses new information to produce responses. The check is whether those inputs are appropriate and protected.")
Q(P,"An AI healthcare assistant at a Kingston clinic lets every staff member, including cleaners and IT interns, open full patient records.",
 "What access control should apply?",
 "Role-based access with least privilege",["Open access for faster service","Access only for the software vendor","One shared password for all staff"],
 "Only authorised staff whose roles require it should see health records. Least privilege limits access to what each role needs.")
Q(P,"A company's AI recruitment system keeps unsuccessful applicants' CVs and interview recordings indefinitely in case they are useful later.",
 "What is the best fix?",
 "Set a documented retention schedule and delete data when it expires",["Keep the data, but encrypt it","Move the data to a cheaper server","Ask applicants to delete their own data"],
 "Storage limitation requires a justified retention period. The booklet says unsuccessful applicant data should not be kept indefinitely without a reason.")
Q(P,"A customer tricks a bank's AI assistant with clever wording into revealing another customer's recent transactions.",
 "Which safeguard would best prevent this?",
 "Strong authentication and limiting the data the assistant can access",["A friendlier chatbot personality","Storing chats for longer","Removing the privacy notice"],
 "The booklet lists manipulation of the AI into revealing information as a banking risk. Authentication and least-privilege access limit what can leak.")
Q(P,"A user uploads her elderly father's medical report to a health chatbot to get advice for him, without his permission.",
 "Why does this create a privacy risk?",
 "Another person's sensitive data is processed without authorisation",["The father is too old for privacy rights","Health data is not personal data","Uploads are always anonymous"],
 "The booklet flags this exact risk. Health information about a third party is sensitive and needs a proper basis for processing.")
Q(P,"A startup says that because its product is an AI model, Jamaica's Data Protection Act does not apply until an AI law is passed.",
 "Why is this wrong?",
 "The Act applies to personal data whether or not AI is used",["The Act only covers paper records","The Act was repealed in 2025","AI companies are exempt for five years"],
 "AI does not create a free zone. The Data Protection Act already governs personal data processing regardless of the technology.")
Q(P,"A gym's AI access system scans members' fingerprints and stores their health conditions for workout planning.",
 "How should this data be treated?",
 "As sensitive data needing extra protection",["As ordinary contact data","As public data, since members agreed to join","As non-personal technical logs"],
 "Biometric and health data are sensitive or special-category data. Exposure causes serious harm, so stronger safeguards apply.")
Q(P,"A developer wants a loan app to collect applicants' social media passwords. A privacy analyst keeps asking why it is needed and whether a less intrusive option exists.",
 "Which booklet technique is the analyst using?",
 "Asking why five times",["Human-on-the-loop review","Equal opportunity testing","Stop-check-think"],
 "Asking why repeatedly tests whether data is really needed, what decision it supports and whether a less intrusive option exists.")
Q(P,"A marketing firm secretly scrapes customers' contact lists from their phones through its app, because the phone's permissions technically allow it.",
 "Which principle is most directly breached?",
 "Lawfulness and fairness",["Accuracy","Storage limitation","Robustness"],
 "The booklet's example is do not secretly collect information simply because the technology allows it. Processing needs a proper and fair basis.")
Q(P,"After an inquiry, a regulator asks a bank to prove how it decided what data its AI uses, who approved it and what controls exist. The bank has no records.",
 "Which data protection principle has the bank failed?",
 "Accountability",["Data minimisation","Accuracy","Inclusiveness"],
 "Accountability means the organisation must be able to demonstrate responsible handling through documents, assessments and policies.")
Q(P,"A Jamaican bank drafts the privacy notice for its new AI loan assistant.",
 "Which point is most important to include?",
 "That AI is involved, why data is used, and how to reach a human",["The model's full source code","The names of every engineer","A promise that the AI never makes mistakes"],
 "The booklet says users should be told what is collected, why, whether AI is involved, its limits, who receives the data and how to get human help.")
Q(P,"A credit union hires a data firm to prepare training data. The firm leaves a cloud folder open to the public, exposing 12,000 members' records.",
 "Which statement is most accurate?",
 "The credit union stays accountable, and the firm also has exposure",["Only the junior contractor is responsible","Only the credit union is responsible","No one is responsible, as it was an accident"],
 "Responsibility is shared along the chain. The credit union chose and oversaw the processor, while the processor failed the security principle.")
Q(P,"An insurance company wants AI to read all employee emails and chats to detect cyber threats.",
 "Which considerations best balance this privacy versus security dilemma?",
 "Proportionality, minimisation and transparency to staff",["Maximum monitoring, because security always wins","No monitoring, because privacy always wins","Monitoring only the most junior staff"],
 "The notes list security benefit, privacy, consent, minimisation, proportionality, false positives and accountability. There is no automatic winner.")
Q(P,"A music streaming service in Jamaica wants to use users' location, contacts and microphone audio to improve its recommendations.",
 "What is the key ethical question here?",
 "At what point personalisation becomes surveillance",["Whether the songs are copyrighted","Whether the app loads quickly","Whether users like the colour scheme"],
 "This is the privacy versus personalisation dilemma: how much personal data should be used before helpful personalisation turns into surveillance.")
Q(P,"In 2026, a Jamaican company tells its board that the Data Protection Act is not yet enforceable, so breach reporting is optional.",
 "What is the correct position?",
 "The Act has been fully enforceable since December 2023",["The Act becomes enforceable in 2030","Breach reporting is voluntary under the Act","Only government bodies must comply"],
 "The notes state the Act has been fully enforceable since December 2023, with a mandatory 72-hour breach report.")
Q(P,"A credit model's team removes names, national ID numbers and exact addresses, but keeps postal district for regional economic indicators.",
 "What concern remains after this preparation?",
 "Postal district can still help identify people and act as a proxy",["The data is now fully anonymous","Postal district is never personal information","No concern remains after removing names"],
 "The sample report says keeping only district reduces, but does not eliminate, its power as an identifying or proxy variable.")
Q(P,"A school wants to use AI on classroom CCTV to read students' emotions and score their attention for parents.",
 "Which principles are most at stake?",
 "Data minimisation and proportionality",["Electronic signature validity","Model accuracy only","Copyright and licensing"],
 "Collecting intimate behavioural data on children for scoring goes beyond what the purpose needs. The privacy question comes first: should we collect this at all?")
