# Judge Q&A sheet

For the finalist pitch on 6 December (issue #14). Each speaker answers questions on their own part. Keep answers under 30 seconds: give the answer first, then the one fact that backs it.

Sources for every figure: `data/processed/`, [docs/research/evidence.md](../research/evidence.md), [docs/case-studies/](../case-studies/), [docs/analysis/validation.md](../analysis/validation.md) and [docs/analysis/sensitivity.md](../analysis/sensitivity.md).

## Bona: evidence and case studies

### 1. "Where is the evidence that textbook-lending libraries work?"

There is no impact study of lending libraries as such, and we say so in our evidence file. What the evidence does show is where the waste happens. In Sierra Leone, a randomised trial found head teachers stored most new textbooks instead of handing them out, and student results did not change (World Bank, 2014). The GEEAP Smart Buys review rates materials as a good buy only when they come with structured teaching and training, and rates "inputs without complementary changes" as a bad buy. So we recommend lending systems paired with teaching support, with the use of books tracked, not just their delivery.

### 2. "Why Chad and Lesotho?"

Together they show the gender gap runs both ways. Both are Double-leak countries, but the children they lose are different. Chad has the fourth-largest gap in boys' favour of the 110 countries we score: 12.3% of girls of secondary age are in secondary school, against 25.4% of boys. Lesotho has the largest gap in girls' favour: 50.0% against 32.7%. A single "girls' education" programme would fix Chad's leak and miss Lesotho's.

### 3. "Lesotho's learning figure is copied from 2018. Does the case still hold?"

Mostly, yes. Its 2020 LAYS of 6.31 equals the 2018 value, and our case study says so. If the true figure were above 7, Lesotho would move from Double leak to Enrolment leak. Its retention leak (49.2 points between primary and secondary) would not change, so the response would still start with keeping boys in school.

### 4. "Where is the SDG 12 link? How much do reusable materials save?"

We have not measured savings in naira or tonnes. That would be the next step with a ministry's procurement data. The SDG 12 argument is about paying for things that are not used. Textbooks left in storerooms are one example. In Peru, a laptop for every child raised computers per pupil from 0.12 to 1.18 and did not move maths or language scores (Cristia et al., 2017). Meanwhile, under 1% of e-waste in African countries is formally recycled (Global E-waste Monitor 2024). Shared, durable materials that last several cohorts cut both kinds of waste.

### 5. "Your evidence comes from other countries. Will it work in Chad?"

Not guaranteed, and we present it that way. Two things help. Chad already runs the kind of programme we recommend: UNICEF's PRET grants give households about $70 a school year to keep girls in school through the move to lower secondary, aiming at 25,000 girls. And the closest trial, in Malawi, found cash tied to attendance raised girls' attendance by 8 percentage points (Baird, McIntosh and Özler, 2011).

### 6. "Which recommendation has the weakest evidence?"

On track. The whole-school sustainability programmes rest on UNESCO's Green school quality standard, which is guidance, not an impact study. We rate it "weak" in our evidence file. Refurbished devices are similar: the case against new hardware is strong, while the case for refurbished devices is reasoning, not a trial.

## Ja: method and robustness (draft, for Ja to edit)

### "Why these weights and thresholds?"

We tested them. Under six alternative weightings and a percentile-rank scaling, 16 to 19 of today's top 20 stay in the top 20, and the full ranking correlates at 0.97 or more with the baseline. The group labels are more sensitive to the learning cut than the enrolment cut. Moving the LAYS cut from 7 to 6 relabels 15 countries, because 15 scored countries sit between 6 and 7 years. We use 7 because it is close to the lower-middle-income average of 6.88.

### "Why is Nigeria missing?" / "Where is Nigeria?"

It isn't in the hackathon data: no secondary enrolment for any year and no primary enrolment after 2010. So we scored it ourselves, from UNESCO's official estimates for 2020: 27% of primary-age children, 31% of lower-secondary age and 40% of upper-secondary age are out of school. On the same scales as the other 110 countries, Nigeria scores 41.2 and would rank 34th of 111. It is a **Double leak**, led by access: more than a quarter of children never enrol in primary, and those who do get 5.04 learning-adjusted years. It is on the dashboard under "Nigeria spotlight", kept outside the index, so none of our published numbers change.

If pushed on method: primary enrolment is 100 minus the out-of-school rate, which is UNESCO's own definition. The secondary figure counts secondary-age children still in primary as enrolled, so Nigeria's retention leak can only be understated. The group holds on the newer UNESCO estimate (26%) and on the 2021 MICS survey (25.6%). Its 2020 LAYS is a copy of 2018.

### "Are 37 Double-leak countries the full picture?"

No, it is a lower bound. 64 countries have LAYS but no primary and secondary enrolment pair from 2010 on. 24 of them have 2020 LAYS below 7, including Nigeria, DR Congo, Uganda and Bangladesh.

### "South Sudan is your number one, but the dashboard doesn't tell it to fix retention first like Chad. Why?"

Because its leak is different. In South Sudan 64.8% of primary-age children aren't enrolled at all, a bigger leak than the 29.7 points lost before secondary. Liberia is the same: 61.6 against 21.4. In the 6 Double-leak countries where more children never enrol than drop out, the first step is getting them into primary: schools close to home and school meals. Nearby schools raised primary enrolment by 20 points in Burkina Faso. In the other 31, including Chad, retention comes first.

### "How do we know the numbers on your slides are right?"

Every figure on the slides is checked by an automated test against the data, so if the data or method changed, the build would fail and name the sentence to update. Separately, I rebuilt all 110 countries from the raw files with independent code, and every value matched.

## Charles: problem, solution and close

### 7. "Why is this an SDG 12 problem and not just an SDG 4 problem?"

Because the waste is real resources. Every classroom, textbook and device bought for a child who then leaves before secondary school, or sits in class without learning, is consumption that produces nothing. Across 110 countries, drop-off before secondary and low learning go together (correlation −0.81), so the same countries waste twice. SDG 12 asks us to get more out of what we already use; in education that means making sure what is bought is used by a child who stays and learns. That is also where sustainability lessons reach the most children.

### 8. "Who would use the dashboard, and how?"

A ministry planner or a donor deciding where the next budget goes. They open the priority list, filter by region, click a country and see its three leaks, its group and the response that fits. Chad, for example, is a double leak with girls far behind, so the first spend is keeping girls in school through the move to secondary, not new classrooms. Every number on the page shows its source, and the whole pipeline is open on GitHub, so an analyst can rerun it when new data comes out.

### 9. "Is this feasible? What would it take to use it for real?"

The tool itself is cheap: it runs on public data and open code, and rebuilds in seconds. Three steps would make it operational. First, refresh it with the latest UNESCO and World Bank releases, which would also fill gaps such as Nigeria. Second, run it below country level with a ministry's own school data, so it points to districts and schools, not just countries. Third, add costs: what each response costs per child kept in school or per year of learning gained. The recommendations themselves are already being used. Chad, for instance, runs UNICEF cash grants to keep girls in school through the transition, which is the response our index points to.

### 10. "Where can I open the dashboard?"

At https://charlings.github.io/Eduleaks/dashboard/. It opens for anyone, with no sign-in, on a laptop or a phone, and it rebuilds every time we change the code. The first design, with the same data, calculations and wording, is still at https://charlings.github.io/Eduleaks/v1/ if a judge wants to compare. (Open both links before the pitch.)

## Rehearsals

### Time budget

The script says "about 5 minutes". Read at 140 words a minute, it runs about **5 min 53 s** since the team slide was added (#45). Ja carries almost half of it.

| Slide | Speaker | Words | At 140 wpm | Target |
|---|---|---|---|---|
| 1. EduLeaks | Charles | 44 | 0:19 | 0:15 |
| 2. Out of school, or not learning | Charles | 65 | 0:28 | 0:20 |
| 3. Sub-Saharan Africa going backwards | Charles | 44 | 0:19 | 0:20 |
| 4. The insight | Ja | 61 | 0:26 | 0:25 |
| 5. The Leak Index | Ja | 60 | 0:26 | 0:25 |
| 6. Four groups | Ja | 57 | 0:24 | 0:25 |
| 7. Gender gap both ways | Bona | 100 | 0:43 | 0:40 |
| 8. 2030 outlook | Ja | 61 | 0:26 | 0:25 |
| 9. SDG 12 playbook | Bona | 117 | 0:50 | 0:40 |
| 10. Built to be checked | Ja | 139 | 1:00 | 0:40 |
| 11. Meet Team EduLeaks | Charles | 33 | 0:14 | 0:10 |
| 12. Thank you | Charles | 43 | 0:18 | 0:15 |
| **Total** | | **824** | **5:53** | **5:00** |

By speaker: Charles about 1:38, Ja about 2:42, Bona about 1:33.

### Cuts that get back to 5 minutes (about 53 s), for the speakers to decide

- **Slide 10 (Ja), about 16 s:** drop "Across a thousand random weightings, eight countries… every time or nearly every time" (the fixed alternatives already make the point), and "Every number rebuilds from the raw data, with tests on every change", which repeats the sentence before it. Keep both as Q&A answers.
- **Slide 9 (Bona), about 10 s:** keep one example per side, e.g. Ghana scholarships and Peru laptops. The slide shows all four, and the rest are in Q&A answer 4.
- **Slide 7 (Bona), about 5 s:** say "girls trail in 13 countries, boys in 18" and drop "Across our data".
- **Slides 1 and 2 (Charles), about 5 s:** the opening and slide 2 both explain the leak. One of them can be shorter.
- **Slide 11 (Charles), about 5 s:** drop "Everything we did is in one shared repository, reviewed through pull requests." Slide 10 already says the numbers are tested and rebuilt.
- **Slide 9 (Bona), about 6 s more:** drop "And we're honest that the On-track recommendations rest on guidance, not impact studies." It is Q&A answer 6.
- **Slide 10 (Ja), about 7 s more, only if still over:** drop "I also rebuilt all 110 countries from the raw files with separate code: every value matched." It is in Ja's answer to "How do we know the numbers on your slides are right?"

### Log

| # | Date | Time taken | What to change |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
