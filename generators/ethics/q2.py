B="bias"
Q(B,"A Jamaican insurance firm trains a hiring AI on ten years of past hires. In that period, almost no women were promoted into claims management, and the AI now ranks male candidates higher for those roles.",
 "Which type of bias is this?",
 "Historical bias",["Automation bias","Confirmation bias","Measurement bias"],
 "The data faithfully records past unfair decisions, and the model reproduces them. That is historical bias, even though nobody told it to discriminate.")
Q(B,"A face-verification system for a Caribbean bank app was trained mostly on lighter-skinned faces. It fails far more often for darker-skinned customers.",
 "Which type of bias best explains this?",
 "Representation bias",["Historical bias","Automation bias","Confirmation bias"],
 "Some groups are missing or scarce in the training data, so the model performs worse for them. The Gender Shades research found this pattern in commercial systems.")
Q(B,"A loan officer at a credit union approves every AI recommendation without opening the applicant's file, saying the system is the expert.",
 "Which type of bias is the officer showing?",
 "Automation bias",["Sampling bias","Representation bias","Historical bias"],
 "Automation bias is over-trusting AI output just because a computer produced it. It turns human review into a rubber stamp.")
Q(B,"A health ministry algorithm uses past healthcare spending to estimate how sick a patient is. Patients from poorer areas, who historically spent less on care, are rated as healthier than they really are.",
 "What is the core problem with the model's target?",
 "Measurement bias, because cost is a flawed stand-in for need",["Automation bias by the doctors","Sampling bias from too many patients","Confirmation bias by the patients"],
 "The outcome is measured with a flawed proxy, so the label itself is biased. This mirrors the Obermeyer study, where cost underestimated Black patients' needs.")
Q(B,"A team builds a crop-loan model using survey data gathered only through a smartphone app. Older farmers in rural parishes rarely use smartphones and are barely in the data.",
 "Which bias arose during data collection?",
 "Sampling bias",["Automation bias","Confirmation bias","Algorithmic amplification only"],
 "Sampling bias happens when some groups are under-sampled during collection. The collection method shaped who was included.")
Q(B,"A data scientist expects her model to be fair. When one test shows a gap for older applicants, she dismisses it as noise but accepts every test that shows no gap.",
 "Which bias is she showing?",
 "Confirmation bias",["Automation bias","Historical bias","Representation bias"],
 "Confirmation bias is favouring results that match what you already expect. Every result, including unwelcome ones, should be investigated.")
Q(B,"A predictive policing tool sends extra patrols to one Kingston community. More patrols lead to more recorded arrests there, and the next model update rates the community as even higher risk.",
 "What mechanism is driving this growing bias?",
 "A feedback loop",["Measurement of true crime rates","Representation bias in face data","Confirmation bias by residents"],
 "The system's own decisions become its future training data, so its first assumption is confirmed with no outside check. The Home Office visa tool showed the same loop.")
Q(B,"A social media company hires overseas moderators to label posts as toxic for a training dataset. Many harmless posts written in Jamaican Patois are labelled toxic.",
 "Where has bias entered this system?",
 "Through labelling decisions that became the ground truth",["Through a feedback loop of arrests","Through automation bias by users","Through the data retention schedule"],
 "Labellers' cultural assumptions get baked into the training labels, and the model learns them as fact.")
Q(B,"A tax authority's fraud tool is tuned purely to maximise how many fraud cases it catches. Nobody tracks how many honest taxpayers it wrongly flags.",
 "What source of bias does this illustrate?",
 "A biased definition of success",["Representation bias in tax data","Automation bias by auditors","Historical bias in tax laws"],
 "Choosing catch rate as the only target is not neutral, because it ignores the cost of false accusations. The success metric itself shapes who gets harmed.")
Q(B,"A credit union removes race and gender from its loan dataset and declares the model can no longer discriminate. The model still uses postal district, which tracks income and race closely.",
 "Why is the credit union's claim unsafe?",
 "Postal district can act as a proxy for the removed traits",["Removing race and gender makes the model illegal","Postal district has no link to people","The model will now be less accurate for everyone"],
 "A proxy variable correlates with a protected characteristic and brings its effect back in. The notes warn against assuming removal of a field solves discrimination.")
Q(B,"A loan model is 86 percent accurate for rural applicants and 88 percent for urban applicants. It approves 49 percent of rural applicants and 71 percent of urban applicants.",
 "Which statement about fairness is correct?",
 "Equal accuracy is roughly met, but approval outcomes are very unequal",["The model is fair because accuracy is similar","The model fails equal accuracy badly","Approval gaps cannot indicate a fairness problem"],
 "Similar accuracy does not mean fair outcomes. The 22-point approval gap needs investigating, as accurate and fair are different things.")
Q(B,"A benefits fraud model wrongly flags 12 percent of honest claimants with disabilities, but only 4 percent of honest claimants without disabilities. Flagged claimants face stressful investigations.",
 "Which fairness metric is failed?",
 "Equal false-positive rate",["Equal accuracy only","Equal opportunity","Data minimisation"],
 "Equal false-positive rate requires each group to be wrongly flagged at the same rate. Being wrongly investigated is a real harm even if the person is later cleared.")
Q(B,"An audit looks only at applicants who later repaid their loans in full. The model approved 90 percent of these urban applicants but only 70 percent of these rural applicants.",
 "Which fairness definition does this check, and is it met?",
 "Equal opportunity, and it is not met",["Equal accuracy, and it is met","Equal false-positive rate, and it is met","Equal opportunity, and it is met"],
 "Equal opportunity asks whether people who truly deserve the positive outcome receive it at the same rate in each group. A 90 versus 70 gap fails it.")
Q(B,"A diabetic eye-screening AI used in Jamaican clinics is right 95 percent of the time for one ethnic group and 80 percent for another.",
 "Which fairness metric is most directly failed?",
 "Equal accuracy",["Equal opportunity only","Purpose limitation","Equal false-positive rate only"],
 "Equal accuracy means the model is right the same proportion of the time for each group. A 15-point accuracy gap fails it directly.")
Q(B,"A data team tries to tune a model to meet equal accuracy, equal false-positive rate and equal opportunity at the same time. The groups have different underlying rates of default, and they keep failing.",
 "What is the best explanation?",
 "With different base rates, meeting every definition at once is usually impossible",["The team has not tried hard enough yet","Fairness metrics only apply to facial recognition","They should drop fairness testing completely"],
 "This is a proven mathematical result, not a failure of effort. Choosing which definition to prioritise is an ethical and legal decision that should be documented.")
Q(B,"A Ministry of Labour tool flags people for benefit fraud investigation. Campaigners say being wrongly investigated causes stress, lost payments and stigma.",
 "Which fairness metric would most directly address the campaigners' concern?",
 "Equal false-positive rate",["Equal accuracy","Equal opportunity","Overall catch rate"],
 "The harm comes from wrongful flags, so equal false-positive rate is the most relevant measure.")
Q(B,"A scholarship AI in Jamaica must ensure that, among students who genuinely meet the criteria, students from rural schools are selected at the same rate as urban students.",
 "Which fairness definition matches this goal?",
 "Equal opportunity",["Equal accuracy","Equal false-positive rate","Storage limitation"],
 "Equal opportunity is about equal positive outcomes among those who truly deserve them. It focuses on qualified people, not on overall accuracy.")
Q(B,"To fix bias, a team simply deletes the nationality column from a visa-risk model, but keeps place of birth and first language.",
 "What is the main weakness of this mitigation?",
 "Proxies like birthplace and language can carry the same information",["Deleting columns is illegal in Jamaica","It makes the model impossible to train","It removes all bias, so there is no weakness"],
 "Removing protected characteristics is simple and well meant, but proxy variables can smuggle the same information back in.")
Q(B,"A team collects far more diverse training data for a CV screener. However, the original labels of good hire still reflect managers' past biased judgements.",
 "What limitation of diversifying data does this show?",
 "It fixes who is covered, but not biased labels",["It always removes all bias","It is cheap and fast to do","It breaks data protection law"],
 "Diverse data addresses underrepresentation but does nothing about labels that encode biased judgements. It can also be expensive and slow.")
Q(B,"Engineers add a constraint forcing equal false-positive rates across groups. Afterwards, accuracy for one group drops noticeably.",
 "Which known disadvantage of fairness constraints does this show?",
 "Enforcing one fairness metric can worsen another",["Constraints are not measurable","Constraints remove the need for testing","Constraints only work on small datasets"],
 "Fairness constraints directly target a chosen metric, but you must choose which one and accept trade-offs. Improving one measure can worsen another.")
Q(B,"A government agency says its fraud AI is fair because a human caseworker reviews every case the AI flags before action is taken.",
 "What is the key weakness in this defence?",
 "Human review does not fix bias in who gets flagged",["Human reviewers are never biased","Review makes the AI more accurate automatically","Flagged cases do not need review at all"],
 "This mirrors the UK DWP case. If the AI selects one group more often, that group still faces more scrutiny, even if reviewers act fairly.")
Q(B,"A bank uses a tool that highlights which features drove each loan decision. An auditor finds the highlighted reasons are only approximations of what the complex model actually did.",
 "What disadvantage of explainability tooling does this illustrate?",
 "Explanations can mislead if they approximate the real reasoning",["Explanations always reveal the exact logic","Explanations break the right to contest","Explainability tools increase bias directly"],
 "Explainability tools support trust and the right to contest, but for complex models their explanations may only approximate the true reasoning.")
Q(B,"A fintech hires a highly diverse development team but skips bias testing and trains on historical data that disadvantages women.",
 "What is the most likely result?",
 "The system can still be biased, since a diverse team alone is not enough",["The system will be fair because the team is diverse","The data bias cancels out automatically","Regulators will exempt the system"],
 "Diverse teams catch blind spots, but with biased data and no testing process they will still ship a biased system.")
Q(B,"A telco commissions an independent bias audit before launching an AI credit tool for phone financing.",
 "What is a key advantage, and a key limit, of such audits?",
 "They catch problems early, but are only as good as their metrics and test data",["They guarantee the system is bias free forever","They are free and replace monitoring","They remove legal duties from the telco"],
 "Pre-deployment audits catch problems before harm and create a documented record. Their quality depends on the fairness definitions and test data used.")
Q(B,"A Jamaican government agency's voice assistant works well in formal Standard English but often fails when citizens speak Patois or have strong rural accents. Managers want to launch because it works for most users.",
 "Which principle is being neglected, and what is the best step?",
 "Inclusiveness; test and improve across accents before launch",["Data minimisation; collect fewer voice samples","Storage limitation; delete recordings faster","Non-maleficence; launch and fix complaints later"],
 "Inclusiveness means designing for the full range of real users. The notes use Patois testing as their Jamaican example.")
Q(B,"A product team designing an online exam platform asks at the very start: who will use this, including students with dyslexia, older phones or slow internet?",
 "Which approach does this reflect?",
 "Designing for inclusion from the start",["Bias mitigation after launch","Automation bias prevention","Purpose limitation"],
 "Inclusion asks who have we built this for at the start, instead of who did we accidentally exclude after launch.")
Q(B,"A police force uses live facial recognition in public. A court later finds it never checked whether the software was biased by race or sex, and did not know what data it was trained on.",
 "Based on the Bridges case, what was the central failure?",
 "Not properly investigating the risk of bias before deployment",["Using facial recognition at all","Suffering a data breach","Breaching copyright in the photos"],
 "In Bridges, the UK Court of Appeal found failing to ask about bias was itself part of the unlawfulness under the Public Sector Equality Duty.")
Q(B,"A visa-processing algorithm rates applications red, amber or green using the applicant's nationality. Applicants from some countries are refused more, and those refusals feed back into the risk scores.",
 "Why did campaigners argue this was racial discrimination in substance?",
 "Nationality acted as a proxy for race, reinforced by a feedback loop",["Race was typed directly into the model","The tool was too slow to process visas","The tool kept data longer than needed"],
 "In the UK Home Office case, nationality stood in for race and the loop confirmed its own scores. The government scrapped the tool before a full hearing.")
Q(B,"A sentencing-support tool never uses race as an input, yet it flags Black defendants as high risk more often than white defendants with similar records.",
 "What does this case show?",
 "Bias can arise through proxies even without a race field",["Race must be an input for bias to occur","The tool must be perfectly accurate","Risk tools cannot be used by courts at all"],
 "The COMPAS case showed proxy bias without race as an input. A court later allowed its use only as advisory, not determinative.")
Q(B,"A vendor advertises its face recognition as 95 percent accurate overall. Independent tests show error rates far higher for darker-skinned women than lighter-skinned men.",
 "What lesson does this teach?",
 "High overall accuracy can hide large subgroup disparities",["Overall accuracy is the only figure that matters","The tests must be wrong","Subgroup testing breaks privacy law"],
 "Gender Shades found that aggregate accuracy hid serious subgroup gaps. Results should always be broken down by group.")
Q(B,"A hospital algorithm uses a plausible-looking proxy to decide who gets extra care. Later it is found to underrate the needs of a disadvantaged group.",
 "What should the developers have done first?",
 "Validated the proxy against actual health outcomes",["Used a larger neural network","Removed all patient data","Relied on doctors to spot errors later"],
 "In the Obermeyer case, cost was a reasonable-sounding proxy that encoded inequity. Validating it against real outcomes would have revealed the gap.")
Q(B,"A recruitment AI was scrapped after learning to downgrade CVs mentioning women's clubs. The company says the algorithm was to blame.",
 "According to the course, who is accountable and what was missing?",
 "The company that approved it; subgroup bias testing was missing",["Only the algorithm, since it learned on its own","The female applicants, for their CVs","Nobody, because the tool was experimental"],
 "In the Amazon case, accountability sits with the organisation that approved the training approach. Testing by subgroup before deployment would have caught it.")
Q(B,"Your company's CV screener downgrades applicants who mention a career break. Many people with career breaks are mothers or carers.",
 "What is the best first move?",
 "Investigate why career breaks link to rejection and whether it is a proxy",["Hide career breaks from recruiters only","Ship it, as career breaks are not protected","Remove all women from the training data"],
 "A career break may act as a proxy for gender or caring duties. Understanding the cause comes before choosing a fix.")
Q(B,"A bank executive says: Our AI cannot be biased because it is maths, and nobody programmed it to discriminate.",
 "Which statement from the course best answers the executive?",
 "AI does not need to intend discrimination to produce discriminatory outcomes",["Maths-based systems are always objective","Bias only exists if a developer intends it","Unintentional bias is legally irrelevant"],
 "Bias comes from data, proxies and design choices, not intent. It hides behind the appearance of objectivity.")
Q(B,"A UK employer's AI screening tool produces worse outcomes for older applicants. Nobody meant to discriminate and age was never an input.",
 "How does UK discrimination law generally treat this?",
 "It is effects-based, so the employer can still be liable",["It is intent-based, so there is no liability","Only direct use of age can create liability","AI decisions are exempt from equality law"],
 "UK law is mostly effects-based. Indirect discrimination through proxies can create liability even without intent.")
Q(B,"A Jamaican recruitment AI rejects nearly all applicants from two rural parishes. Parish is not a protected characteristic, but the pattern reflects regional poverty.",
 "Which principle is most at risk?",
 "Non-discrimination, through indirect regional bias",["Storage limitation","Electronic signature validity","Human-in-command"],
 "The notes give this as the Jamaican example of non-discrimination. A proxy such as parish can encode socioeconomic or regional bias.")
