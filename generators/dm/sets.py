Q=[]
def q(s,qq,c,d,e,v=None): Q.append(("sets",s,qq,c,d,e,v))
q("A registration clerk types the student IDs 1, 2, 2, 3, 3, 4 into a Python set because some students signed in twice.",
 "What is the cardinality of the resulting set?","4",["6","3","2"],"A set keeps only distinct elements, so it becomes {1, 2, 3, 4}, which has 4 elements.",lambda:len({1,2,2,3,3,4}))
q("A lecturer compares the empty set with the set {0} during a lesson on types of sets.",
 "What is the cardinality of the set {0}?","1",["0","Undefined","It equals the empty set"],"{0} contains one element, the number 0. The empty set has cardinality 0, so they are different.",lambda:len({0}))
q("At a Kingston school, P = {Kemar, Shanice, Andre} take Python and J = {Shanice, Andre, Tash} take Java.",
 "What is P union J?","{Kemar, Shanice, Andre, Tash}",["{Shanice, Andre}","{Kemar}","{Kemar, Tash}"],"Union means OR: everyone in P or J or both, with each name written once.")
q("Using P = {Kemar, Shanice, Andre} and J = {Shanice, Andre, Tash}, the teacher wants students who take both languages.",
 "What is P intersection J?","{Shanice, Andre}",["{Kemar, Shanice, Andre, Tash}","{Kemar, Tash}","{Tash}"],"Intersection means AND: only the names in both sets.")
q("A = {1, 2, 3, 4, 5} lists customers who bought patties and B = {4, 5, 6, 7} lists customers who bought juice.",
 "What is A minus B?","{1, 2, 3}",["{6, 7}","{4, 5}","{1, 2, 3, 6, 7}"],"A minus B means in A BUT NOT in B. Removing 4 and 5 leaves {1, 2, 3}. B minus A would be {6, 7}.",lambda:"{" + ", ".join(map(str,sorted({1,2,3,4,5}-{4,5,6,7}))) + "}")
q("The universal set is U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, and A = {2, 4, 6, 8, 10} is the set of even numbers.",
 "What is the complement of A?","{1, 3, 5, 7, 9}",["{2, 4, 6, 8, 10}","{}","{1, 2, 3, 4, 5}"],"The complement is everything in U that is not in A, which is U minus A.",lambda:"{" + ", ".join(map(str,sorted(set(range(1,11))-{2,4,6,8,10}))) + "}")
q("In a class of 50 students at UTech, 30 like Python, 25 like Java and 10 like both.",
 "How many students like neither language?","5",["15","45","0"],"At least one = 30 + 25 minus 10 = 45. Neither = 50 minus 45 = 5.",lambda:50-(30+25-10))
q("At Coronation Market, 120 shoppers were surveyed: 70 bought yam, 50 bought callaloo and 30 bought both.",
 "How many bought at least one of the two?","90",["120","150","60"],"Use n(A union B) = n(A) + n(B) minus n(A intersection B) = 70 + 50 minus 30 = 90.",lambda:70+50-30)
q("In the class of 50 where 30 like Python, 25 like Java and 10 like both, the teacher wants the Venn region 'Python only'.",
 "How many students like Python only?","20",["30","15","10"],"Python only = Python minus both = 30 minus 10 = 20.",lambda:30-10)
q("A relations exercise starts with the set {a, b, c} and asks how many subsets it has, since every relation is a subset of some set of pairs.",
 "How many subsets does {a, b, c} have?","8",["6","9","3"],"Each element is either in or out of a subset: 2 to the power 3 = 8, including the empty set and the set itself.",lambda:2**3)
q("A worksheet gives A = {x in N such that x is less than 5}, where N is the natural numbers starting at 1.",
 "What is A in roster form?","{1, 2, 3, 4}",["{0, 1, 2, 3, 4}","{1, 2, 3, 4, 5}","{5}"],"Natural numbers less than 5 are 1, 2, 3 and 4. 5 is not less than 5.")
q("A survey office has U = all residents surveyed, A = residents who use Digicel and B = residents who use Flow.",
 "Which set describes residents who use neither network?","The complement of (A union B), which equals the complement of A intersected with the complement of B",
 ["The complement of (A intersection B)","A union B","A minus B"],"By De Morgan's law, not (A or B) equals not A and not B.")
q("A teacher asks for an example of an empty set during a Set Theory lesson.",
 "Which of these is an empty set?","The set of months with 32 days",["The set {0}","The set of weekend days","The set of vowels"],"No month has 32 days, so the set has no elements. {0} has one element.")
q("A student lists the sets {Python}, {1, 2}, {} and {a, b, c} on the board.",
 "Which one is a singleton set?","{Python}",["{1, 2}","{}","{a, b, c}"],"A singleton set has exactly one element.")
q("Two clerks record A = {1, 2, 3} and B = {3, 1, 2} for the same delivery route.",
 "Are A and B equal?","Yes, sets are equal when they have the same elements, whatever the order",["No, because the order is different","No, because 3 is in a different place","Only if both are written in Python"],"Order does not matter in a set, so A = B.")
q("With U = {1, 2, 3, 4, 5, 6} and A = {1, 2, 3}, a student checks A union its complement.",
 "What is A union the complement of A?","{1, 2, 3, 4, 5, 6}, which is U",["{}","{1, 2, 3}","{4, 5, 6}"],"The complement of A is {4, 5, 6}. Together with A it gives the whole universal set U.")
q("A programmer has two Python sets, A and B, of students on two sports teams.",
 "Which Python expression finds students on both teams?","A & B",["A | B","A - B","U - A"],"In Python, & gives the intersection (AND), | gives the union, and - gives the difference.")
q("A lecturer explains what U stands for when working with sets of students in a Discrete Mathematics problem.",
 "What is the universal set?","The set of all elements being considered in the problem",["The set with no elements","The set of common elements","The set of all numbers that exist"],"The universal set U contains everything under discussion, such as all students in the class.")
q("With A = {1, 2, 3} and B = {2, 3, 4}, a student works out A union (A intersection B).",
 "What is A union (A intersection B)?","{1, 2, 3}",["{2, 3}","{1, 2, 3, 4}","{4}"],"A intersection B = {2, 3}, and joining it with A gives back A. This is the absorption law.")
q("A school has A = {1, 2, 3, 4, 5}, B = {3, 4, 5, 6, 7} and C = {4, 5, 7, 8, 9} as clubs, using student numbers.",
 "Which students are in all three clubs?","{4, 5}",["{3, 4, 5}","{4, 5, 7}","{1, 2, 3, 4, 5, 6, 7, 8, 9}"],"Only 4 and 5 appear in A, B and C.",lambda:"{" + ", ".join(map(str,sorted({1,2,3,4,5}&{3,4,5,6,7}&{4,5,7,8,9}))) + "}")
