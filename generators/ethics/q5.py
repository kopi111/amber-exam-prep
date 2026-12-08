R="responsible"
Q(R,"A Jamaican telco's AI team starts a review by writing one clear sentence describing exactly what its new credit-scoring feature will do and for whom.",
 "Which step of the ethical decision-making framework is this?",
 "Stop",["Check","Think","Monitor"],
 "Stop asks what we are about to do. Stating the system's purpose clearly comes before checking laws or weighing harms.")
Q(R,"Next, the telco team lists the Data Protection Act, its own AI policy and sector rules that apply to the credit feature.",
 "Which framework step is this?",
 "Check",["Stop","Test","Decide"],
 "Check asks which laws, policies and rules apply.")
Q(R,"The team then lists who could benefit, such as customers needing quick phone financing, and who could be harmed, such as customers with thin credit histories.",
 "Which framework step is this?",
 "Think",["Check","Test","Monitor"],
 "Think asks who could benefit and who could be harmed, naming specific groups.")
Q(R,"Before launch, the team checks the model's accuracy, false-positive rate and approvals separately for each parish and age group.",
 "Which framework step is this?",
 "Test",["Think","Decide","Stop"],
 "Test asks whether the AI works fairly, safely and reliably, including subgroup performance.")
Q(R,"The team writes a justification for a limited launch with human review of every decline and a re-audit in three months.",
 "Which framework step is this?",
 "Decide",["Test","Monitor","Check"],
 "Decide asks whether deployment is justified and with which safeguards, documented in writing.")
Q(R,"Six months after launch, a named model owner reviews fairness and accuracy reports every month and can pause the system.",
 "Which framework step is this?",
 "Monitor",["Decide","Test","Think"],
 "Monitor covers what happens after deployment, with a named owner and an ongoing process.")
Q(R,"A public hospital's AI triage tool works well overall, but testing shows a small, statistically significant accuracy gap for rural patients.",
 "What should happen before deployment continues?",
 "Investigate the gap, retest, and continue only with safeguards and monitoring",["Deploy at once, since overall accuracy is high","Scrap all AI use at the hospital forever","Hide the result until after launch"],
 "The framework requires testing subgroup performance and documenting safeguards before deciding. A known gap should not be ignored.")
Q(R,"Two days before launch, your own bias audit finds a real disparity against rural applicants. Leadership asks if it can wait until the next version.",
 "Using virtue ethics, what would a person of integrity do?",
 "Push to delay or limit launch until the gap is fixed",["Launch as planned and keep quiet","Delete the audit to avoid liability","Resign without telling anyone why"],
 "Virtue ethics asks what an honest, courageous professional would do. Knowingly shipping harm to meet a date is not it.")
Q(R,"A school ethics board reviews a proposed AI student-monitoring system. It is useful, but the privacy risks are not yet addressed.",
 "Which verdict best reflects responsible practice?",
 "Modify first, then reconsider deployment",["Deploy immediately","Approve because the vendor is reputable","Approve without stating reasons"],
 "Ethics boards choose deploy now, modify first, or investigate further, with reasons. Unresolved risks call for modification first.")
Q(R,"A senior manager will read only one part of an AI engineering report before deciding whether to fund a pilot.",
 "Which section must be able to stand alone, and when should it be written?",
 "The executive summary, written last",["The appendices, written first","The references, written last","The methodology, written first"],
 "The executive summary is the most-read section and must stand alone. It is written last because it summarises everything else.")
Q(R,"A student's report says: Results show the model is great and clearly better for everyone. The section mixes numbers with opinions about what they mean.",
 "Which weakness does this show?",
 "Mixing results with interpretation",["Missing references","Too many appendices","Defining acronyms too often"],
 "Results should report the numbers, and the Discussion should interpret them. Mixing the two is the second most common weakness.")
Q(R,"A report's methodology says only: We trained a model and tested it. It works well.",
 "What is the problem?",
 "It is vague, so the work cannot be checked or repeated",["It is too long for a methodology","It should be in the appendix","It contains too much data"],
 "Vague methodology is the single most common weakness in early-career reports. Methodology makes the report verifiable rather than just a claim.")
Q(R,"An AI report for a bank lists no limitations at all and says the model is ready for every situation.",
 "How should a careful reader react?",
 "Become more suspicious of the report",["Become more confident in the report","Skip straight to the appendices","Assume the model is perfect"],
 "Every report has limitations. A report with none stated should make a reader more suspicious, not more confident.")
Q(R,"A traditional software report has no section on fairness. A modern AI report adds a section on bias, fairness and ethical considerations.",
 "Why does this extra section exist?",
 "A model can be accurate yet still produce unfair outcomes",["Regulators ban accurate models","It replaces the results section","It is only needed for medical AI"],
 "The section exists because accuracy does not guarantee fair outcomes, and regulators and the public expect the question answered in writing.")
Q(R,"A report recommends: We should look into the rural approval gap more at some point.",
 "How should this recommendation be improved?",
 "Name a specific action, an owner role and a target date",["Make it longer and more technical","Move it into the appendix","Remove it to keep the report positive"],
 "Recommendations must be specific, with an owner and a date. Vague ones force the reader to do the thinking.")
Q(R,"A report's purpose asks: Is the model ready for deployment? The conclusion talks about interesting trends but never answers.",
 "What is wrong with the conclusion?",
 "It must answer the purpose question directly",["It should only repeat the methodology","It should contain new data","It should be in a table"],
 "The conclusion answers the exact question in the purpose section, directly and without hedging, qualified if necessary.")
Q(R,"A report's main conclusion only makes sense after reading a raw data table in Appendix A.",
 "What should the author do?",
 "Move the essential information into the main body",["Leave it, as appendices are required reading","Delete the appendix entirely","Add the table to the references"],
 "Nothing in an appendix should be required to understand the conclusions. If it is, it belongs in the main body.")
Q(R,"During a model audit, a compliance officer turns first to the list of laws, standards and internal policies the report relies on.",
 "Which report section is the auditor checking?",
 "References",["Executive summary","Discussion","Appendix glossary"],
 "References make legal and standards claims traceable. In regulated industries, auditors often check them first.")
Q(R,"Fairness testing finds a rural approval gap. A reviewer wants to find the root cause in the training data and features.",
 "Which report section should the reviewer examine?",
 "Data description",["Executive summary","Conclusions","Recommendations"],
 "The data description shows what data trained the system and what was done to it. It is where a careful reader checks for root causes.")
Q(R,"An engineering team tunes its credit model by checking results on the test set after every change.",
 "Why is this poor practice?",
 "The test set should stay untouched until final evaluation",["Test sets should be bigger than training sets","Tuning should never happen","Results should be checked only by vendors"],
 "The sample report tuned only on the validation set and kept the test set unseen until the end, so final results are honest.")
Q(R,"A bank must choose between a slightly more accurate deep neural network and a gradient-boosted tree whose factors can be shown to loan officers and regulators.",
 "Why might the bank choose the tree model?",
 "Its decisions can be explained to people affected",["It is always more accurate","It needs no testing","It avoids data protection law"],
 "The sample report chose the tree model to prioritise explainability, which supports the right to contest high-stakes decisions.")
Q(R,"A strong credit model shows an unresolved urban and rural approval gap. Leadership wants either full launch or no launch.",
 "Which option best reflects the sample report's approach?",
 "A limited single-region pilot with a fairness re-audit",["Full national launch with no conditions","Cancelling the project permanently","Launching but removing human review"],
 "The sample report recommended conditional approval for a limited pilot, removing the proxy feature, testing equal opportunity and re-auditing at three months.")
Q(R,"A company says responsible AI practices will guarantee its new chatbot never makes a harmful mistake.",
 "What does the course say about this claim?",
 "Responsible AI reduces and manages risk, but cannot guarantee zero failure",["It is accurate if the model is tested once","Responsible AI makes monitoring unnecessary","Responsible AI is free and risk-free"],
 "The notes warn against presenting responsible AI as cost-free or risk-eliminating. It brings real costs and trade-offs.")
Q(R,"A Jamaican bank's fraud AI could become more accurate by holding suspicious transactions for 24 hours, but customers would wait for urgent payments.",
 "Which ethical dilemma does this illustrate?",
 "Accuracy versus speed",["Open research versus misuse","Automation versus employment","Innovation versus regulation"],
 "The notes list accuracy versus speed as a dilemma. There is no clean answer; the skill is weighing both interests and justifying a position.")
Q(R,"Regulators ask a vendor to explain how its scoring model works. The vendor fears revealing proprietary methods to competitors.",
 "Which dilemma is this, and what is a reasonable path?",
 "Transparency versus trade secrets; disclose purpose, data and limits without the code",["Privacy versus security; refuse all disclosure","Safety versus convenience; publish everything","Automation versus jobs; replace the regulator"],
 "Meaningful transparency about purpose, data, logic and limits is possible without publishing proprietary code.")
Q(R,"A Jamaican startup plans to train an image generator on photographers' work scraped from the web without permission.",
 "Based on Getty Images versus Stability AI, what is the safer path?",
 "Negotiate licences before training",["Assume all scraping is settled as legal","Train first and ask later","Remove watermarks before training"],
 "The UK court left open whether AI training infringes copyright. Licensing before training respects creators and reduces legal risk.")
Q(R,"A new AI incident procedure says: Issues should be escalated soon, and the system will be restarted as needed.",
 "Based on the technical writing guidance, what is the main weakness?",
 "Vague language and passive voice hide when and who acts",["It is too short to be useful","It uses numbered steps","It defines its acronyms"],
 "Words like soon and as needed are vague, and passive voice hides who is responsible. Use measurable times and name who does each step.")
