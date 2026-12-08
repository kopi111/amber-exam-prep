from math import comb, perm, factorial as f
Q=[]
def q(s,qq,c,d,e,v=None): Q.append(("permcomb",s,qq,c,d,e,v))
q("A bookshop in Mandeville has 4 different novels and 3 different pens on a promotion shelf. Shanice may take either one novel or one pen as a free gift.",
 "How many gift choices does she have?","7",["12","3","4"],"She picks a novel OR a pen, so use the addition principle: 4 + 3 = 7.",lambda:4+3)
q("A student in Portmore can get to UWI using any one of 3 JUTC bus routes or any one of 2 route taxis.",
 "How many travel choices are there?","5",["6","9","1"],"Bus OR taxi is a single choice from separate groups, so add: 3 + 2 = 5.",lambda:3+2)
q("A cookshop in Half Way Tree offers 2 kinds of rice (white rice, rice and peas) and 3 meats (curry goat, fried chicken, stew peas). A lunch is one rice AND one meat.",
 "How many different lunches are possible?","6",["5","8","9"],"One rice AND one meat is a two-step choice, so multiply: 2 times 3 = 6.",lambda:2*3)
q("For Jamaica Day, Kemar has 4 shirts, 3 pairs of pants and 2 pairs of shoes. An outfit uses one of each.",
 "How many outfits can he make?","24",["9","12","36"],"Three steps, so multiply: 4 times 3 times 2 = 24.",lambda:4*3*2)
q("A vehicle registration system uses 2 letters (A to Z) followed by 4 digits (0 to 9), and repetition is allowed.",
 "How many different plates are possible?","6,760,000",["3,276,000","676","5,040"],"Multiply the choices for each position: 26 times 26 times 10 times 10 times 10 times 10 = 6,760,000.",lambda:26**2*10**4)
q("An ATM card at a Jamaican bank uses a 4-digit PIN with digits 0 to 9, and digits may repeat.",
 "How many PINs are possible?","10,000",["5,040","40","210"],"Each of the 4 positions has 10 choices: 10 to the power 4 = 10,000.",lambda:10**4)
q("A school locker uses a 4-digit code made from the digits 0 to 9, but no digit may be repeated.",
 "How many codes are possible?","5,040",["10,000","210","24"],"Order matters and there is no repetition, so 10 times 9 times 8 times 7 = 10 P 4 = 5,040.",lambda:perm(10,4))
q("A phone app needs a 4-digit PIN where the first digit cannot be 0, but digits may repeat.",
 "How many PINs are allowed?","9,000",["10,000","4,536","6,561"],"The first digit has 9 choices and each of the other three has 10: 9 times 1,000 = 9,000.",lambda:9*10**3)
q("A college Wi-Fi password is 3 capital letters followed by 2 digits, with repetition allowed.",
 "How many passwords are possible?","1,757,600",["1,560,000","17,576","2,600"],"26 times 26 times 26 times 10 times 10 = 1,757,600.",lambda:26**3*10**2)
q("A patty shop offers either one patty (5 flavours) or a combo of one coco bread (2 kinds) AND one drink (4 kinds).",
 "How many different orders are possible?","13",["40","11","20"],"The combo is 2 times 4 = 8 choices. Patty OR combo means add: 5 + 8 = 13.",lambda:5+2*4)
q("A teacher writes five factorial on the board to count how 5 students can line up for a photo.",
 "What is the value of five factorial?","120",["25","15","60"],"Five factorial is 5 times 4 times 3 times 2 times 1 = 120.",lambda:f(5))
q("While simplifying a counting formula, a student reaches zero factorial.",
 "What is the value of zero factorial?","1",["0","Undefined","10"],"By definition zero factorial equals 1. This keeps formulas such as n P n = n factorial divided by zero factorial correct.",lambda:f(0))
q("A calculator question in a CXC mock exam asks for seven factorial divided by five factorial.",
 "What is the answer?","42",["2","5,040","24"],"Seven factorial over five factorial cancels to 7 times 6 = 42.",lambda:f(7)//f(5))
q("Six students are lining up in a single row for a school assembly in Ocho Rios.",
 "In how many ways can they line up?","720",["36","120","21"],"All 6 are arranged in order: six factorial = 720.",lambda:f(6))
q("A librarian places 5 different books on a display shelf in a row.",
 "How many arrangements are possible?","120",["25","5","60"],"Five factorial = 5 times 4 times 3 times 2 times 1 = 120.",lambda:f(5))
q("A youth club of 10 members must choose a president, a vice-president and a secretary. No member can hold two posts.",
 "In how many ways can the posts be filled?","720",["120","1,000","30"],"The posts are different, so order matters: 10 P 3 = 10 times 9 times 8 = 720. Using 10 C 3 = 120 ignores the different roles.",lambda:perm(10,3))
q("Eight sprinters run the 100 m final at Champs. Medals are gold, silver and bronze.",
 "How many ways can the medals be awarded?","336",["56","24","512"],"Order matters, so 8 P 3 = 8 times 7 times 6 = 336. 8 C 3 = 56 would ignore which medal is which.",lambda:perm(8,3))
q("A DJ at a Montego Bay party picks 4 songs out of 9 and plays them in a set order.",
 "How many different playlists are possible?","3,024",["126","6,561","36"],"Order matters with no repeats: 9 P 4 = 9 times 8 times 7 times 6 = 3,024.",lambda:perm(9,4))
q("A school must choose a 3-person committee from 10 teachers. All committee members have the same role.",
 "How many committees are possible?","120",["720","30","1,000"],"Order does not matter, so use 10 C 3 = 720 divided by 3 factorial = 120.",lambda:comb(10,3))
q("A pizza shop in Kingston lets customers choose 2 different toppings from a list of 6.",
 "How many topping pairs are possible?","15",["30","36","12"],"The order of toppings does not matter: 6 C 2 = 15. 6 P 2 = 30 counts each pair twice.",lambda:comb(6,2))
q("On an exam paper, a student must answer any 5 questions out of 8.",
 "How many ways can the student choose the questions?","56",["6,720","40","336"],"Only which questions are chosen matters, so 8 C 5 = 56.",lambda:comb(8,5))
q("A student is asked to find 10 choose 8 quickly without a calculator.",
 "What is 10 choose 8?","45",["90","80","1,814,400"],"10 C 8 equals 10 C 2, since choosing 8 to take is the same as choosing 2 to leave: 10 times 9 over 2 = 45.",lambda:comb(10,8))
q("At a networking event in New Kingston, each of 12 people shakes hands once with every other person.",
 "How many handshakes take place?","66",["132","144","24"],"Each handshake is a pair of people with no order: 12 C 2 = 66. Using 12 P 2 = 132 double counts.",lambda:comb(12,2))
q("Six schools play a round-robin football competition, and every pair of schools plays each other once.",
 "How many matches are played?","15",["30","36","6"],"A match is an unordered pair of schools: 6 C 2 = 15.",lambda:comb(6,2))
q("A parish council wants a committee of 2 men and 2 women chosen from 4 men and 5 women.",
 "How many committees are possible?","60",["126","20","9"],"Choose the men AND the women: 4 C 2 times 5 C 2 = 6 times 10 = 60.",lambda:comb(4,2)*comb(5,2))
q("A project team of 3 is chosen from 7 Year 1 students and 4 Year 2 students, and it must contain exactly one Year 2 student.",
 "How many teams are possible?","84",["165","28","120"],"Choose 1 of 4 Year 2 students AND 2 of 7 Year 1 students: 4 times 21 = 84.",lambda:comb(4,1)*comb(7,2))
q("A committee of 3 is chosen from 5 men and 4 women, and it must include at least one woman.",
 "How many committees are possible?","74",["84","40","10"],"Total 9 C 3 = 84, minus all-men committees 5 C 3 = 10, gives 74.",lambda:comb(9,3)-comb(5,3))
q("A sign maker is arranging all the letters of the word JAMAICA on a banner.",
 "How many different arrangements are possible?","840",["5,040","2,520","210"],"7 letters with A repeated 3 times: seven factorial divided by three factorial = 840.",lambda:f(7)//f(3))
q("A word game uses all the letters of the word BANANA.",
 "How many different arrangements are possible?","60",["720","120","360"],"6 letters with A three times and N twice: six factorial divided by (three factorial times two factorial) = 60.",lambda:f(6)//(f(3)*f(2)))
q("A tourism ad agency wants to arrange all the letters of MONTEGO.",
 "How many different arrangements are possible?","2,520",["5,040","1,260","720"],"7 letters with O appearing twice: seven factorial divided by two factorial = 2,520.",lambda:f(7)//f(2))
q("A music school is arranging all the letters of the word REGGAE for a logo design.",
 "How many different arrangements are possible?","180",["720","360","90"],"6 letters with G twice and E twice: six factorial divided by (two factorial times two factorial) = 180.",lambda:f(6)//(f(2)*f(2)))
q("A souvenir shop wants to arrange all the letters of KINGSTON on a keyring.",
 "How many different arrangements are possible?","20,160",["40,320","10,080","336"],"8 letters with N appearing twice: eight factorial divided by two factorial = 20,160.",lambda:f(8)//f(2))
q("For Independence Day a school hangs 6 flags in a row: 3 identical black, 2 identical green and 1 gold.",
 "How many different displays are possible?","60",["720","120","36"],"Divide by the repeats: six factorial divided by (three factorial times two factorial times one factorial) = 60.",lambda:f(6)//(f(3)*f(2)))
q("Six friends sit around a round table at a restaurant in Negril. Only their positions relative to each other matter.",
 "How many seating arrangements are possible?","120",["720","360","60"],"For a circle, fix one person and arrange the rest: (6 minus 1) factorial = 120.",lambda:f(5))
q("Five friends sit in a row at the cinema, and two of them, Tash and Rohan, insist on sitting together.",
 "How many arrangements are possible?","48",["24","120","72"],"Treat Tash and Rohan as one block: 4 factorial = 24, times 2 for the order inside the block = 48.",lambda:2*f(4))
q("Five friends sit in a row, but Tash and Rohan have argued and must NOT sit next to each other.",
 "How many arrangements are possible?","72",["48","96","120"],"Total 5 factorial = 120 minus the 48 arrangements where they sit together = 72.",lambda:f(5)-2*f(4))
q("A lottery kiosk forms 4-digit numbers using the digits 1 to 6, with no digit repeated.",
 "How many such numbers are possible?","360",["1,296","15","24"],"Order matters with no repetition: 6 P 4 = 6 times 5 times 4 times 3 = 360.",lambda:perm(6,4))
q("A raffle uses 3-digit numbers made from the digits {1, 2, 3, 4, 5} with no repetition, and the number must be even.",
 "How many such numbers are possible?","24",["60","48","36"],"The last digit must be 2 or 4 (2 choices), then 4 choices and 3 choices for the others: 2 times 4 times 3 = 24.",lambda:sum(1 for a in range(1,6) for b in range(1,6) for c in (2,4) if len({a,b,c})==3))
q("A hotel set menu has 3 starters, 4 main courses and 2 desserts. A guest has one of each.",
 "How many three-course meals are possible?","24",["9","12","48"],"Starter AND main AND dessert: 3 times 4 times 2 = 24.",lambda:3*4*2)
q("The same hotel lets a light eater order either one starter (3 kinds) or one dessert (2 kinds), not both.",
 "How many choices are there?","5",["6","9","24"],"Starter OR dessert means add: 3 + 2 = 5.",lambda:3+2)
q("In a probability class, a coin is tossed 4 times and the sequence of heads and tails is recorded.",
 "How many different sequences are possible?","16",["8","4","24"],"Each toss has 2 outcomes: 2 times 2 times 2 times 2 = 16.",lambda:2**4)
q("A Ludo player rolls a six-sided die twice and records the ordered pair of results.",
 "How many outcomes are possible?","36",["12","21","6"],"6 choices for the first roll AND 6 for the second: 6 times 6 = 36.",lambda:6*6)
q("A sports teacher is deciding which counting method to use for several tasks.",
 "Which situation is a permutation, where order matters?","Choosing a captain and a vice-captain from 15 players",["Choosing 2 players to carry the water bottles","Choosing 3 players to sit out a match","Choosing 11 players for the team sheet"],
 "Captain and vice-captain are different roles, so swapping the two people gives a different result. The others are just groups.")
q("A club secretary is deciding which counting method to use.",
 "Which situation is a combination, where order does not matter?","Choosing 4 members to attend a workshop",["Assigning 1st, 2nd and 3rd prizes","Setting a 4-digit door code","Arranging speakers in a speaking order"],
 "Only who attends matters, not the order, so it is a combination. Prizes, codes and speaking order all depend on position.")
q("A student is revising formulas for the number of ways to arrange r items chosen from n different items.",
 "Which formula gives n P r?","n factorial divided by (n minus r) factorial",["n factorial divided by (r factorial times (n minus r) factorial)","n to the power r","n factorial times r factorial"],
 "n P r = n factorial over (n minus r) factorial. Dividing also by r factorial gives n C r, which ignores order.")
q("A student knows that 5 P 3 = 60 and wants 5 C 3 without starting again.",
 "What is 5 C 3?","10",["60","20","180"],"n C r = n P r divided by r factorial, so 60 divided by 6 = 10.",lambda:perm(5,3)//f(3))
q("A lottery game asks players to pick 6 different numbers from 1 to 38. The order of the numbers does not matter.",
 "How many different tickets are possible?","2,760,681",["1,987,690,320","3,010,936,384","228"],"Order does not matter, so use 38 C 6 = 2,760,681. Using 38 P 6 would count each ticket 720 times.",lambda:comb(38,6))
q("A daily draw picks a 3-digit number from 000 to 999, where order matters and digits can repeat.",
 "How many different results are possible?","1,000",["720","120","30"],"Each of the 3 positions has 10 choices: 10 times 10 times 10 = 1,000.",lambda:10**3)
q("An exam paper has 6 questions. Students must answer 4, and Question 1 is compulsory.",
 "How many ways can a student choose the questions?","10",["15","20","5"],"Question 1 is fixed, so choose the other 3 from the remaining 5: 5 C 3 = 10.",lambda:comb(5,3))
q("A computer stores data as bit strings of length 8, each bit being 0 or 1.",
 "How many different bit strings are there?","256",["16","64","40,320"],"Each of the 8 positions has 2 choices: 2 to the power 8 = 256.",lambda:2**8)
q("A data scientist needs bit strings of length 8 that contain exactly three 1s.",
 "How many such strings are there?","56",["336","24","256"],"Choose which 3 of the 8 positions hold a 1: 8 C 3 = 56.",lambda:comb(8,3))
q("A food stall offers 4 side dishes: festival, bammy, fried plantain and breadfruit. A customer must choose at least one side and may take several.",
 "How many side-dish selections are possible?","15",["16","4","24"],"Each side is in or out: 2 to the power 4 = 16, minus the empty selection = 15.",lambda:2**4-1)
q("A website password has 6 characters, each a lowercase letter or a digit, and repetition is allowed.",
 "How many passwords are possible?","2,176,782,336",["1,402,410,240","1,947,792","216"],"There are 26 + 10 = 36 choices per character, so 36 to the power 6 = 2,176,782,336.",lambda:36**6)
q("A gaming site creates usernames of 2 letters followed by 3 digits, with no letter or digit repeated.",
 "How many usernames are possible?","468,000",["676,000","650,000","3,250"],"26 times 25 for the letters AND 10 times 9 times 8 for the digits = 468,000.",lambda:26*25*10*9*8)
q("Three different prizes (a laptop, a tablet and a phone) are given out among 10 students, and one student may win more than one prize.",
 "How many ways can the prizes be awarded?","1,000",["720","120","30"],"Each prize independently goes to any of 10 students: 10 to the power 3 = 1,000.",lambda:10**3)
q("Three identical book vouchers are given to 10 students, and no student can receive more than one.",
 "How many ways can the vouchers be given out?","120",["720","1,000","30"],"The vouchers are identical, so only which students get them matters: 10 C 3 = 120.",lambda:comb(10,3))
q("There are 3 roads from Kingston to Spanish Town and 2 roads from Spanish Town to May Pen.",
 "How many routes are there from Kingston to May Pen through Spanish Town?","6",["5","9","8"],"Road to Spanish Town AND road to May Pen: 3 times 2 = 6.",lambda:3*2)
q("Using the same 3 roads to Spanish Town and 2 roads on to May Pen, there is also 1 direct toll highway from Kingston to May Pen.",
 "How many routes are there from Kingston to May Pen in total?","7",["6","8","12"],"Through Spanish Town gives 3 times 2 = 6 routes, OR the direct highway gives 1: 6 + 1 = 7.",lambda:3*2+1)
q("Four students walk into a seminar room with 7 chairs in a row, and each takes a different chair.",
 "How many seating arrangements are possible?","840",["35","2,401","24"],"Order matters: 7 P 4 = 7 times 6 times 5 times 4 = 840.",lambda:perm(7,4))
q("A class of 30 students chooses 2 class representatives who have exactly the same duties.",
 "How many pairs of representatives are possible?","435",["870","60","900"],"The two roles are identical, so order does not matter: 30 C 2 = 435.",lambda:comb(30,2))
q("A high school chooses a head boy from 12 boys and a head girl from 15 girls.",
 "How many ways can the two be chosen?","180",["27","351","702"],"Head boy AND head girl: 12 times 15 = 180.",lambda:12*15)
q("The West Indies coach must choose 11 players from a squad of 14. Batting order is decided later.",
 "How many teams can be chosen?","364",["2,184","3","14"],"Only the group matters: 14 C 11 = 14 C 3 = 364.",lambda:comb(14,11))
q("A five-a-side football team is chosen from 8 players, and then one of the five is made captain.",
 "How many ways can this be done?","280",["56","6,720","40"],"Choose the team, 8 C 5 = 56, AND then the captain from the 5: 56 times 5 = 280.",lambda:comb(8,5)*5)
q("A student meets ten factorial divided by (eight factorial times two factorial) in a revision quiz.",
 "What is its value?","45",["90","5","1,814,400"],"Ten factorial over eight factorial is 10 times 9 = 90. Divide by two factorial = 2 to get 45.",lambda:f(10)//(f(8)*f(2)))
q("A delivery driver in St. Catherine has 10 stops and can visit them in any order.",
 "How many different routes are possible?","3,628,800",["100","3,628,880","55"],"All 10 stops are arranged in order: ten factorial = 3,628,800.",lambda:f(10))
q("A class rep says that there are 56 ways to pick a president and a vice-president from the club, where the two posts are different.",
 "How many members does the club have?","8",["7","28","14"],"n P 2 = n times (n minus 1) = 56, and 8 times 7 = 56, so n = 8.",lambda:[n for n in range(2,30) if perm(n,2)==56][0])
q("A teacher says there are 28 different ways to choose 2 students from her group to clean the board, with no difference in roles.",
 "How many students are in the group?","8",["14","7","28"],"n C 2 = n times (n minus 1) divided by 2 = 28, so n times (n minus 1) = 56, giving n = 8.",lambda:[n for n in range(2,30) if comb(n,2)==28][0])
q("A shelf holds 3 different maths books and 2 different science books, and books of the same subject must stay together.",
 "How many arrangements are possible?","24",["120","12","6"],"Arrange the 2 subject blocks (2 factorial) AND the maths books (3 factorial) AND the science books (2 factorial): 2 times 6 times 2 = 24.",lambda:f(2)*f(3)*f(2))
q("A design student forms 3-letter codes using letters from the word PATOIS, which has 6 different letters, with no letter repeated.",
 "How many codes are possible?","120",["20","216","720"],"Order matters with no repeats: 6 P 3 = 6 times 5 times 4 = 120.",lambda:perm(6,3))
q("A juice bar offers 5 fruits. A smoothie uses exactly 3 different fruits, and the order they are blended does not matter.",
 "How many smoothies are possible?","10",["60","125","15"],"Choose 3 of 5 with no order: 5 C 3 = 10.",lambda:comb(5,3))
q("A team of 4 is chosen from 6 boys and 5 girls, and it must have exactly 2 girls.",
 "How many teams are possible?","150",["330","100","60"],"Choose 2 of 5 girls AND 2 of 6 boys: 10 times 15 = 150.",lambda:comb(5,2)*comb(6,2))
q("A teacher asks the class what to do when the problem says one choice OR another, compared with one choice AND another.",
 "Which rule is correct?","OR means add the choices, AND means multiply them",["OR means multiply, AND means add","Always multiply the choices","Always add the choices"],
 "The addition principle is used for separate alternatives (OR). The multiplication principle is used for steps done together (AND).")
q("A student wonders when the addition principle can be used directly.",
 "When does the addition principle apply directly?","When the alternatives are mutually exclusive, so only one option is chosen",["When the steps happen one after another","When the order of items matters","When items can be repeated"],
 "The addition principle needs separate, non-overlapping alternatives. Steps done one after another use multiplication.")
