# Relations and functions questions: (scenario, question, correct, [d1,d2,d3], explanation, verify)
from math import comb, perm, factorial
def refl(A,R): return all((a,a) in R for a in A)
def sym(R): return all((b,a) in R for a,b in R)
def trans(R): return all((a,d) in R for a,b in R for c,d in R if b==c)
Q=[]
def q(s,qq,c,d,e,v=None): Q.append(("relfun",s,qq,c,d,e,v))

q("At UTech, the timetable office has a set A of 3 students and a set B of 4 elective courses. They want to list every possible student-course pairing before deciding who takes what.",
 "How many ordered pairs are in the Cartesian product A x B?","12",["7","64","81"],
 "The Cartesian product pairs every element of A with every element of B, so it has 3 times 4 = 12 ordered pairs.",
 lambda: 3*4)
q("A data clerk at a Montego Bay hotel has a set A of 2 guests and a set B of 3 rooms. Any subset of A x B counts as a possible relation between guests and rooms.",
 "How many different relations from A to B are possible?","64",["6","8","9"],
 "A x B has 2 times 3 = 6 pairs, and a relation is any subset of those pairs, so there are 2 to the power 6 = 64 relations.",
 lambda: 2**6)
q("In a Discrete Mathematics tutorial at UWI Mona, the lecturer asks the class to give the formal definition of a relation from set A to set B.",
 "Which statement is the correct definition?","Any subset of the Cartesian product A x B",
 ["A rule that sends every element of A to exactly one element of B","The union of set A and set B","The set of elements common to A and B"],
 "A relation R from A to B is any subset of A x B. The rule with exactly one output per input describes a function, which is a special kind of relation.")
q("A maths club in Spanish Town uses A = {1, 2, 3, 4} and B = {2, 4, 6}. They define the relation 'b is twice a', where a is from A and b is from B.",
 "How many ordered pairs are in this relation?","3",["4","12","2"],
 "The pairs are (1, 2), (2, 4) and (3, 6). The value 4 would need 8, which is not in B, so there are 3 pairs.",
 lambda: len([(a,b) for a in [1,2,3,4] for b in [2,4,6] if b==2*a]))
q("A JUTC planner records the pair (Route 75, Half Way Tree) to mean that Route 75 ends at Half Way Tree. A new intern writes (Half Way Tree, Route 75) instead.",
 "Why does the order inside the pair matter?","The first and second positions have different meanings, so (a, b) and (b, a) are different in general",
 ["Order never matters in a relation because relations are sets","The two pairs are equal because they contain the same items","Ordered pairs only matter when both items are numbers"],
 "An ordered pair gives the direction of the relationship. Swapping the positions changes the meaning, so (a, b) is not equal to (b, a) in general.")
q("At a Kingston college, student S1 studies AI and ML, student S2 studies AI, and student S3 studies DBMS. The registry stores this as a relation from students to courses.",
 "Which set correctly represents the relation?","{(S1, AI), (S1, ML), (S2, AI), (S3, DBMS)}",
 ["{(AI, S1), (ML, S1), (AI, S2), (DBMS, S3)}","{(S1, AI), (S2, ML), (S3, DBMS)}","{S1, S2, S3, AI, ML, DBMS}"],
 "Each ordered pair is (student, course), and S1 appears twice because S1 studies two courses.")
q("Using the same registry relation {(S1, AI), (S1, ML), (S2, AI), (S3, DBMS)}, a programmer wants to store it as a Python dictionary from student to course.",
 "Is this relation a function from students to courses?","No, because S1 is paired with two different courses",
 ["Yes, because every student appears in the relation","No, because AI is paired with two students","Yes, because there are only three students"],
 "A function needs exactly one output for each input. S1 maps to both AI and ML, so this is a relation but not a function. Two students sharing AI is allowed.")
q("A network admin at Digicel models links between three servers A = {1, 2, 3} with the relation R = {(1, 1), (1, 2), (2, 3), (3, 3)} and stores it as a relation matrix, rows in order 1, 2, 3.",
 "What is the row for server 2?","0 0 1",["0 1 0","1 1 0","0 1 1"],
 "Row 2 records pairs starting with 2. Only (2, 3) is present, so the row is 0, 0, 1.",
 lambda: " ".join(str(int((2,j) in {(1,1),(1,2),(2,3),(3,3)})) for j in [1,2,3]))
q("A librarian stores links between documents in a relation matrix. The matrix for four documents contains exactly seven entries equal to 1 and the rest are 0.",
 "How many ordered pairs are in the relation?","7",["16","9","4"],
 "Each 1 in a relation matrix stands for one ordered pair that is present, so seven 1s means seven pairs.")
q("A search engine records document links in a matrix M, where M[i, j] = 1 means document Di links to document Dj. For the Gleaner archive, M[3, 1] = 0.",
 "What does M[3, 1] = 0 tell you?","Document D3 does not link to document D1",
 ["Document D1 does not link to document D3","Document D3 links to every document","Document D3 links to document D1 once"],
 "Row 3, column 1 checks the pair (D3, D1). A value of 0 means that relationship does not exist.")
q("A teacher draws the relation R = {(1, 2), (2, 3), (3, 3)} as a diagram for her Form 5 class in Mandeville.",
 "In the graph representation of a relation, what do the elements and the ordered pairs become?","Elements become nodes and ordered pairs become arrows (edges)",
 ["Elements become arrows and ordered pairs become nodes","Elements become rows and pairs become columns of a table","Elements become circles of a Venn diagram"],
 "In a relation graph each element is a node, and each ordered pair (a, b) is drawn as an arrow from a to b.")
q("In a graph of a relation on the parishes of Jamaica, the node for St. Ann has an arrow that starts and ends at St. Ann.",
 "Which ordered pair does this self-loop represent?","(St. Ann, St. Ann)",["(St. Ann, St. Mary)","No pair, loops are decoration only","(St. Mary, St. Ann)"],
 "A self-loop on a node a stands for the pair (a, a), which is exactly what reflexivity checks for.")
q("A quality checker examines the relation R = {(1, 1), (2, 2), (1, 2)} on the set A = {1, 2, 3}.",
 "Is R reflexive?","No, because (3, 3) is missing",["Yes, because (1, 1) and (2, 2) are present","No, because (2, 1) is missing","Yes, because R contains a pair starting with every element"],
 "Reflexive needs (a, a) for every a in A. The pair (3, 3) is missing, and one missing self-pair is enough to show R is not reflexive.",
 lambda: "No, because (3, 3) is missing" if not refl([1,2,3],{(1,1),(2,2),(1,2)}) else "x")
q("A face-recognition system in a Kingston bank compares three customer photos {a, b, c}. Each relation below lists which photos were marked as a match.",
 "Which relation on {a, b, c} is reflexive?","{(a, a), (b, b), (c, c), (a, b)}",["{(a, a), (b, b), (a, b), (b, a)}","{(a, b), (b, c), (c, a)}","{(a, a), (a, b), (a, c)}"],
 "A reflexive relation must contain (a, a), (b, b) and (c, c). Extra pairs such as (a, b) are allowed.",
 lambda: "{(a, a), (b, b), (c, c), (a, b)}" if refl("abc",{("a","a"),("b","b"),("c","c"),("a","b")}) and not refl("abc",{("a","a"),("b","b"),("a","b"),("b","a")}) else "x")
q("A student is fixing the relation R = {(1, 1), (2, 3), (3, 3)} on A = {1, 2, 3, 4} so that it becomes reflexive, adding as few pairs as possible.",
 "How many pairs must be added?","2",["1","3","4"],
 "The self-pairs (2, 2) and (4, 4) are missing, while (1, 1) and (3, 3) are already there, so 2 pairs are needed.",
 lambda: sum((a,a) not in {(1,1),(2,3),(3,3)} for a in [1,2,3,4]))
q("A study-buddy app stores R = {(1, 2), (2, 1), (2, 3)}, where (a, b) means student a has added student b as a study partner.",
 "Which single pair must be added to make R symmetric?","(3, 2)",["(1, 3)","(3, 3)","(2, 2)"],
 "Symmetric means every pair has its reverse. (1, 2) and (2, 1) are both there, but (2, 3) needs (3, 2).",
 lambda: "(3, 2)" if sym({(1,2),(2,1),(2,3),(3,2)}) else "x")
q("A youth club in Portmore is studying relationships between people for a project on social networks.",
 "Which relation is symmetric?","'is a cousin of'",["'is the parent of'","'follows on Instagram'","'is older than'"],
 "If a is a cousin of b then b is a cousin of a, so the reverse always holds. Following someone does not mean they follow you back.")
q("A course database at NCU stores the relation R = {(1, 2), (2, 3)} on A = {1, 2, 3}, where (a, b) means course a leads to course b.",
 "Why is R not transitive?","(1, 2) and (2, 3) are present but (1, 3) is missing",["(2, 1) is missing","(1, 1), (2, 2) and (3, 3) are missing","(3, 2) is missing"],
 "Transitive needs: if (a, b) and (b, c) are in R then (a, c) is in R. The chain 1 to 2 to 3 requires (1, 3), which is absent.",
 lambda: "(1, 2) and (2, 3) are present but (1, 3) is missing" if not trans({(1,2),(2,3)}) else "x")
q("At HEART/NSTA, Python is a prerequisite for Data Structures, and Data Structures is a prerequisite for Machine Learning. The relation 'must be completed before' is meant to be transitive.",
 "Which pair must also be in the relation?","(Python, Machine Learning)",["(Machine Learning, Python)","(Data Structures, Python)","(Machine Learning, Data Structures)"],
 "From (Python, Data Structures) and (Data Structures, Machine Learning), transitivity requires (Python, Machine Learning).")
q("A netball coach in Clarendon lists players using the relation 'is taller than'.",
 "Which properties does 'is taller than' have?","Transitive only, not reflexive and not symmetric",["Reflexive, symmetric and transitive","Symmetric and transitive only","Reflexive and transitive only"],
 "No one is taller than themselves, so it is not reflexive. If a is taller than b, b is not taller than a. But taller than taller means taller, so it is transitive.")
q("A genealogy website for Maroon families in Accompong stores the relation 'is an ancestor of'. Grandma Nanny is an ancestor of Joseph, and Joseph is an ancestor of Kezia.",
 "Which conclusion follows because the relation is transitive?","Grandma Nanny is an ancestor of Kezia",["Kezia is an ancestor of Grandma Nanny","Joseph is an ancestor of Grandma Nanny","Kezia is an ancestor of herself"],
 "Transitive means a to b and b to c gives a to c, so Nanny is an ancestor of Kezia.")
q("A food knowledge graph built for a Jamaican recipe app stores the triples (Ackee, isA, Fruit) and (Fruit, isA, Food).",
 "Which new fact can the reasoning engine infer, and which property makes this possible?","(Ackee, isA, Food), because isA is transitive",
 ["(Food, isA, Ackee), because isA is symmetric","(Ackee, isA, Ackee), because isA is reflexive","(Fruit, isA, Ackee), because isA is symmetric"],
 "Following the chain Ackee to Fruit to Food, the transitive property lets the system infer that Ackee is a Food, just like Brain Cancer is a Disease in the notes.")
q("An image system at a Montego Bay airport compares three photos. Its similarity matrix has every diagonal entry equal to 1.",
 "Which relation property does the diagonal of 1s show?","Reflexive, because every photo is related to itself",
 ["Symmetric, because the matrix is square","Transitive, because 1 is the largest value","Not a relation, because the values are numbers"],
 "The diagonal entry S(i, i) compares a photo with itself. All 1s means every element is related to itself, which is reflexivity.")
q("A document checker at the Ministry of Education produces a similarity matrix S in which S(1, 2) = S(2, 1) = 0.9, S(1, 3) = S(3, 1) = 0.2, and S(2, 3) = S(3, 2) = 0.3.",
 "What does it mean that S equals its transpose?","The similarity relation is symmetric",["The similarity relation is transitive","The documents are all identical","The relation is a function"],
 "When S equals its transpose, the value from Di to Dj equals the value from Dj to Di, so every relationship works in both directions.")
q("A maths teacher in Ocho Rios defines the relation 'a divides b' on the set {1, 2, 3, 6}.",
 "Which properties does this relation have?","Reflexive and transitive, but not symmetric",["Reflexive, symmetric and transitive","Symmetric only","Transitive only, not reflexive"],
 "Every number divides itself, and if a divides b and b divides c then a divides c. But 2 divides 6 while 6 does not divide 2, so it is not symmetric.",
 lambda: "Reflexive and transitive, but not symmetric" if (lambda R: refl([1,2,3,6],R) and trans(R) and not sym(R))({(a,b) for a in [1,2,3,6] for b in [1,2,3,6] if b%a==0}) else "x")
q("The Electoral Office groups voters by the relation 'lives in the same parish as'.",
 "Which description fits this relation?","It is an equivalence relation: reflexive, symmetric and transitive",
 ["It is reflexive only","It is symmetric but not transitive","It is a function from voters to voters"],
 "Everyone lives in their own parish, the relation works both ways, and same-as-same means same. All three properties hold, so it is an equivalence relation.")
q("Seven students at a Mandeville school come from three different parishes. The teacher uses the equivalence relation 'lives in the same parish as' to split the class.",
 "How many equivalence classes does this create?","3",["7","21","1"],
 "An equivalence relation splits the set into groups of related elements. Students from the same parish form one class, so there are 3 classes.")
q("A lecturer at UWI Five Islands asks which three properties together make a relation an equivalence relation.",
 "Which combination is correct?","Reflexive, symmetric and transitive",["Reflexive, symmetric and one-to-one","Symmetric, transitive and onto","Reflexive and transitive only"],
 "An equivalence relation must be reflexive, symmetric and transitive all at once.")
q("A tutor gives the relation R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)} on A = {1, 2, 3}.",
 "Is R an equivalence relation?","Yes, it is reflexive, symmetric and transitive",["No, it is not transitive","No, it is not symmetric","No, it is not reflexive"],
 "All three self-pairs are present, (1, 2) has its reverse, and every chain such as 1 to 2 to 1 ends at a pair already in R.",
 lambda: "Yes, it is reflexive, symmetric and transitive" if (lambda R: refl([1,2,3],R) and sym(R) and trans(R))({(1,1),(2,2),(3,3),(1,2),(2,1)}) else "x")
q("A tutor gives the relation R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3), (3, 2)} on A = {1, 2, 3}.",
 "Why is R not an equivalence relation?","It is not transitive, because (1, 2) and (2, 3) are present but (1, 3) is not",
 ["It is not reflexive, because (1, 3) is missing","It is not symmetric, because (2, 3) has no reverse","It has too many pairs to be a relation"],
 "R is reflexive and symmetric, but the chain 1 to 2 to 3 needs (1, 3), which is missing, so transitivity fails.",
 lambda: "It is not transitive, because (1, 2) and (2, 3) are present but (1, 3) is not" if (lambda R: refl([1,2,3],R) and sym(R) and not trans(R))({(1,1),(2,2),(3,3),(1,2),(2,1),(2,3),(3,2)}) else "x")
q("A scheduling app groups days 1 to 9 of a festival by the relation 'has the same remainder when divided by 3'. This relation is an equivalence relation.",
 "Which equivalence class contains day 4?","{1, 4, 7}",["{4, 8}","{3, 6, 9}","{2, 4, 6, 8}"],
 "Day 4 leaves remainder 1 when divided by 3. The days with remainder 1 are 1, 4 and 7.",
 lambda: "{" + ", ".join(str(x) for x in range(1,10) if x%3==4%3) + "}")
q("A programmer creates an empty relation R = {} on the set A = {1, 2} as a placeholder for a game-pairing feature.",
 "Which statement about the empty relation on A is true?","It is symmetric and transitive but not reflexive",["It is reflexive, symmetric and transitive","It is reflexive only","It is none of reflexive, symmetric or transitive"],
 "There are no pairs to break symmetry or transitivity, so both hold automatically. But (1, 1) and (2, 2) are missing, so it is not reflexive.",
 lambda: "It is symmetric and transitive but not reflexive" if sym(set()) and trans(set()) and not refl([1,2],set()) else "x")
q("A software tester wants to count every possible relation on a set A of 3 network nodes, meaning every subset of A x A.",
 "How many relations on A are possible?","512",["9","27","64"],
 "A x A has 3 times 3 = 9 pairs, and each pair is either in or out, so there are 2 to the power 9 = 512 relations.",
 lambda: 2**9)
q("A calculator app has a 'total' function that adds a 50 dollar delivery fee to any price: total(price) = price + 50.",
 "What key rule makes 'total' a function?","Each input price gives exactly one output total",["Each output total comes from exactly one price","Every price must be different from every total","The output must always be larger than 1000"],
 "A function maps each input to exactly one output. For any price there is only one total.")
q("A tuck shop in May Pen pairs product codes with price bands: f = {(1, A), (2, B), (3, B)}.",
 "Is f a function from {1, 2, 3} to {A, B}?","Yes, every input has exactly one output, and sharing output B is allowed",
 ["No, because B is used twice","No, because A is used only once","Yes, but only because there are three pairs"],
 "Each of 1, 2 and 3 appears once as an input. Two inputs having the same output is perfectly valid for a function.")
q("A grading script produces R = {(1, A), (1, B), (2, C)}, where the first item is a student number and the second is a grade.",
 "Is R a function from student numbers to grades?","No, because student 1 has two different grades",["Yes, because each grade appears once","No, because student 2 has only one grade","Yes, because it is a set of ordered pairs"],
 "Input 1 is connected to both A and B. A function needs exactly one output per input, so R is a relation but not a function.")
q("A Flow customer system maps account numbers A = {1, 2, 3} to plans B = {a, b, c} using f = {(1, a), (2, b)}.",
 "Is f a function from A to B?","No, because input 3 has no output",["Yes, because no input has two outputs","No, because c is never used","Yes, because the range is {a, b}"],
 "For a function from A to B, every element of A must have exactly one output. Account 3 has none.")
q("A teacher uses f(x) = 2x with domain A = {1, 2, 3, 4} and codomain B = {2, 4, 6, 8, 10} to convert lesson numbers into page numbers.",
 "What is the range of f?","{2, 4, 6, 8}",["{2, 4, 6, 8, 10}","{1, 2, 3, 4}","{10}"],
 "The range is the set of outputs actually produced: f(1) = 2, f(2) = 4, f(3) = 6 and f(4) = 8.",
 lambda: "{" + ", ".join(str(2*x) for x in [1,2,3,4]) + "}")
q("For the same function f(x) = 2x from A = {1, 2, 3, 4} to B = {2, 4, 6, 8, 10}, a student notices that 10 never appears as an output.",
 "Which statement is correct about 10?","10 is in the codomain but not in the range",["10 is in the range but not in the codomain","10 is in the domain","10 is in both the range and the codomain"],
 "The codomain lists possible outputs, including 10. The range only contains outputs actually produced, and no input gives 10.")
q("A hospital AI in Kingston classifies chest X-rays into {Normal, Pneumonia, COVID}. This week it only output Normal and Pneumonia.",
 "What is the range of the classifier for this week?","{Normal, Pneumonia}",["{Normal, Pneumonia, COVID}","{COVID}","The set of X-ray images"],
 "The codomain is all possible classes. The range is only the outputs actually produced, which are Normal and Pneumonia.")
q("A student is revising the link between the range and the codomain of a function f from A to B.",
 "Which statement is always true?","The range is a subset of the codomain",["The range always equals the codomain","The codomain is a subset of the range","The range is a subset of the domain"],
 "Every output actually produced must be one of the possible outputs, so the range is a subset of the codomain. It may be smaller.")
q("A CXC marking script uses the rule: mark 50 or more gives Pass, otherwise Fail. It is applied to the marks 80, 45 and 70, with codomain {Pass, Fail}.",
 "What is the range for these three marks?","{Pass, Fail}",["{Pass}","{80, 45, 70}","{Fail}"],
 "80 and 70 give Pass and 45 gives Fail, so both outputs are actually produced.",
 lambda: "{" + ", ".join(sorted({("Pass" if m>=50 else "Fail") for m in [80,45,70]}, reverse=True)) + "}")
q("A physics lab in Morant Bay uses f(x) = x squared on the domain {-2, -1, 0, 1, 2}.",
 "What is the range of f?","{0, 1, 4}",["{-4, -1, 0, 1, 4}","{-2, -1, 0, 1, 2}","{1, 4}"],
 "f(-2) = f(2) = 4, f(-1) = f(1) = 1 and f(0) = 0, so the outputs produced are 0, 1 and 4.",
 lambda: "{" + ", ".join(str(x) for x in sorted({x*x for x in [-2,-1,0,1,2]})) + "}")
q("A school assigns exam seats with the dictionary {Anu: A1, Ravi: A2, Kezia: A3}, so different students always get different seats.",
 "What type of function is this?","One-to-one (injective), because different inputs give different outputs",
 ["Not a function, because each seat is used once","Onto, because every student has a seat","Many-to-one, because there are three students"],
 "A function is one-to-one when no two different inputs share an output. Each student has a different seat.")
q("Using f(x) = x squared on the domain {-2, -1, 0, 1, 2}, a student claims f is one-to-one.",
 "Why is the claim wrong?","Because f(-2) = f(2) = 4, two different inputs share an output",["Because f(0) = 0","Because the range has three elements","Because negative numbers cannot be inputs"],
 "One-to-one means different inputs always give different outputs. Here -2 and 2 both give 4.")
q("A tutor assigns 4 students to 3 tutorial groups {G1, G2, G3}, and every group ends up with at least one student.",
 "What property does this assignment function have?","It is onto (surjective), because every group in the codomain is used",
 ["It is one-to-one, because every student has a group","It is a bijection, because no group is empty","It is not a function, because a group has two students"],
 "Onto means every element of the codomain is the output of at least one input, so the range equals the codomain. It cannot be one-to-one, since 4 students share 3 groups.")
q("The function f(x) = 2x maps A = {1, 2, 3, 4} into B = {2, 4, 6, 8, 10}.",
 "Which description is correct?","One-to-one but not onto",["Onto but not one-to-one","Both one-to-one and onto","Neither one-to-one nor onto"],
 "Different inputs give different outputs, so it is one-to-one. But 10 in B is never produced, so it is not onto.",
 lambda: "One-to-one but not onto" if len({2*x for x in [1,2,3,4]})==4 and {2*x for x in [1,2,3,4]}!={2,4,6,8,10} else "x")
q("A gym at Liguanea gives each of its 30 members their own locker, and there are exactly 30 lockers, all used.",
 "What kind of function from members to lockers is this?","A bijection, because it is both one-to-one and onto",["Onto only","One-to-one only","A relation that is not a function"],
 "No two members share a locker (one-to-one) and every locker is used (onto). A function that is both is a bijection.")
q("A security office at Sabina Park must assign 5 guards to 4 gates, each guard to exactly one gate.",
 "Can this assignment be one-to-one?","No, at least two guards must share a gate",["Yes, if the guards are chosen carefully","Yes, because every guard has one gate","No, because some gate must be empty"],
 "There are more inputs (5) than outputs (4), so two guards must map to the same gate. A one-to-one function is impossible.")
q("A coding club writes all possible functions from A = {x, y, z} to B = {On, Off}, as settings for three smart bulbs.",
 "How many functions from A to B are there?","8",["6","9","5"],
 "Each of the 3 inputs independently picks one of 2 outputs, so there are 2 times 2 times 2 = 8 functions.",
 lambda: 2**3)
q("A tour operator in Negril assigns 3 tour groups to 5 different guides so that no guide gets two groups.",
 "How many one-to-one assignments are possible?","60",["10","125","15"],
 "The first group has 5 choices, the next 4, the next 3: 5 times 4 times 3 = 60.",
 lambda: perm(5,3))
q("A pricing system uses f(x) = 2x + 3, which is a bijection on the real numbers. A manager sees an output of 11 and wants the original input.",
 "What is f inverse of 11?","4",["25","7","5.5"],
 "Solve 2x + 3 = 11: subtract 3 to get 2x = 8, then x = 4.",
 lambda: (11-3)//2)
q("A student wants to reverse a function so that every output leads back to exactly one input.",
 "When does a function f from A to B have an inverse function from B to A?","Only when f is a bijection (one-to-one and onto)",["Whenever f is a function","Only when f is onto","Only when the domain is a set of numbers"],
 "The inverse must be a function from B to A, so every element of B needs exactly one input. That requires f to be one-to-one and onto.")
q("A courier stores the relation R = {(1, a), (2, b), (3, b)}, meaning parcel 1 goes to van a and so on.",
 "What is the inverse relation of R?","{(a, 1), (b, 2), (b, 3)}",["{(1, a), (2, b), (3, b)}","{(a, 1), (b, 2)}","{(1, b), (2, a), (3, a)}"],
 "The inverse relation reverses every ordered pair. Note it is not a function, since b goes to both 2 and 3.")
q("An online shop applies two steps to a price x: first f(x) = x + 50 adds delivery, then g(y) = 2y doubles it for a bulk order.",
 "What is g(f(100))?","300",["250","150","200"],
 "First f(100) = 150, then g(150) = 300. Doing g first would give f(g(100)) = 250, which is the classic order mistake.",
 lambda: 2*(100+50))
q("Using f(x) = x + 50 and g(y) = 2y, a student checks whether the order of composition matters.",
 "What is f(g(100))?","250",["300","200","150"],
 "Apply g first: g(100) = 200, then f(200) = 250. Since g(f(100)) = 300, composition order matters.",
 lambda: 2*100+50)
q("A school maps students to houses with R = {(Kemar, Red), (Shanice, Blue)} and houses to colours of jerseys with S = {(Red, Jersey1), (Blue, Jersey2)}.",
 "What is the composition 'S after R'?","{(Kemar, Jersey1), (Shanice, Jersey2)}",["{(Jersey1, Kemar), (Jersey2, Shanice)}","{(Kemar, Red), (Shanice, Blue)}","{(Kemar, Jersey2), (Shanice, Jersey1)}"],
 "Follow each chain: Kemar to Red to Jersey1, and Shanice to Blue to Jersey2.")
q("A payroll app uses minutes(hours) = hours times 60 to convert work time.",
 "What is minutes(2), and what is the input set called?","120, and the set of inputs is the domain",["120, and the set of inputs is the range","62, and the set of inputs is the domain","30, and the set of inputs is the codomain"],
 "2 times 60 = 120. The set of allowed inputs (hours) is the domain.",
 lambda: 2*60)
q("A programmer stores data two ways: seats = {Anu: A1, Ravi: A2} as a dictionary, and interests = [(U1, Music), (U1, Sports)] as a list of pairs.",
 "Which statement is correct?","seats represents a function, while interests is a relation that is not a function",
 ["Both represent functions","interests represents a function, seats does not","Neither is a relation"],
 "In seats every key has one value, which is a function. In interests U1 has two outputs, so it is only a relation.")
q("A streaming service in Jamaica stores (User1, MovieA), (User1, MovieB), (User2, MovieA), (User3, MovieC).",
 "How is this best described?","A relation, not a function, shown as a bipartite graph of users and movies",
 ["A function from users to movies","A reflexive relation on movies","A one-to-one function"],
 "User1 is linked to two movies, so it is not a function. The two kinds of nodes, users and movies, form a bipartite graph.")
q("During revision, a group at UTech debates how functions and relations are connected.",
 "Which statement is true?","Every function is a relation, but not every relation is a function",
 ["Every relation is a function, but not every function is a relation","Functions and relations have nothing in common","A relation is a function whenever it has at least one pair"],
 "A function is a special relation in which every input has exactly one output. Many relations break that rule.")
q("An image classifier maps X = {I1, I2, I3, I4} to Y = {Cat, Dog, Bird} with f(I1) = Cat, f(I2) = Dog, f(I3) = Cat and f(I4) = Bird.",
 "Is f onto Y?","Yes, because the range {Cat, Dog, Bird} equals the codomain",["No, because Cat is used twice","No, because there are more images than classes","Yes, because every image has one label"],
 "Onto means every element of the codomain is produced. Cat, Dog and Bird all appear as outputs.")
q("For the same classifier with f(I1) = Cat, f(I2) = Dog, f(I3) = Cat and f(I4) = Bird, a tester checks whether f is one-to-one.",
 "What is the answer?","No, because I1 and I3 both map to Cat",["Yes, because every image has an output","Yes, because the range equals the codomain","No, because Bird is used only once"],
 "One-to-one needs different inputs to have different outputs. I1 and I3 share Cat, so it fails.")
q("A route planner stores R = {(A, B), (A, C), (B, D), (C, E)} as an adjacency list and runs a breadth-first search from A.",
 "In what order does BFS visit the nodes?","A, B, C, D, E",["A, B, D, C, E","A, C, E, B, D","A, D, E, B, C"],
 "BFS visits all neighbours of A first (B, C), then their neighbours (D, E). A, B, D, C, E is the depth-first order.")
q("A knowledge graph about Jamaican athletes stores the triple (Usain, bornIn, Trelawny).",
 "In the subject, relation, object pattern, which part is the relation?","bornIn",["Usain","Trelawny","The whole triple"],
 "A triple is written subject, relation, object. Usain is the subject, bornIn is the relation and Trelawny is the object.")
q("A logistics firm records the relation 'can drive directly to': (Kingston, Spanish Town) and (Spanish Town, May Pen). They want a relation 'can reach' that is transitive.",
 "Which pair must be added to make it transitive?","(Kingston, May Pen)",["(May Pen, Kingston)","(Spanish Town, Kingston)","(May Pen, Spanish Town)"],
 "Kingston reaches Spanish Town and Spanish Town reaches May Pen, so transitivity needs Kingston to reach May Pen.")
q("A messaging app stores R = {(1, 2), (2, 3), (3, 3)} and wants to make it symmetric by adding as few pairs as possible.",
 "How many pairs must be added?","2",["1","3","0"],
 "The reverses (2, 1) and (3, 2) are missing. (3, 3) is its own reverse, so 2 pairs are needed.",
 lambda: len({(b,a) for a,b in {(1,2),(2,3),(3,3)}} - {(1,2),(2,3),(3,3)}))
q("An analyst checks the relation R = {(1, 1), (2, 2), (3, 3), (1, 3)} on A = {1, 2, 3}.",
 "Which properties does R have?","Reflexive and transitive, but not symmetric",["Reflexive, symmetric and transitive","Symmetric and transitive only","Reflexive only"],
 "All self-pairs are present, and every chain ends in a pair already in R. But (1, 3) has no reverse (3, 1), so it is not symmetric.",
 lambda: "Reflexive and transitive, but not symmetric" if (lambda R: refl([1,2,3],R) and trans(R) and not sym(R))({(1,1),(2,2),(3,3),(1,3)}) else "x")
q("A college stores the enrolment relation R = {(Anu, Python), (Anu, AI), (Ravi, Python)}.",
 "What are the domain (first elements) and range (second elements) of R?","Domain {Anu, Ravi}, range {Python, AI}",["Domain {Python, AI}, range {Anu, Ravi}","Domain {Anu}, range {Python}","Domain {Anu, Ravi, Python, AI}, range {AI}"],
 "The domain of a relation is the set of first elements and the range is the set of second elements actually used.")
q("A Caribbean Airlines booking system assigns each seat number in {1, 2, 3} to exactly one passenger from {Ann, Ben, Cal}, and each passenger gets exactly one seat.",
 "Which pair of properties holds?","The function is one-to-one and onto",["The function is onto but not one-to-one","The function is one-to-one but not onto","It is a relation but not a function"],
 "Three seats go to three different passengers and every passenger is used, so it is a bijection, which means both one-to-one and onto.")
q("A Digicel help desk uses the relation 'has the same phone plan as' between customers.",
 "Which property must you check to confirm transitivity?","If a has the same plan as b and b has the same plan as c, then a has the same plan as c",
 ["Every customer has the same plan as themselves","If a has the same plan as b then b has the same plan as a","Every customer has exactly one plan"],
 "Transitivity is the chain rule: a to b and b to c gives a to c. The other statements describe reflexivity, symmetry and a function.")
q("A school relation 'is a sibling of' links students who share at least one parent.",
 "Why is 'is a sibling of' usually not reflexive?","No student is considered their own sibling",["Siblings are not always related both ways","Sibling chains never continue","A student can have many siblings"],
 "Reflexive needs every element related to itself. A person is not their own sibling, so the pair (a, a) is missing.")
q("A temperature monitor uses state(temp) = Hot if temp is 30 or more, otherwise Cool. Readings 25, 31 and 34 are taken in Kingston.",
 "Which statement about this mapping is correct?","It is a function, and its range for these readings is {Hot, Cool}",["It is not a function because Hot appears twice","It is one-to-one","Its range is {25, 31, 34}"],
 "Each reading gives exactly one label, so it is a function. 25 gives Cool, 31 and 34 give Hot, so the range is {Hot, Cool}.")
