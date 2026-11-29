# EduLeaks pitch script

Deck: [eduleaks-deck.pdf](eduleaks-deck.pdf) (13 slides, about 5½ minutes).

**Speakers:** Charles opens, frames the problem and closes · Ja presents the method, groups, outlook and robustness · Bona presents the stories and the playbook.

Figures come from `data/processed/`, Ja's validation and sensitivity notes, and Bona's evidence review and case studies. Ja to confirm every number before submission (issue #12).

## 1. EduLeaks

Charles opens. “Every year, governments and donors pay for classrooms, textbooks and teachers. Too often that money leaks: children never enrol, leave before secondary school, or sit in class without learning. We built EduLeaks to show exactly where it leaks and what to do about it.”

## 2. Out of school, or not learning in it

Charles. “Two hundred years ago, more than four in five people had no formal education. Today it’s about one in eight. Huge progress. But in 2019, 257 million children and young people were still out of school. And being in school isn’t the same as learning: a child in a low-income country gets about 4.3 years of real learning, against almost 11 in a high-income country.”

## 3. Sub-Saharan Africa is going backwards

Charles. “South Asia cut its out-of-school numbers by 59 million between 2000 and 2019. Sub-Saharan Africa fell until 2008, then turned around: it has added 14.6 million since 2010 and now holds 40 percent of the world’s out-of-school children. That’s where the leak is growing.”

## 4. Where children drop out before secondary school, the children who stay also learn less.

Charles hands to Ja here. Ja: “This is the finding that shaped everything. Across 110 countries, the bigger the drop between primary and secondary enrolment, the lower the learning, a correlation of minus 0.81. That’s very strong. It means the countries losing children are also the ones where the children who stay learn least. The money leaks twice, so we built a tool that measures both leaks.”

## 5. The Leak Index: three leaks, one score

Ja. “We score every country with full data on three leaks. Access: children who never enrol in primary. Retention: children lost between primary and secondary. Learning: years of learning lost compared with the best performer, Singapore. Each is scaled from 0 to 100 and averaged with equal weights, so no single measure dominates. That gives us a ranking of 110 countries.”

## 6. Each kind of leak needs a different fix

Ja. “We then sort countries into four groups. Losing children means 25 points or more lost at entry or before secondary. Low learning means under 7 learning-adjusted years, close to the lower-middle-income average. 37 countries are double leaks. And every one of the 26 Sub-Saharan African countries we could score is leaking; 25 of them are double leaks.”

## 7. The gender gap runs both ways

Bona. “In Chad, only one girl in eight of secondary age is in secondary school, half the rate for boys. Child marriage is the clearest reason: in 2019, six in ten Chadian women aged 20 to 24 had married before 18 (UNICEF, from the 2019 MICS survey). In Lesotho it’s the other way round: girls are ahead, and many boys leave school to herd livestock. The World Bank reports 90% of girls reach Grade 7, against 66% of boys. Across our data, girls trail in 13 countries and boys in 18. A one-size ‘girls’ education’ message would miss half the problem.”

## 8. 122M out of school by 2030, or 77M

Ja. “If Sub-Saharan Africa’s 2010 to 2019 trend continues, about 122 million children will be out of school by 2030. If the region matched what South Asia achieved, cutting 2.6 percent a year, it would be about 77 million. That’s roughly 45 million more children in school. It’s a simple projection, not a forecast, but it shows the size of the prize.”

## 9. Stop paying for learning that doesn’t happen

Bona. “Each group gets the response that stops its particular leak. In double-leak countries, keeping children in school comes before building more, and shared, reusable materials stretch every naira. Where children stay but don’t learn, the fix is teaching quality. And on-track countries are where full sustainability curricula can scale first, and where surplus materials can come from. The evidence: in Ghana, free secondary scholarships raised attainment over twelve years; in Sierra Leone, new textbooks stored in head teachers’ offices changed nothing; Kenya’s structured lessons doubled the share of children reading at benchmark, while a laptop for every child in Peru didn’t move test scores. And we’re honest that the On-track recommendations rest on guidance, not impact studies.”

## 10. Built to be checked

Ja. “We know weights and thresholds are judgement calls, so we tested them. Under seven alternative weightings and scalings, 16 to 19 of our top 20 stay in the top 20, and the rankings correlate at 0.97 or more. Across a thousand random weightings, eight countries, including Chad, Niger and the Central African Republic, stay in the top 20 every time or nearly every time. I also rebuilt all 110 countries from the raw files with separate code: every value matched. Every number rebuilds from the raw data, with tests on every change. And we’re open about what the data can’t tell us: Nigeria has no out-of-school or secondary figures in these datasets, so it can’t be scored, and neither can 63 other countries, 23 of them with low learning. So 37 double leaks is a floor, not a ceiling.”

## 11. And Nigeria? A double leak

Charles. “You may be wondering about Nigeria. It isn’t in the hackathon data, so we scored it ourselves from UNESCO’s 2020 estimates, on the same scales. It comes out as a double leak: more than a quarter of primary-age children never enrol, 40% of older teenagers are out of school, and those in school get about five years of real learning. It would rank 34th of 111. The first fix is access: get children into primary, then keep them learning.”

## 12. Meet Team EduLeaks

Charles. “Quickly, who we are: I’m Charles, team lead and engineer. James is our data analyst, and Bonaventure leads research and testing. Everything we did is in one shared repository, reviewed through pull requests.”

## 13. Thank you: find the leak. Fix the leak. Then teach sustainability to children who stay and learn.

Charles closes. “EduLeaks turns four datasets into a decision: where education money leaks, what kind of leak it is, and what stops it. Every recommendation is matched to the leak it fixes, and every number can be checked. Thank you, and we’d love your questions.”
