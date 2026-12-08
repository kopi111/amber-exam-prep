import json, random

TOPICS = [
 {"id": "foundations", "name": "Foundations of Professional Communication", "notes": [
  "Professional communication is the purposeful exchange of information at work or in school, shaped by a clear purpose, an intended audience, and a standard of clarity, accuracy, and respect.",
  "Casual communication is often unplanned and assumes shared context, while professional communication always has a goal, such as to inform, persuade, instruct, or document.",
  "Texting a friend that your code is broken again is casual. Telling your team that the login endpoint returns a 500 error above 50 requests per second is professional, even though it is the same fact.",
  "The communication process runs from sender, to message, to channel, to receiver, and back through feedback. Noise can disrupt any step along the way.",
  "The channel is the medium you choose, such as email, a meeting, a chat message, a formal report, or a presentation.",
  "Feedback is the receiver's response, spoken or unspoken, and it tells the sender whether the message landed as intended.",
  "Physical noise is a loud room or a poor video connection. Semantic noise is jargon or wording the receiver reads differently from what you meant.",
  "Psychological noise is stress, distraction, or an assumption in the receiver's mind. Cultural noise comes from different norms about directness, formality, or hierarchy.",
  "Channel noise happens when the channel does not suit the message, such as delivering a sensitive point in a one line chat message.",
  "The course example of semantic noise is the message, model's underperforming, might need to retrain. A product manager cannot tell whether that is urgent or optional.",
  "The seven Cs are Clear, Concise, Concrete, Correct, Coherent, Complete, and Courteous.",
  "Clear means one obvious meaning. Concise means no padding. Concrete means specific facts and figures, such as response time rising from 200 milliseconds to 1.2 seconds instead of saying it got slower.",
  "Correct means accurate facts, grammar, and terms, such as never using precision and recall as if they were the same thing.",
  "Coherent means ideas flow in a sensible order. Complete means nothing is left for the reader to guess, such as giving the environment, steps to reproduce, and impact in a bug report.",
  "Courteous means respectful even in disagreement, for example saying, I don't think this approach will scale, here's why, instead of, this is a bad idea.",
  "The modes of professional communication are written, verbal, presentational, non-verbal, visual, and digital or asynchronous. One project usually needs all of them.",
  "Non-verbal communication includes tone of voice, body language, facial expression, and silence and pacing. The same words can sound curious or dismissive depending on tone.",
  "Use chat for a quick clarifying question, email or a shared document for a decision that needs a record, and a call or face to face talk for a sensitive topic.",
  "Use a structured document for a formal deliverable, and a direct message or a call for an urgent, blocking issue.",
  "Good etiquette means replying within the expected time, matching the formality of the situation, proofreading anything going outside your team, and briefly acknowledging messages.",
  "Common barriers are jargon overload, assumed context, poor listening, cultural and generational differences, channel mismatch, and overconfidence that you were understood.",
  "The fix for nearly every barrier is a feedback check, such as asking, what's your understanding of the next step?",
  "Communication ethics means honesty about what you know including uncertainty, transparency about problems before you are asked, confidentiality, and respect.",
  "If a model performs worse for one group, you must disclose it clearly to stakeholders, not bury it in a footnote.",
  "The professional mindset has four habits: self-awareness, adaptability, seeking feedback, and continuous improvement. Active listening means giving full attention and paraphrasing back what you heard before you respond.",
 ]},
 {"id": "reports", "name": "Engineering Reports and Technical Writing", "notes": [
  "An engineering report explains a technical problem, what was done to investigate or solve it, what was found, and what should happen next.",
  "Code tells a computer what to do. A report tells a person what happened, why it matters, and what to decide.",
  "Reports matter because they create a record, support decisions, protect you by showing what you knew and when, transfer knowledge, and are often the only part of your work non-engineers see.",
  "The AI report template runs: executive summary, introduction, system overview, data description, methodology, results, bias and fairness, discussion, limitations, conclusions, recommendations, references, and appendices.",
  "The executive summary is the most read part of a report and must stand alone. It states the problem, what was done, what was found, and the recommendation. Write it last even though it appears first.",
  "The introduction has three parts. Purpose states the question and the decision it supports. Scope says what is covered and what is deliberately not covered. Background gives the context a reader needs.",
  "The system overview describes in plain language what the system does and where humans stay involved, because non-technical stakeholders often read only this section.",
  "The data description says where the data came from, which features were used, and how the data was cleaned and anonymised. It is where a careful reader looks for the root cause of later problems.",
  "The methodology makes a report verifiable. An expert should be able to judge the approach and in principle repeat it. Vague methodology is the most common weakness in early career reports.",
  "Results are reported, not interpreted. Give the actual numbers, tables, or charts. Mixing results with interpretation is the second most common weakness.",
  "The bias and fairness section exists because a model can be accurate and still produce inequitable outcomes. It checks subgroup results and fairness metrics such as equal accuracy and equal opportunity.",
  "A proxy variable is a feature that is not a protected characteristic but correlates strongly with one, such as postal code in the sample credit risk report.",
  "The discussion interprets the results in plain language and answers the question, so what? It compares findings with expectations, earlier versions, or benchmarks.",
  "Every report has limitations. Stating them makes the report trustworthy, and a report with no limitations should make a careful reader more suspicious.",
  "The conclusion answers the exact question from the purpose, directly and without hedging. Recommendations must say what action, who owns it, and by when.",
  "References make claims traceable to real laws, standards, or policies, and auditors often check them first. Appendices hold supporting detail, but nothing in them should be needed to understand the conclusions.",
  "In the sample report, CreditScore AI version 2 reached 87 percent accuracy against 78 percent for the manual process, but approved rural applicants at 58 percent against 72 percent for urban applicants.",
  "The sample report concluded the model was technically sound but not ready for unconditional deployment, and recommended a limited single region pilot with human review of every decline.",
  "Report types include feasibility, progress, test or evaluation, incident, design, inspection or audit, and research reports. AI work adds model cards, fairness audits, AI incident reports, and data quality reports.",
  "An incident report states what happened, the impact, the root cause, the resolution, and next steps with an owner and a target date.",
  "Technical writing explains a process or system so clearly that the reader can use it without asking the writer any follow up questions.",
  "Know your audience, use plain direct language, use numbered steps for actions in order, define every acronym on first use, and keep your terms consistent.",
  "Prefer the active voice, never bury warnings in long paragraphs, never skip obvious steps, give one instruction per sentence, and replace vague words like soon with exact numbers.",
  "Outdated documentation can be worse than none, so every document needs an owner. Test instructions on someone unfamiliar with the task, and fix wherever they hesitate.",
  "The technical writing process is plan, research, draft, review and test, revise, then publish and maintain. When the product changes, you loop back to research.",
 ]},
 {"id": "presentations", "name": "Presentation and Pitch Skills", "notes": [
  "A presentation is a planned spoken delivery, usually supported by visuals, that aims to inform, persuade, or update a specific audience.",
  "Step one is to know your audience and your purpose. Finish the sentence: by the end of this talk, this audience should understand, believe, or decide something specific.",
  "Presenting the same content the same way to every audience is the most common mistake AI professionals make. Engineers want precision and recall, while a chief executive wants cost, risk, and return on investment.",
  "Step two is to define one core message, the one idea that should survive even if listeners forget everything else. A talk with five equally weighted points has no message at all.",
  "Write your core message before your slides. If you write slides first, you end up with a list of facts instead of a message.",
  "A reliable structure is opening hook, context, core content, implications, and a closing call to action.",
  "The hook grabs attention and says why the topic matters within the first 30 seconds, for example, our current fraud system misses 22 percent of fraud cases.",
  "Context should be the minimum background the audience needs, and no more. Implications explain what the findings mean for this particular audience.",
  "The close is a call to action, such as, I'm asking for approval to run a 90 day pilot. Write your closing line before your opening line.",
  "Translate technical content using three levels: the technical peer version, the curious non-expert version, and a one line outcome.",
  "A useful test is whether a smart twelve year old could follow your sentence. If not, simplify it for a non-technical audience.",
  "Visuals should support what you say, not repeat it. A wall of text that you read aloud competes with your voice, because people either read or listen, rarely both.",
  "Instead of four metrics in bullet points, show a simple chart of the one or two metrics that matter to this audience, and say the rest aloud.",
  "Ask of every slide: if I removed all the text and talked over a blank screen, would this slide still add anything?",
  "Common mistakes include assuming shared vocabulary, reading slides word for word, cramming every metric onto one slide, and rushing the explanation of why a result matters.",
  "For the SmartBudget JA pitch, each group had seven strictly timed minutes on Zoom, followed by two to four minutes of questions.",
  "The running order was: what SmartBudget JA is with its benefits and limits, then pitches to the teacher, the student, the everyday user, and the software developer, then the responsible AI verdict and close.",
  "Each audience gets about 75 seconds, so pick the one or two points that matter most to that person, in the tone that suits them.",
  "If you have too many slides, do not delete them. Move the extras after your closing slide as backup slides, since the full deck is still marked.",
  "At least four members must speak, one per audience. The trainer then questions members who did not present, about any slide, so everyone must be able to explain the whole deck.",
  "Do not read your slides. Speak in your own words, short notes are fine, and rehearse with a timer at least twice.",
  "Be logged in to Zoom with your deck ready before your group is called. If your computer has no headset, join on your phone for audio. Missing audio is not an excuse, and absent presenters get zero.",
  "The pitch rules required no AI generated content and the truth about the app: real benefits and real limits for every audience.",
 ]},
 {"id": "oral", "name": "Oral Communication and Delivery", "notes": [
  "Oral communication is the real time spoken exchange of information, where tone, pacing, body language, and live responses all carry meaning that text cannot.",
  "Written communication gives you time to edit, but oral communication does not. You are judged live on whether you truly understand what you built.",
  "Leadership decisions often happen in the room. A budget can be approved or a project killed based on how convincingly you speak.",
  "Live questions expose gaps immediately, while a written report can quietly gloss over a weak point.",
  "Trust is built or lost in real time. An engineer who calmly explains a model's limits without panic or over promising earns more credibility than one who only sounds confident reading a script.",
  "Rehearse out loud, standing up, ideally in front of another person or a recording. Reading slides silently tests whether you can read, not whether you can speak.",
  "Time your most technical section. If it runs long, simplify it rather than speeding through it.",
  "Nervous speakers speed up, so deliberately slow down, especially at your most important sentence.",
  "A short pause after a key point gives it weight and lets the audience absorb it. Silence is a tool, not a failure.",
  "Make eye contact with individual people, not the slide or the back wall. That turns recitation into communication.",
  "Vary your tone of voice, because a flat delivery makes even exciting results sound routine. Stand still enough to look composed, but not rigid.",
  "When you disclose a limitation or failure, slow down and state it plainly rather than mumbling past it. That shows accountability.",
  "Work on one delivery habit per presentation, such as pace, pauses, or eye contact. Trying to fix everything at once usually fixes nothing.",
  "Questions are not an interruption. In technical reviews they are often the real point of the session.",
  "Bluffing or over defending damages credibility far more than saying, I don't know, but here's how I'd find out.",
  "Before presenting, write down the three toughest questions you could be asked and prepare a genuine answer to each.",
  "A weak answer to a bias question is, it just follows the data, so it's objective. A strong answer says what subgroups were tested, what was found, and what is still being monitored.",
  "Treating questions about limitations as attacks is a common mistake. They are a legitimate and expected part of the conversation.",
  "Follow up in writing within 24 hours, confirming what was decided, what questions remain open, and what happens next, because people misremember spoken conversations within days.",
  "Active listening means giving full attention, not preparing your reply while the other person is still talking, and paraphrasing back what you heard to confirm it.",
  "Check understanding with an open question, such as asking what the listener sees as the next step, rather than assuming the message landed.",
  "On video calls, calm and measured body language and tone communicate competence, while a flustered explanation can undermine confidence even when the content is correct.",
  "The engineers trusted with the highest stakes work are often the ones who can answer any question clearly, honestly, and calmly in front of a room.",
 ]},
]

Q = []
def q(topic, scenario, question, correct, wrongs, explanation):
    Q.append((topic, scenario, question, correct, wrongs, explanation))

# ---------------- FOUNDATIONS (40) ----------------
F = "foundations"
q(F, "Shanice is a junior developer at a Kingston fintech. The payment API failed again during lunch-hour traffic, and she needs to tell the engineering team in their work channel.",
  "Which message is the professional version?",
  "The payment endpoint returns a 500 error when traffic passes 50 requests per second.",
  ["Ugh, payments broke again lol, someone check it.", "Payments are acting weird again, might be nothing.", "Hey all, big problem, please fix the payment thing ASAP!!!"],
  "Professional communication states the fact precisely for the team. The other versions are casual, vague, or alarmist and leave the reader guessing.")
q(F, "An AI engineer in Montego Bay posts in chat: \"Model's underperforming, might need to retrain.\" The product manager is unsure whether to pause the release or ignore it.",
  "What type of noise caused this confusion?",
  "Semantic noise", ["Physical noise", "Cultural noise", "Psychological noise"],
  "The imprecise wording could be read as urgent or optional, which is semantic noise. Nothing in the room or the receiver's mood caused it.")
q(F, "Andre presents his chatbot results at a co-working space in New Kingston while construction drilling next door makes it hard for the audience to hear him.",
  "Which type of noise is affecting his communication?",
  "Physical noise", ["Semantic noise", "Channel noise", "Cultural noise"],
  "A loud room is physical noise. Semantic noise would come from confusing wording, not from the environment.")
q(F, "Rumours of job cuts are spreading at a call centre. A supervisor emails a neutral note asking staff to update their timesheets, and several agents read it as a warning that they are being watched.",
  "Which type of noise best explains how the message was received?",
  "Psychological noise", ["Physical noise", "Semantic noise", "Channel noise"],
  "Stress and existing assumptions in the receivers coloured their interpretation, which is psychological noise. The wording itself was not ambiguous.")
q(F, "A new data analyst from a very hierarchical workplace never questions the team lead in meetings, even when she spots errors. The team lead takes her silence as full agreement.",
  "Which barrier is most likely at work?",
  "Cultural noise around hierarchy and directness", ["Physical noise in the meeting room", "Semantic noise from technical jargon", "Channel noise from using email"],
  "Different norms about hierarchy and directness are cultural noise. The problem is not the room, the wording, or the channel.")
q(F, "A team lead needs to tell a developer that his code caused an outage that upset a major client. He sends a single line in the group chat: \"Your bug cost us the client.\"",
  "What is the main communication problem?",
  "A sensitive message was sent through a channel too thin to carry it", ["The message was not concise enough", "The lead should have used more technical terms", "The message should have been sent by email to the whole company"],
  "Sensitive topics need a call or a face to face conversation. A one line chat is channel noise and also damages courtesy.")
q(F, "Kemar explains a data pipeline change to his manager. She nods, but Kemar is not sure she understood which reports will be affected.",
  "Which part of the communication process tells Kemar whether the message actually landed?",
  "Feedback", ["Channel", "Noise", "Message"],
  "Feedback is the receiver's response that shows whether the message was understood. The channel is only the medium used.")
q(F, "A project manager is deciding whether to send a model update as a chat message, an email, or a short meeting.",
  "Which element of the communication process is she choosing?",
  "The channel", ["The feedback", "The receiver", "The noise"],
  "The channel is the medium. Choosing between chat, email, and a meeting is a channel decision.")
q(F, "An engineer's status update says: \"There might be some issues with the model lately.\" The manager cannot tell what is wrong or how serious it is.",
  "Which rewrite best fixes the message for clarity?",
  "The model's accuracy dropped 4 percent this week.", ["There may possibly be a few small issues to look at.", "The model is having some problems, nothing major.", "Things with the model are not great right now."],
  "Clear means one obvious meaning, and the course example is the accuracy dropped 4 percent. The other rewrites stay vague.")
q(F, "A support ticket at a Spanish Town telecom says: \"The app got slower after the update.\"",
  "Which of the seven Cs does this ticket fail most clearly?",
  "Concrete", ["Courteous", "Coherent", "Concise"],
  "Concrete means specific facts and figures, such as response time going from 200 milliseconds to 1.2 seconds. The ticket is polite and short, but not specific.")
q(F, "Tanya edits an email that reads: \"In order to ensure that we are able to meet the deadline, it is necessary that we begin testing.\"",
  "Which of the seven Cs is she mainly applying if she cuts it to \"To meet the deadline, we must start testing\"?",
  "Concise", ["Concrete", "Complete", "Correct"],
  "Removing padding such as in order to is conciseness. No new facts were added, so it is not about concreteness.")
q(F, "In a weekly report, an intern writes that the classifier's precision was 90 percent, but the number he quotes is actually the share of real fraud cases the model caught.",
  "Which of the seven Cs has been broken?",
  "Correct", ["Courteous", "Concise", "Coherent"],
  "Using precision and recall interchangeably is a terminology error, which breaks Correct. The share of real cases caught is recall.")
q(F, "A bug report submitted to the IT helpdesk simply says: \"Login is broken.\"",
  "What should be added to make it complete?",
  "The environment, steps to reproduce, and the impact", ["A more polite greeting and sign off", "Shorter wording and fewer details", "A list of everyone who might be blamed"],
  "Complete means nothing is left for the reader to guess. The course example lists the environment, steps to reproduce, and impact.")
q(F, "Dwight's incident email starts with what he needs from the team, jumps back to when the error began, then explains impact, and ends with what happened.",
  "Which of the seven Cs does the email fail most?",
  "Coherent", ["Concise", "Concrete", "Courteous"],
  "Coherent means ideas connect in a sensible order, such as what happened, when, why it matters, and what is needed. Dwight has the facts but in a confusing order.")
q(F, "During a design review, a senior engineer disagrees with a junior's proposal to store all chat logs in one database table.",
  "Which response best shows courtesy while still disagreeing?",
  "I don't think this will scale past our current load, and here's why.", ["This is a bad idea and won't work.", "Fine, do whatever you want with it.", "Whoever suggested this hasn't built anything real."],
  "Courteous means respectful even in disagreement, and the course gives almost this exact wording. Agreeing silently avoids the issue instead of communicating.")
q(F, "A shift supervisor at a BPO in Portmore sends: \"Pls fix the dashboard thing asap.\" The developer has no idea which dashboard, what is wrong, or the deadline.",
  "Which two of the seven Cs does the message fail most?",
  "Complete and concrete", ["Courteous and correct", "Concise and coherent", "Correct and coherent"],
  "The message leaves out which dashboard, the fault, and the deadline, so it is incomplete and not concrete. It is short, so conciseness is not the problem.")
q(F, "Kadian needs to ask a colleague which branch name the team agreed to use for the new feature.",
  "Which channel is most appropriate?",
  "A quick chat message on Teams", ["A formal written report", "A scheduled one hour meeting", "A printed memo"],
  "The channel guide recommends a chat message for a quick clarifying question. A report or meeting is far too heavy for it.")
q(F, "After a long call, the team agrees to switch the data warehouse provider next quarter. Someone will need to show later who agreed and why.",
  "What is the best way to communicate this decision?",
  "An email or shared document recording the decision", ["A quick voice note to one teammate", "Nothing, since everyone was on the call", "A reaction emoji in the group chat"],
  "A decision that needs a record belongs in email or a shared document. Spoken agreements are misremembered within days.")
q(F, "At 11 p.m., the online payment system at a Kingston pharmacy chain goes down, and the on-call engineer needs the database administrator immediately.",
  "What is the best way to reach the database administrator?",
  "Call or direct message the administrator directly", ["Send an email and wait for the morning", "Post in a general channel and hope someone sees it", "Add it to next week's meeting agenda"],
  "An urgent, blocking issue needs a direct message or call, not a message that might sit unread.")
q(F, "A ministry client asks for the final evaluation of a document classification model that will be presented to its board.",
  "Which channel fits this deliverable?",
  "A structured report", ["A series of chat messages", "A phone call summary", "An informal voice note"],
  "A formal deliverable calls for a structured document or report, according to the channel guide.")
q(F, "Your manager emails a request at 9 a.m. that you cannot get to until tomorrow, because you are fixing a production issue.",
  "What is the most professional response?",
  "Reply briefly to acknowledge it and say when you will handle it", ["Ignore it until you have time to do it fully", "Forward it to a random colleague without comment", "Reply that you are too busy for this"],
  "Etiquette says to acknowledge messages and say so if you cannot meet the expected timeframe. Silence leaves the sender wondering if it was seen.")
q(F, "Jerome usually writes casual messages to teammates. Today he must email a Permanent Secretary to request access to a government dataset.",
  "Which etiquette principle should guide his email?",
  "Match the formality of the person and situation", ["Keep his usual casual style for consistency", "Use as much technical jargon as possible", "Write in all capital letters to show importance"],
  "Professionals match the formality of the person and situation, not just their own default style.")
q(F, "A data scientist is about to send a project summary to an external client. She typed it quickly and has not reread it.",
  "What should she do before sending it?",
  "Proofread it, since it goes outside the team", ["Send it now, since speed matters most", "Add more jargon so it looks expert", "Copy the whole company for visibility"],
  "Proofreading anything read outside your immediate team is basic professional etiquette.")
q(F, "An ML engineer explains a delay to the HR manager by saying the hyperparameter sweep and F1 regression on the validation fold need another sprint. The HR manager looks lost.",
  "Which barrier to communication is this?",
  "Jargon overload", ["Channel mismatch", "Cultural difference", "Physical noise"],
  "Using technical terms without checking whether the audience shares them is jargon overload.")
q(F, "During a planning meeting, Nadine is mentally rehearsing her reply while her colleague is still explaining a data issue. She then answers a question he did not ask.",
  "Which barrier does this show?",
  "Poor listening", ["Assumed context", "Channel mismatch", "Jargon overload"],
  "Preparing your response while the other person is still talking is poor listening, as listed among the barriers.")
q(F, "A team lead explains a new deployment process once, clearly, and leaves. Two days later, half the team followed the old process.",
  "What would best have prevented this?",
  "A feedback check such as asking what each person sees as the next step", ["Speaking faster to cover more detail", "Sending the same message again in capital letters", "Assuming that a clear explanation is always understood"],
  "Overconfidence in clarity is a barrier, and the fix is a feedback check. Assuming understanding is the barrier itself.")
q(F, "A new intern receives a ticket: \"Fix the drift issue on the Ochi model.\" She has never heard of the Ochi model or what drift means for it.",
  "Which barrier has the ticket writer created?",
  "Assumed context", ["Psychological noise", "Physical noise", "Courtesy failure"],
  "Skipping background the receiver actually needs is assumed context.")
q(F, "A loan model for a Jamaican credit union performs noticeably worse for applicants over 60. The team wants to mention this only in a footnote so the report looks positive.",
  "What do professional communication ethics require?",
  "Disclose the weaker performance clearly to stakeholders", ["Leave it in the footnote, since it is still technically disclosed", "Remove it, since it complicates a positive report", "Mention it only if a stakeholder asks directly"],
  "Ethics require clear disclosure, not burying it in a footnote. Waiting to be asked breaks the principle of transparency.")
q(F, "A developer pastes a customer's full name, TRN, and account balance into a public company channel while asking for debugging help.",
  "Which ethical principle of professional communication was broken?",
  "Confidentiality", ["Conciseness", "Coherence", "Adaptability"],
  "Confidentiality means knowing what information to share, with whom, and through which channel.")
q(F, "A client asks how sure the team is that a crop disease detector will work in St. Elizabeth. Testing covered only two farms so far.",
  "Which answer best reflects honesty in professional communication?",
  "It worked well on two farms, but we have not tested it widely yet.", ["It is guaranteed to work anywhere in Jamaica.", "We would rather not discuss confidence levels.", "It is AI, so it will adapt to any farm."],
  "Honesty means representing what you know, including uncertainty. Over promising sounds competent but is misleading.")
q(F, "An engineer notices on Friday that a scheduled report has been sending incorrect totals to a client for a week. The client has not noticed yet.",
  "What does the principle of transparency call for?",
  "Tell the client about the problem proactively", ["Fix it quietly and say nothing", "Wait to see whether the client notices", "Blame the reporting tool if asked"],
  "Transparency means disclosing limitations or problems proactively, rather than waiting to be asked.")
q(F, "In a code review, Marlon replies to a teammate's question with \"That's an interesting approach\" in a flat, sarcastic voice. The teammate feels dismissed.",
  "What does this show about communication?",
  "Tone of voice can change the meaning of the same words", ["Only the written words carry meaning", "Code reviews should never include comments", "The teammate misread a clearly positive message"],
  "The course notes that the same sentence can sound curious or dismissive purely through tone.")
q(F, "Over a video call, Keisha explains to a hotel client why their booking chatbot failed overnight. Her content is accurate, but she is visibly flustered and keeps interrupting herself.",
  "What is the most likely effect on the client?",
  "Reduced confidence in the whole team", ["Increased trust because she seems honest", "No effect, since only the content matters", "Better understanding of the technical cause"],
  "A flustered delivery can undermine the client's confidence even when the content is correct. Calm, measured delivery communicates competence.")
q(F, "During a stand-up meeting, Ricardo sits with crossed arms, avoids eye contact, and answers in short phrases while explaining his progress.",
  "How is his non-verbal communication likely to affect his message?",
  "It may undercut an otherwise good update", ["It has no effect on an update", "It makes him look more confident", "It shows active listening"],
  "Crossed arms and lack of eye contact can undercut an otherwise well prepared explanation.")
q(F, "In one week, Joel briefs a fellow engineer, a compliance officer, and a school principal about the same attendance prediction tool.",
  "Which mindset habit is most important for him?",
  "Adaptability", ["Using one fixed script for everyone", "Avoiding non-technical audiences", "Relying only on written reports"],
  "Adaptability means adjusting register, channel, and depth for each audience, every time.")
q(F, "After her first client demo, Sasha asks a senior colleague which part of her explanation confused people.",
  "Which professional communication habit is she practising?",
  "Feedback-seeking", ["Confidentiality", "Channel selection", "Jargon reduction"],
  "Actively asking others how your communication landed is feedback-seeking.")
q(F, "To explain a new approval process for a mobile app, a team draws a flowchart of the steps and decision points.",
  "Which mode of professional communication is this?",
  "Visual", ["Verbal", "Non-verbal", "Presentational"],
  "Diagrams, flowcharts, charts, and slides belong to the visual mode.")
q(F, "A team is deploying a traffic prediction model for a municipal corporation. One engineer says she only needs to be good at writing reports, since that is her strength.",
  "Which statement from the course best responds to her?",
  "One project usually needs written, verbal, presentational, and digital communication", ["Each engineer should pick the single mode they are best at", "Only presentations matter to leadership", "Digital messages are not professional communication"],
  "The modes are not competing skills. One deployment will need a report, verbal briefings, a formal presentation, and chat coordination.")
q(F, "A product owner describes three changes she wants in a dashboard. Before replying, Omar says: \"So you want the date filter, a CSV export, and the parish breakdown, correct?\"",
  "What listening technique is Omar using?",
  "Paraphrasing to confirm understanding", ["Interrupting to save time", "Preparing his rebuttal", "Changing the subject"],
  "Paraphrasing back what you heard is a core active listening technique and a feedback check.")
q(F, "An analyst emails the whole department with the subject line \"Hi\" to ask one manager to approve a data request.",
  "What is the best way to improve this email?",
  "Send it to the one manager with a specific subject line", ["Keep the subject but add more recipients", "Leave the subject blank so it stands out", "Resend it every hour until someone replies"],
  "Good email etiquette uses a specific subject line and only the people who need it. A vague subject to everyone adds noise.")

# ---------------- REPORTS (60) ----------------
R = "reports"
def sec(scen, sentence, correct, wrongs, expl):
    q(R, scen, f"Which report section does this sentence belong in: \"{sentence}\"", correct, wrongs, expl)

sec("A student at a Kingston bank is drafting an evaluation report for a new loan scoring model.",
    "This report covers personal loans only; mortgages and business loans are not addressed.",
    "Scope", ["Purpose", "Limitations", "Background"],
    "Scope states what the report covers and deliberately does not cover. Limitations are about weaknesses in the work, not chosen boundaries.")
sec("Your team is writing up a credit risk model to replace an older scoring process.",
    "The manual scoring rubric has been used since 2019 and internal audit found it inconsistent between reviewers.",
    "Background", ["Executive summary", "Discussion", "Scope"],
    "Background gives the context a reader needs before the rest of the report makes sense.")
sec("An engineer begins the introduction of a fraud model report.",
    "This report evaluates whether fraud model version 3.2 is ready to replace version 3.1 in production.",
    "Purpose", ["Conclusions", "Scope", "Recommendations"],
    "The purpose states the question the report answers and the decision it supports. The conclusion later answers that question.")
sec("A report on a road accident hotspot predictor includes a table of accuracy, precision, and recall for the old and new systems.",
    "Accuracy rose from 78 percent with the manual process to 87 percent with the model.",
    "Results", ["Discussion", "Executive summary only", "Methodology"],
    "Results report the actual numbers without interpretation. Discussion is where you explain what they mean.")
sec("A team has finished its results tables for a credit model and is now writing the next section.",
    "The improvement is substantial, but the approval gap means the model is not ready for unconditional use.",
    "Discussion", ["Results", "Limitations", "References"],
    "The discussion interprets the results in plain language and answers so what. Results only state the numbers.")
sec("An evaluation report for a customer churn model is nearly complete.",
    "This evaluation used three years of historical data, which may not reflect conditions after recent interest rate changes.",
    "Limitations", ["Background", "Scope", "Data sources"],
    "Limitations state honestly what may weaken the findings. Scope describes chosen boundaries, not weaknesses.")
sec("A report's purpose asked whether a model is ready for deployment. The team is writing the section that answers it.",
    "The model is technically sound but not ready for unconditional deployment; a limited pilot is suitable.",
    "Conclusions", ["Executive summary", "Discussion", "Purpose"],
    "The conclusion answers the exact question from the purpose directly.")
sec("A report lists actions with names and dates in a table.",
    "Remove postal-code-linked regional indicators as a feature; owner: AI Engineering Team; within 30 days.",
    "Recommendations", ["Conclusions", "Limitations", "Appendices"],
    "Recommendations give a specific action, an owner, and a target date.")
sec("A report on a Jamaican lending model cites laws and internal policies.",
    "Jamaica Data Protection Act, 2020 (data handling and anonymisation requirements).",
    "References", ["Background", "Appendices", "Data preparation"],
    "References make legal and standards claims traceable to real sources.")
sec("A report has a 40 row table of every subgroup tested, with confidence intervals. The main text only uses the key figures.",
    "Full subgroup performance breakdown with confidence intervals for every tested group.",
    "Appendices", ["Results", "Executive summary", "Discussion"],
    "Appendices hold supporting detail that would slow the main narrative, such as full data tables.")
sec("A data scientist describes how the training data was handled before modelling.",
    "Records missing income verification were excluded, and names and national ID numbers were removed before training.",
    "Data description", ["Methodology", "Limitations", "System overview"],
    "Data preparation, including cleaning and anonymising, is part of the data description section.")
sec("A report explains the choice of algorithm.",
    "XGBoost was chosen over a deep neural network because feature contributions can be shown to loan officers.",
    "Methodology", ["Discussion", "System overview", "Recommendations"],
    "The model architecture and why it was chosen are part of the methodology, which makes the work verifiable.")
sec("A team explains how it split its data.",
    "The 41,200 labelled applications were split 70/15/15 into training, validation, and test sets, stratified by outcome.",
    "Methodology", ["Results", "Data sources", "Appendices"],
    "The training process, including the data split, belongs in the methodology.")
sec("A report includes a plain-language description for non-technical managers.",
    "The model gives each applicant a score from 0 to 100, and a loan officer keeps final authority on every application.",
    "System overview", ["Methodology", "Conclusions", "Bias and fairness"],
    "The system overview says in plain language what the system does and where humans stay involved.")
sec("A report investigates why rural applicants are approved less often.",
    "The 14 point approval gap traces to postal-code-linked indicators that act as a proxy for regional disadvantage.",
    "Bias, fairness, and ethical considerations", ["Results", "Data sources", "Scope"],
    "Explaining the cause of a subgroup disparity is the job of the bias and fairness section.")
q(R, "The Chief Executive of a Montego Bay insurer has five minutes before a board meeting and will read only one part of your 30 page model report.",
  "Which section must give her the problem, what was done, the findings, and the recommendation?",
  "The executive summary", ["The introduction", "The conclusions", "The discussion"],
  "The executive summary must stand alone for someone who reads nothing else. The conclusion only answers the purpose question.")
q(R, "Javier is starting his first engineering report and plans to write the sections in the order they appear, beginning with the executive summary.",
  "What does the course advise about when to write the executive summary?",
  "Write it last, even though it appears first", ["Write it first to plan the report", "Write it right after the methodology", "Skip it if the report is short"],
  "You can only summarise findings and recommendations once they exist, so the executive summary is written last.")
q(R, "A results section reads: \"Accuracy reached 87 percent, which proves our team did an outstanding job and the model is clearly ready.\"",
  "What is wrong with this sentence in the results section?",
  "It mixes interpretation into the results", ["It gives a number instead of a description", "It belongs in the references", "It should be in the appendix"],
  "Results are reported, not interpreted. Opinions about meaning and readiness belong in the discussion and conclusion.")
q(R, "A methodology section says only: \"We trained a model on the data and tested it.\"",
  "Why would a reviewer reject this?",
  "It is too vague for anyone to verify or repeat the work", ["It uses too much technical detail", "It should include the recommendations", "Methodology sections should be left out of AI reports"],
  "Methodology must let an expert assess and in principle repeat the work. Vague methodology is the most common weakness in early career reports.")
q(R, "Your lecturer marks an early-career report and lists its two biggest weaknesses in order.",
  "According to the course, what is the second most common weakness after vague methodology?",
  "Mixing results with interpretation", ["Too many references", "A long executive summary", "Using tables in results"],
  "The notes name vague methodology first and mixing results with discussion second.")
q(R, "A vendor submits an AI evaluation report to a hospital. It has no limitations section and says the system works perfectly in every case.",
  "How should a careful reader react?",
  "Become more suspicious of the report", ["Trust it more, since nothing went wrong", "Assume the limitations are in the appendix", "Ignore the missing section, since it is optional"],
  "Every report has limitations. A report with none should make a careful reader more suspicious, not more confident.")
q(R, "A report's recommendations section says: \"We should look into the fairness issue more.\"",
  "What is the main problem with this recommendation?",
  "It has no specific action, owner, or date", ["It is too specific", "It belongs in the results", "It should have a reference"],
  "Recommendations must say what action, who owns it, and by when. Vague ones force the reader to do your thinking.")
q(R, "The purpose of a report asked: \"Is the chatbot ready to handle customer queries at the Half Way Tree branch?\" The conclusion says: \"There are many factors, and in some ways it may be ready.\"",
  "What is wrong with this conclusion?",
  "It does not answer the purpose question directly", ["It is too short", "It repeats the scope", "It contains too many numbers"],
  "The conclusion must answer the exact question from the purpose, directly and without hedging. It can be qualified, but not vague.")
q(R, "In a draft report, the only explanation of why the model is unsafe for elderly patients appears in Appendix C.",
  "What should the writer do?",
  "Move that explanation into the main body", ["Leave it, since appendices hold extra detail", "Delete it to shorten the report", "Move it to the references"],
  "Nothing in an appendix should be required to understand the conclusions. If it is, it belongs in the main body.")
q(R, "An external auditor from a regulator receives a lending model report and wants to check whether its legal claims are well founded.",
  "Which section is the auditor most likely to check first?",
  "References", ["System overview", "Executive summary", "Appendix C glossary"],
  "References make legal and standards claims traceable, and auditors often check them first.")
q(R, "Your system overview section includes gradient boosting parameters and the full feature engineering code.",
  "Why is this a problem?",
  "Non-technical readers often read only this section", ["The overview should only list references", "Code belongs in the executive summary", "The overview should contain the results"],
  "The system overview should be plain language, because non-technical stakeholders often read only that section. Deep detail comes later.")
q(R, "A school attendance prediction model performs poorly for students from one parish. A reviewer wants to find the root cause.",
  "Which section should the reviewer check first for the root cause?",
  "Data description", ["Executive summary", "References", "Recommendations"],
  "AI reports need a data description because an AI system is only as trustworthy as its data. It is where careful readers look for root causes.")
q(R, "A manager asks why an AI report needs a separate bias and fairness section when the model is already 87 percent accurate.",
  "What is the best answer?",
  "An accurate model can still produce unfair outcomes for some groups", ["Fairness only matters when accuracy is low", "It replaces the limitations section", "It is only needed for government projects"],
  "The section exists because a model can be statistically accurate and still produce inequitable outcomes.")
q(R, "In the sample credit risk report, the model is 89 percent accurate for urban applicants and 85 percent for rural ones, but approves 72 percent of urban and 58 percent of rural applicants.",
  "Which statement matches the report's discussion?",
  "Accuracy is not the source of the gap; what the model links to risk is", ["The gap exists because the model is inaccurate for rural people", "There is no disparity, since accuracy is similar", "The gap proves the data was fabricated"],
  "The discussion stresses that the model is almost equally accurate for both groups. The disparity comes from what it learned to associate with risk.")
q(R, "A scholarship screening model does not use race, but it uses home postal district, which closely matches the ethnic makeup of some communities.",
  "What does the course call the postal district here?",
  "A proxy variable", ["A protected characteristic", "A hyperparameter", "A baseline"],
  "A proxy variable is not itself a protected characteristic but correlates strongly with one.")
q(R, "A fairness section reports: equal accuracy, 89 versus 85 percent; equal approval rate, 72 versus 58 percent.",
  "Based on the sample report, which fairness check was not satisfied?",
  "Equal approval rate", ["Equal accuracy", "Both were satisfied", "Neither could be measured"],
  "The 14 point approval gap failed. Accuracy was within acceptable tolerance.")
q(R, "A report lists \"equal opportunity\" as a fairness metric still to be tested.",
  "What does equal opportunity measure in the sample report?",
  "Approval rates among applicants who would have repaid", ["Overall accuracy for all applicants", "How many applicants were in each region", "Whether every applicant was approved"],
  "The sample defines equal opportunity as the approval rate among applicants who would have repaid.")
q(R, "In a methodology section, a student writes that hyperparameters were tuned on the test set because it gave higher scores.",
  "Why would the sample report's approach be preferred?",
  "The test set should be untouched until final evaluation", ["The test set should be used for training", "Tuning should happen after deployment", "The validation set should be deleted"],
  "In the sample, hyperparameters were tuned on the validation set only and the test set was not accessed until final evaluation, which keeps the result honest.")
q(R, "A start-up in Ocho Rios wants leadership to decide whether an AI tour guide app is worth funding before any development.",
  "Which type of engineering report is needed?",
  "Feasibility report", ["Incident report", "Progress report", "Audit report"],
  "A feasibility report answers whether we should build this, before a project is funded.")
q(R, "Every Friday, a team lead sends the director an update on how the student records migration is going.",
  "What type of report is this?",
  "Progress or status report", ["Feasibility report", "Design report", "Research report"],
  "Progress or status reports cover how an ongoing project is going, usually weekly or monthly.")
q(R, "A bank's mobile app went down for two hours after a release. Management wants to know what went wrong and why.",
  "Which type of report should the engineer write?",
  "Incident report", ["Feasibility report", "Design report", "Research report"],
  "An incident report explains what went wrong and why, after an outage, bug, or safety issue.")
q(R, "A new speech-to-text model must be approved before release to a call centre. Someone must show whether it performs as expected.",
  "Which report type fits?",
  "Test or evaluation report", ["Incident report", "Progress report", "Design report"],
  "A test or evaluation report checks whether a system performs as expected before release.")
q(R, "A regulator asks a Kingston lender to show whether its AI system meets a required fairness standard.",
  "Which report type is this?",
  "Inspection or audit report", ["Feasibility report", "Progress report", "Design report"],
  "Inspection or audit reports check whether a system meets a required standard, including bias audits.")
q(R, "Before coding starts on a new parcel tracking system, the team documents what it will build and how.",
  "Which report type is this?",
  "Design report", ["Incident report", "Audit report", "Progress report"],
  "A design report covers what we are building and how, before development starts.")
q(R, "A team compares three model architectures for Jamaican Patois speech recognition and writes up what it learned.",
  "Which type of report is this?",
  "Research report", ["Incident report", "Design report", "Status report"],
  "A research report covers what was learned from an investigation, such as comparing architectures.")
q(R, "A university wants a one page standardised summary of a grading assistant model's purpose, training data, and limitations.",
  "Which AI-specific report fits this description?",
  "Model card", ["Incident report", "Feasibility report", "Progress report"],
  "A model card is a condensed, standardised report on a model's purpose, training data, and limitations.")
q(R, "Before training a crop yield model, an engineer checks whether the farm data feeding it is complete, accurate, and fit for purpose.",
  "Which AI-specific report would document this?",
  "Data quality report", ["Model card", "Incident report", "Design report"],
  "A data quality report checks whether the data is complete, accurate, and fit for purpose.")
q(R, "An incident report for a chatbot outage gives what happened, the impact, the root cause, and the resolution.",
  "What important element is still missing?",
  "Next steps with an owner and a target date", ["The author's opinion of the team", "A full literature review", "The company's marketing plan"],
  "The sample incident report ends with next steps, an owner, and a target date, so the problem is less likely to happen again.")
q(R, "A customer service chatbot returned errors for 93 minutes. A scheduled pipeline update failed silently and left the knowledge base pointing to an empty index.",
  "In the incident report, what is the failed pipeline update?",
  "The root cause", ["The impact", "The resolution", "The next step"],
  "The root cause explains why the failure happened. Rolling back the pipeline was the resolution.")
q(R, "Months after a loan model was deployed, a complaint reaches the board. The engineer's report shows what was known, when, and what she recommended at the time.",
  "Which benefit of engineering reports does this show?",
  "Reports protect you", ["Reports make code run faster", "Reports replace testing", "Reports remove the need for meetings"],
  "A good report protects you by showing what you knew, when you knew it, and what you recommended.")
q(R, "Kerry-Ann is leaving her job next month. The engineer taking over her school timetable optimiser asks how it was built and why it makes its decisions.",
  "Which benefit of reports matters most here?",
  "They transfer knowledge to new team members", ["They support budget approvals", "They make the model more accurate", "They remove the need for documentation"],
  "Reports transfer knowledge so a new team member can understand a system's history without tracking down everyone.")
q(R, "Kemoy's report results section says the new model performed much better and users were happier.",
  "What does the report checklist say he should do?",
  "Show the results with real numbers or data", ["Remove the results section", "Move results into the references", "Keep the wording general for readability"],
  "The checklist asks whether results are shown with real numbers or data, not just described in words.")
q(R, "A help guide for a school portal says: \"The password should be reset by the user before the deadline is reached.\"",
  "Which rewrite follows the technical writing guidance?",
  "Reset your password before the deadline.", ["The deadline should be reached after password resetting.", "Resetting of passwords is to be done by users.", "It is recommended that password resetting occur."],
  "Active voice is shorter and makes clear who acts. The other options keep the passive or wordy structure.")
q(R, "An internal guide says: \"In the event that the aforementioned error should occur, it is recommended that the user proceed to restart the application.\"",
  "What is the best rewrite?",
  "If this error appears, restart the application.", ["Should the error arise, restarting is advised.", "Restart, if needed, at your discretion.", "The aforementioned error requires restarting."],
  "Plain, direct language uses the simplest words that keep the exact meaning.")
q(R, "Router reset instructions for a call centre are written as one paragraph: unplug the cable, wait about ten seconds, plug it back in, and check that the lights blink.",
  "How should these instructions be presented?",
  "As numbered steps", ["As a longer paragraph", "As a table of references", "As a single bold sentence"],
  "Sequential actions should be numbered steps, so a reader can track where they are even if interrupted.")
q(R, "A user manual for a ministry's case system mentions \"the RBAC module\" in the first paragraph without explanation.",
  "What should the writer do?",
  "Spell out the acronym on first use", ["Avoid the term everywhere", "Explain it only in the appendix", "Use a different acronym later"],
  "Define every acronym and technical term on first use, then use the short form afterwards.")
q(R, "Section 2 of a guide refers to a \"user account\", Section 4 to a \"profile\", and Section 6 to a \"member login\", all meaning the same thing.",
  "What problem will this cause?",
  "Readers may think these are three different things", ["Readers will enjoy the variety", "The guide will be more concise", "Nothing, since the meaning is obvious"],
  "Readers assume different words mean different things, so use consistent terminology.")
q(R, "A maintenance guide says the server should be restarted \"as needed\" and patches applied \"soon\".",
  "How should these phrases be improved?",
  "Replace them with specific times or conditions", ["Make them more friendly", "Add more adjectives", "Move them to the appendix"],
  "Vague words like soon and as needed mean different things to different readers, so use specific, measurable language.")
q(R, "A staff manual still describes a \"Sync Now\" button that was removed from the app eight months ago.",
  "Why is this a serious problem?",
  "Outdated documents mislead readers and damage trust", ["Readers will simply skip that page", "It is fine as long as the rest is correct", "Old documentation is always better than none"],
  "Outdated documentation can be worse than none because it actively misleads. Every document needs an owner to keep it current.")
q(R, "Before publishing setup instructions for a lab's new GPU server, the writer asks a first-year student to follow them exactly. The student gets stuck at step 5.",
  "What does this tell the writer?",
  "Step 5 needs to be clearer", ["The student made an error", "The test was not useful", "The writer should add more jargon"],
  "Wherever an unfamiliar tester hesitates marks a spot that needs to be clearer, not a fault in the reader.")
q(R, "A new mobile banking feature has changed after a documentation guide was published.",
  "According to the technical writing process, which step should the writer return to?",
  "Research", ["Publish", "Revise", "Plan"],
  "The process loops back to research when the product or process changes, so the facts can be checked again.")
q(R, "Shawna is writing the first version of a procedure. She keeps stopping to polish the wording of every sentence and has only finished one page in two days.",
  "What does the course advise for the draft step?",
  "Get the content down completely, then polish later", ["Perfect each sentence before moving on", "Skip drafting and go straight to publishing", "Write only the headings"],
  "During drafting, focus on getting content down completely and in order. Polishing wording comes in the revise step.")
q(R, "A team writes a guide without first deciding who the readers are. Beginners find it confusing and experts find it slow.",
  "Which step of the writing process was skipped?",
  "Plan", ["Research", "Review and test", "Publish and maintain"],
  "Planning means deciding who will read the document and what they need to do. Skipping it is the biggest cause of confusing writing.")
q(R, "A data backup procedure mentions, in the middle of its fourth paragraph, that running step 3 on the live server deletes all records.",
  "How should this warning be handled?",
  "Put it on its own line or in a callout", ["Keep it in the paragraph for flow", "Move it to the end", "Remove it to avoid alarming readers"],
  "Important warnings need their own line, heading, or callout box. A detail buried in a long paragraph is easy to miss.")
q(R, "A guide says: \"Open settings, then find the privacy tab, change the visibility, and remember to save before closing.\"",
  "What technical writing rule does this break?",
  "One instruction per sentence", ["Use the passive voice", "Define every acronym", "Use subjective language"],
  "Combining several actions in one sentence increases the chance a reader misses one, so split them into numbered steps.")
q(R, "A new engineer fills a user guide with phrases like \"leveraging synergistic paradigms\" to sound impressive.",
  "What does the technical writing handout say about this?",
  "Write to inform, not to impress", ["Impressive language builds trust", "Long words improve accuracy", "Users prefer complex wording"],
  "Technical writing is not the place to show off vocabulary. Choose the simpler option when it says the same thing.")
q(R, "A team argues that writing standard operating procedures for its server room is a waste of time.",
  "Which advantage of technical writing best answers this?",
  "It creates a record that does not depend on one person's memory", ["It always takes less time than training", "It never needs updating", "It removes the need for subject knowledge"],
  "Documented procedures create a consistent record, support onboarding, and reduce errors. They do need updates and take time.")
q(R, "While writing a guide, Garfield is not sure whether the backup runs at midnight or at 2 a.m., so he writes midnight because it sounds right.",
  "What should he have done in the research step?",
  "Verify the fact with a subject matter expert", ["Leave the guess, since it is close enough", "Remove all times from the guide", "Ask readers to work it out"],
  "Research means verifying facts with a subject matter expert. A confident sentence built on a wrong fact is more dangerous than an honest gap.")
q(R, "The fraud report executive summary states recall rose from 78 to 84 percent, false positives fell, and recommends deployment with monitoring of the 18 to 24 age group.",
  "Why does the course call this a strong executive summary?",
  "A manager could approve or reject from it alone", ["It contains the full data tables", "It avoids giving a recommendation", "It lists every method used"],
  "The executive summary alone gives a busy manager everything needed to approve or reject the recommendation.")
q(R, "The fraud report says accuracy for 18 to 24 year olds improved but still lags, probably because younger customers have shorter transaction histories.",
  "Which section of the report contains this explanation?",
  "Discussion", ["Results", "Methodology", "Purpose"],
  "Explaining why a gap exists is interpretation, so it belongs in the discussion. The results only show the numbers.")
q(R, "A team leaving for vacation asks whether its 25 page report is ready to send to the steering committee.",
  "Which checklist question is the best final test?",
  "Would we be comfortable if it were read aloud in a meeting we weren't in?", ["Does it use the most technical vocabulary possible?", "Is it longer than last quarter's report?", "Did we leave out limitations so it looks strong?"],
  "The report checklist ends with whether you would be comfortable having it read aloud in a meeting you were not in.")
q(R, "A tech lead asks a student which recommendation from the sample credit report keeps humans in control during the pilot.",
  "Which recommendation is it?",
  "Human loan officer review for every Decline recommendation", ["Full deployment across all regions", "Remove the fairness re-audit", "Stop retraining the model"],
  "Recommendation five keeps mandatory human review of all Decline recommendations during the pilot.")

# ---------------- PRESENTATIONS (32) ----------------
P = "presentations"
q(P, "Rohan has been asked to present a new chatbot to the operations team next week and immediately starts making slides.",
  "What should he do before preparing a single slide?",
  "Decide who is listening and what they should do by the end", ["Choose a slide template and colours", "Write the full script word for word", "Gather every metric available"],
  "Step one is to know your audience and purpose, for example by finishing the sentence, by the end of this talk this audience should decide something.")
q(P, "The same fraud model results must be presented to a data science team on Monday and to the bank's chief executive on Tuesday.",
  "What should change for the chief executive?",
  "Focus on cost savings, risk, and return on investment", ["Add more detail on precision and recall", "Use exactly the same slides", "Explain the training architecture in depth"],
  "The facts are the same, but the chief executive cares about cost, risk, and return on investment. Using one version for all audiences is the most common mistake.")
q(P, "A team's 10 minute talk about a crop monitoring app has five sections, each given equal weight, and no clear takeaway.",
  "What does the course say about this talk?",
  "A talk with five equal points has no message", ["It is well balanced and ideal", "It needs more sections", "It should drop the conclusion"],
  "A presentation with five equally weighted points has no message. Choose one core message the rest supports.")
q(P, "Mikhail built 20 slides of facts about his parking app and is now trying to work out what his main point is.",
  "What did he do in the wrong order?",
  "He should have written his core message before the slides", ["He should have rehearsed before writing slides", "He should have written the questions first", "He should have chosen fonts first"],
  "Write the core message before the slides. Otherwise you end up with a list of facts instead of a message.")
q(P, "A presenter at a Kingston tech meetup wants to grab attention in the first 30 seconds of her talk about a fraud model.",
  "Which opening best matches the course's hook advice?",
  "Our current fraud system misses 22 percent of fraud cases.", ["Good morning, my name is Lisa and I work in data.", "Today I'll walk you through 18 slides.", "Let me start with the history of machine learning since 1950."],
  "The hook grabs attention and states why the topic matters within 30 seconds. The others delay the point.")
q(P, "In a presentation about a new pharmacy stock predictor, the context section is running to six slides of company history.",
  "What does the course recommend for context?",
  "Give only the minimum background the audience needs", ["Include as much history as possible", "Skip context altogether", "Put context after the call to action"],
  "Context should be the minimum background the audience needs, no more.")
q(P, "After showing results to the finance department, a speaker explains what the new model would mean for their budgets and workload.",
  "Which part of the presentation structure is this?",
  "Implications", ["Hook", "Context", "Core content"],
  "Implications explain what the findings mean for this audience specifically.")
q(P, "A pitch to hospital management ends with: \"Thank you, that's all I have.\"",
  "What would be a better close according to the course?",
  "I'm asking for approval to run a 90 day pilot.", ["Any questions? No? Great, bye.", "Sorry for running over time.", "I hope that was not too boring."],
  "The close is a call to action stating what you want the audience to think or do next.")
q(P, "Tamara struggles to organise her talk and keeps rewriting her opening.",
  "What practical tip from the course should she try?",
  "Write the closing line before the opening line", ["Write the opening line ten times", "Start with the questions slide", "Leave the ending to improvise"],
  "Knowing exactly where you are headed makes every earlier section easier to build.")
q(P, "A slide titled \"Model Results\" holds 12 lines of text, and the presenter reads every line aloud.",
  "Why is this a problem?",
  "The audience reads or listens, rarely both, so the text competes with the speaker", ["The slide needs a darker background", "Twelve lines is too short", "Reading aloud makes the talk more accurate"],
  "A wall of text read aloud competes with your spoken words instead of supporting them.")
q(P, "A slide lists four bullet points: precision 0.83, recall 0.79, F1 0.81, accuracy 0.87. The audience is the bank's marketing team.",
  "What is the best improvement?",
  "Chart the one or two metrics that matter to them", ["Add five more metrics", "Read each number twice", "Increase the font of all four bullets"],
  "Show a simple chart of the one or two metrics that matter to this audience and say the rest aloud.")
q(P, "Before a pitch, a student goes through each slide asking whether it would still add anything if he removed the text and talked over a blank screen.",
  "What is he checking?",
  "Whether the slide supports the talk", ["Whether the slide colours match", "Whether he spelled names right", "Whether the slide count is even"],
  "The blank screen test asks whether a slide adds anything beyond the speaker's words.")
q(P, "A software engineer must explain a neural network to the board of a credit union in one sentence.",
  "Which sentence fits the one-line outcome level?",
  "It learns from examples instead of being told exact rules.", ["It is a multi-layer architecture trained by backpropagation.", "It minimises cross-entropy loss over many epochs.", "It uses weighted sums and activation functions."],
  "The one line outcome level states the result in everyday words. The others are the technical peer level.")
q(P, "Kayla wants to know whether her explanation of model confidence is simple enough for parents at a school meeting.",
  "Which quick test does the course suggest?",
  "Could a smart twelve-year-old follow it?", ["Does it use at least three technical terms?", "Is it longer than one minute?", "Would a data scientist approve it?"],
  "If a smart twelve-year-old could not follow it, simplify it further for a non-technical audience.")
q(P, "Group 19 is planning the SmartBudget JA pitch and has seven minutes to cover four audiences plus an introduction and a close.",
  "Roughly how long does each audience pitch get?",
  "About 75 seconds", ["About 3 minutes", "About 30 seconds", "About 2 minutes"],
  "The guidelines give each audience about 75 seconds, so pick the one or two points that matter most.")
q(P, "A group has 22 slides for a seven minute pitch and plans to delete half of them.",
  "What do the pitch guidelines say to do?",
  "Move extras after the closing slide as backup slides", ["Delete them, since only presented slides count", "Speed up to cover all of them", "Ask for extra time"],
  "Do not delete extra slides. Move them after the closing slide as backups, since the full deck is still marked.")
q(P, "In a group of six, two members want to present the whole SmartBudget JA pitch while the rest stay silent.",
  "What do the guidelines require?",
  "At least four members speak, one per audience", ["Only one member may speak", "All six must speak equally", "The two members are fine"],
  "At least four members must speak, one per audience.")
q(P, "Jodi did not present any slides in her group's pitch, so she did not study the developer section.",
  "Why is this risky?",
  "The trainer may question non-presenters about any slide", ["Non-presenters automatically get full marks", "Only presenters are questioned", "The developer slide is not marked"],
  "The trainer questions members who did not present about any slide, so everyone must be able to explain the whole deck.")
q(P, "On the morning of the pitch, Andre finds his laptop has no headset and his speakers echo badly on Zoom.",
  "What should he do according to the guidelines?",
  "Join the Zoom meeting on his phone for audio", ["Ask for an extension", "Type his part in the chat", "Skip his section"],
  "If the computer has no headset, also log in on a mobile phone for audio. Lack of audio equipment is not an accepted excuse.")
q(P, "A group rehearsed its pitch once without a timer and felt it was fine.",
  "What do the guidelines say about rehearsal?",
  "Rehearse with a timer at least twice", ["One untimed run is enough", "Rehearsal is optional for group pitches", "Only the first speaker needs to rehearse"],
  "The guidelines say to rehearse with a timer at least twice, since the seven minutes are strictly kept.")
q(P, "In the SmartBudget JA pitch, one member is presenting to the software developer audience.",
  "Which point would suit that audience best?",
  "How the app handles data and where the AI may fail", ["How students can save lunch money", "How teachers can use it in class", "How easy it is for anyone to download"],
  "Each audience gets the points that matter most to it. A developer cares about data handling and technical limits.")
q(P, "A group member is pitching SmartBudget JA to an everyday user in Mandeville.",
  "Which approach fits that audience?",
  "Plain words on one or two everyday benefits and a real limit", ["Details of the model architecture", "A list of all ten features", "Technical terms to sound expert"],
  "Pick the one or two points that matter most to that person, in a suitable tone, and show real benefits and limits.")
q(P, "A group thinks SmartBudget JA's offline mode is weak and wants to hide that from every audience to win marks.",
  "What do the guidelines require?",
  "Show real benefits and real limits for every audience", ["Hide weaknesses to make the pitch stronger", "Mention limits only to the developer", "Leave limits for the backup slides"],
  "The guidelines say to tell the truth about the app and show real benefits and real limits for every audience.")
q(P, "A group is planning the last minute of its SmartBudget JA pitch.",
  "What should the final minute contain?",
  "The group's responsible AI verdict and close", ["A new pitch to a fifth audience", "Questions from the trainer", "The workbook and rough draft"],
  "The running order puts the responsible AI verdict and close from six to seven minutes.")
q(P, "A student wants to show the group's workbook and rough draft during the seven minute pitch.",
  "What do the guidelines say about these documents?",
  "They are not presented; they are used for marking", ["They must be presented first", "They replace the PowerPoint", "They are shown during questions"],
  "Only the PowerPoint is presented. The workbook and rough draft are used for marking.")
q(P, "A group is planning the first minute of the SmartBudget JA pitch.",
  "What should the opening minute cover?",
  "What SmartBudget JA is, with its main benefits and limits", ["The pitch to the teacher", "The responsible AI verdict", "The group's question session"],
  "The first minute covers what SmartBudget JA is and its main benefits and limits, on the cover and one or two slides.")
q(P, "A student is pitching SmartBudget JA to a teacher.",
  "Which point is most likely to matter to the teacher?",
  "How it can support money lessons in class", ["How the API handles requests", "How to save for a new phone", "How cheap the cloud hosting is"],
  "Each audience should get the points that matter to that person. A teacher cares about classroom use.")
q(P, "Danielle presents to the Ministry's digital team. She explains how she built the model for five minutes but rushes through why the results matter in 20 seconds.",
  "Which common mistake has she made?",
  "Rushing why the result matters", ["Making too much eye contact", "Using too few technical terms", "Pausing after key points"],
  "A common mistake is rushing the explanation of why a result matters because the how felt more interesting.")
q(P, "A junior engineer's presentation for the sales team uses terms like \"embeddings\" and \"overfitting\" without explanation.",
  "Which common mistake is this?",
  "Assuming the audience shares your vocabulary", ["Too much eye contact", "Pausing after key points", "Following up within 24 hours"],
  "Assuming the audience shares your technical vocabulary is the first common mistake listed.")
q(P, "A manager asks Leon what makes a presentation different from a regular conversation.",
  "Which answer matches the course definition?",
  "A planned spoken delivery, usually with visuals, for a specific audience", ["Any unplanned chat between colleagues", "A written report sent by email", "A recording with no audience"],
  "A presentation is a planned, structured spoken delivery to inform, persuade, or update a specific audience.")
q(P, "For his most technical slide, Nathan writes out exactly what he will say. When he reads it aloud, he stumbles on one sentence.",
  "What should he do?",
  "Rewrite that sentence in simpler words", ["Read it faster next time", "Delete the whole slide", "Add more detail to it"],
  "If you stumble or pause to find a simpler word, that is the sentence to rewrite.")
q(P, "A presentation on a weather alert system for the Office of Disaster Preparedness puts one large number on a slide: \"Warnings now arrive 40 minutes earlier.\"",
  "Why is this effective?",
  "One key number can do more than a paragraph", ["It avoids saying anything", "It replaces the need to speak", "Single numbers are always misleading"],
  "A chart, a single key number, or a simple diagram usually does more work than a paragraph of text.")

# ---------------- ORAL (28) ----------------
O = "oral"
q(O, "An AI engineer who writes excellent reports is nervous about a live design review where she cannot edit what she says.",
  "Which difference between oral and written communication explains her worry?",
  "Spoken communication gives no time to edit", ["Written reports are never read", "Oral talks avoid tough questions", "Spoken words carry less meaning"],
  "Written communication gives you time to edit, but oral communication does not, so you are judged in real time.")
q(O, "A report quietly skipped over a model's weak performance on night-time images. In the live briefing, a director asks about it within two minutes.",
  "What does this illustrate?",
  "Live questions expose gaps immediately", ["Reports are always more honest", "Directors dislike AI projects", "Briefings should be avoided"],
  "A written report can gloss over a weak point, but a live audience will ask about it.")
q(O, "The night before his pitch, Kirk silently reads through his slides three times and decides he has rehearsed.",
  "What is wrong with this rehearsal?",
  "It tests reading, not speaking", ["He read too many times", "He should have changed the slides", "Silent reading is the best rehearsal"],
  "Reading slides silently tests whether you can read, not whether you can speak. Rehearse out loud.")
q(O, "Brianna rehearsed out loud alone. She wants one more step before presenting to the school board.",
  "What does the course recommend?",
  "Rehearse in front of someone who will say what confused them", ["Memorise the slides word for word", "Add more slides", "Skip rehearsal to stay fresh"],
  "Rehearse at least once fully out loud and once in front of someone who can honestly say which part confused them.")
q(O, "During timed practice, Ravi's explanation of the training method takes four minutes of a ten minute slot.",
  "What should he do?",
  "Simplify the section", ["Talk faster", "Drop the conclusion", "Ask for more time"],
  "If the technical section runs long, simplify it further rather than speeding through.")
q(O, "When nervous, Shamar speaks very fast, especially when he reaches the key finding of his talk.",
  "What delivery advice applies?",
  "Slow down deliberately at the key sentence", ["Speed up to finish sooner", "Skip the key finding", "Read the key finding from the slide"],
  "Nervous speakers speed up, so deliberately slow down, especially at your most important sentence.")
q(O, "After stating that the new triage model cut waiting time by half, Dr Brown stops talking for two seconds before moving on. A student thinks she forgot her lines.",
  "How does the course view this pause?",
  "It gives the point weight and time to sink in", ["It is a delivery failure", "It should be filled with um", "It shows she is unprepared"],
  "A short pause after a key point gives it weight. Silence is a tool, not a failure.")
q(O, "Throughout his talk, Craig looks at the projector screen and the back wall of the room.",
  "What should he do instead?",
  "Make eye contact with individual people", ["Look only at his notes", "Stare at one person the whole time", "Close his eyes to concentrate"],
  "Eye contact with individuals makes a talk feel like communication rather than recitation.")
q(O, "Jada's model doubled detection rates, but she announces it in the same flat voice she uses for the agenda. The room barely reacts.",
  "Which delivery element should she work on?",
  "Varying her tone of voice", ["Adding more slides", "Talking faster", "Standing more rigidly"],
  "A flat, uniform delivery makes even exciting results sound routine, so vary your tone.")
q(O, "Kevin must tell a client that the chatbot performs poorly in Jamaican Creole. He is tempted to mention it quickly and quietly near the end.",
  "What does the course advise?",
  "Slow down and state it plainly, with the plan to address it", ["Mumble past it to avoid concern", "Leave it out of the talk", "Mention it only if asked"],
  "Slowing down and stating a limitation plainly is more credible than mumbling past it, and it shows accountability.")
q(O, "After feedback, Tia wants to fix her pace, filler words, eye contact, posture, and pauses all in her next presentation.",
  "What does the course recommend?",
  "Focus on one habit per presentation", ["Fix all five at once", "Ignore the feedback", "Fix them only in writing"],
  "Pick one delivery habit per presentation. Trying to fix everything at once usually fixes nothing.")
q(O, "During a technical review, the panel stops Marcus several times with questions. He feels the questions are disrupting his talk.",
  "How should he view the questions?",
  "As often the real point of a technical review", ["As interruptions to be stopped", "As personal attacks", "As a sign the talk failed"],
  "Questions are not an interruption. In technical reviews they are often the real point.")
q(O, "A council member asks: \"How do you know your parking enforcement model isn't biased against certain communities?\"",
  "Which answer is strongest?",
  "We tested each area, found a gap in two, and we're monitoring them.", ["It just follows the data, so it is objective.", "AI cannot be biased.", "That question is outside the scope of my talk."],
  "A strong answer describes the subgroup testing, what was found, and what is being monitored. Claiming data is objective is the course's weak answer.")
q(O, "A board member asks about the energy cost of running the model, and Dane does not know the figure.",
  "What is the best response?",
  "I don't know, but I'll check and get back to you today.", ["Guess a figure that sounds reasonable.", "Say it is not important.", "Change the subject to accuracy."],
  "Bluffing damages credibility far more than an honest, I don't know, but here's how I'd find out.")
q(O, "Two days before a project review, Simone lists the three hardest questions the panel might ask, including the one she least wants.",
  "Why is this a good practice?",
  "So she can prepare genuine answers to tough questions", ["So she can avoid those topics", "So she can ask the panel not to raise them", "So she can add them to the slides as text"],
  "Preparing genuine answers to the three toughest questions, including unwelcome ones, is a step in handling questions.")
q(O, "A manager asks Leroy about the model's weakness with low-light images. Leroy responds defensively and argues with the manager.",
  "What common mistake is Leroy making?",
  "Treating limitation questions as attacks", ["Answering too briefly", "Making too much eye contact", "Following up too quickly"],
  "Questions about limitations are legitimate and expected, not attacks.")
q(O, "After a project meeting at the Kingston office, the team agrees to pilot a fraud model in one branch. Nobody writes anything down.",
  "What should the presenter do next?",
  "Send a written follow-up within 24 hours", ["Wait for someone else to remember", "Present the same talk again next week", "Do nothing, since the decision was made aloud"],
  "Send a follow-up within 24 hours confirming what was decided, what is still open, and what happens next.")
q(O, "A week after a verbal agreement on a delivery date, two managers remember different dates.",
  "What would have prevented this?",
  "A written follow-up summary after the meeting", ["A longer meeting", "More slides", "Speaking more loudly"],
  "People misremember spoken conversations within days. A written follow-up turns them into a documented record.")
q(O, "In a meeting about requirements for a parish council app, a client explains a problem while the developer is already typing his answer.",
  "What should the developer do to listen actively?",
  "Give full attention, then paraphrase before replying", ["Keep typing to save time", "Interrupt with his solution", "Wait silently and change the topic"],
  "Active listening means full attention, no rehearsing your reply, and confirming what you heard.")
q(O, "A nurse asks an AI engineer what it means that the triage model is \"85 percent confident\".",
  "Which explanation is best for her?",
  "In similar cases it was right about 85 times out of 100.", ["It's a softmax probability from the output layer.", "It means the model is guaranteed correct.", "It depends on the cross-entropy loss."],
  "The curious non-expert level uses everyday words without jargon. The softmax and loss answers are for technical peers, and guaranteed is false.")
q(O, "At the end of a short briefing, a team lead asks: \"Any questions?\" Nobody answers, and later the team does the work wrongly.",
  "Which check would have worked better?",
  "Asking what each person sees as their next step", ["Asking the same question louder", "Ending the meeting sooner", "Sending the slides with no message"],
  "An open feedback check, such as asking for their understanding of the next step, shows whether the message landed.")
q(O, "Courtney says she does not need to rehearse her pitch because the content is all in her head already.",
  "How does the course describe this attitude?",
  "A common mistake", ["The best way to stay natural", "Only fine for group pitches", "Recommended for experts"],
  "Skipping rehearsal because the content is all in your head is one of the common mistakes listed.")
q(O, "Two engineers present the same model limits to a client. One reads confidently from a script. The other speaks calmly in her own words and admits a weakness without panic.",
  "Who is likely to earn more lasting trust?",
  "The engineer who speaks calmly and admits the weakness", ["The engineer who reads confidently from a script", "Both equally, since the content is the same", "Neither, since clients only read reports"],
  "Trust is built in real time. Calmly explaining limitations without over promising earns more credibility than sounding confident from a script.")
q(O, "A panel member asks Dahlia a hard question about her model's failures. She rushes into a long, anxious answer.",
  "What would the course suggest instead?",
  "A brief, thoughtful pause, then a calm answer", ["Answering even faster", "Refusing to answer", "Changing the subject"],
  "A thoughtful pause before a hard question reads very differently from an anxious, rushed response.")
q(O, "Leadership is deciding today whether to fund a new AI service desk. The report was sent last week, but the decision will be made in the meeting.",
  "Why does Omar's spoken delivery in the meeting matter so much?",
  "Decisions often happen in the room", ["Reports are never read by leadership", "Spoken words are recorded by law", "The meeting replaces the report"],
  "Leadership decisions often happen in the room, so how convincingly you speak can decide the outcome.")
q(O, "During a Zoom presentation, Jason stands rigidly without moving his hands, while Ashley paces constantly across the room.",
  "What body language does the course recommend?",
  "Still enough to look composed, but not rigid", ["Rigid and motionless throughout", "Constant movement to show energy", "Seated with arms crossed"],
  "Stand still enough to look composed, but not so rigid that you look uncomfortable.")
q(O, "A manager wants to know which engineer to send to an unpredictable meeting with a regulator.",
  "According to the course, who is most often trusted with high-stakes situations?",
  "The one who answers any question clearly, honestly, and calmly", ["The one with the most complex model", "The one who talks the longest", "The one who avoids questions"],
  "The engineers trusted with high-stakes work are often those who answer clearly, honestly, and calmly, not the most technically brilliant.")
q(O, "Natalie's model was correct, but in the meeting she kept stopping, looking down, and saying \"I think, maybe\". The project was not approved.",
  "What does this show about oral communication?",
  "Delivery shapes how your message is received", ["Only the data matters in meetings", "Approval depends only on the written report", "Hesitation always shows honesty"],
  "In oral communication, tone, pacing, and body language carry meaning that text alone cannot.")

# ---------------- BUILD ----------------
exec(open('patch.py').read())
_used=set()
for k,t in enumerate(Q):
    if t[3] in PATCH:
        _used.add(t[3]); Q[k]=(t[0],t[1],t[2],t[3],PATCH[t[3]],t[5])
print('unmatched patches', [p for p in PATCH if p not in _used])
DROP = ["What does the course advise about when to write the executive summary?",
 "According to the course, what is the second most common weakness after vague methodology?",
 "Before coding starts on a new parcel tracking system",
 "Which AI-specific report would document this?",
 "What does the technical writing handout say about this?",
 "Which advantage of technical writing best answers this?",
 "Which checklist question is the best final test?"]
Q[:] = [t for t in Q if not any(d in t[1] or d in t[2] for d in DROP)]
counts = {}
for t in Q:
    counts[t[0]] = counts.get(t[0], 0) + 1
print("counts", counts, "total", len(Q))
assert len(Q) == 160, len(Q)

rng = random.Random(1004)
positions = [0]*40 + [1]*40 + [2]*40 + [3]*40
rng.shuffle(positions)
out = []
longest = 0
for i, (topic, scen, ques, correct, wrongs, expl) in enumerate(Q):
    assert len(wrongs) == 3
    w = list(wrongs)
    rng.shuffle(w)
    pos = positions[i]
    opts = w[:pos] + [correct] + w[pos:]
    assert len(set(opts)) == 4
    if len(correct) > max(len(x) for x in wrongs):
        longest += 1
    out.append({"id": f"cm-{i+1:03d}", "topic": topic, "scenario": scen, "question": ques,
                "options": opts, "answer": pos, "explanation": expl})
print("correct is strictly longest:", longest, "of 160")
bank = {"id": "communication", "name": "Communications for Engineers", "examDate": "2026-12-07",
        "examTime": "9:00 AM – 12:00 PM", "topics": TOPICS, "questions": out}
with open("/home/kopi/projects/amber-exam-prep/app/assets/banks/communication.json", "w") as f:
    json.dump(bank, f, ensure_ascii=False, indent=1)
