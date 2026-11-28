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

### "Why is Nigeria missing?"

The datasets have no out-of-school figures for Nigeria and no secondary enrolment for any year, so it cannot be scored. Its 2020 LAYS (5.04) is a copy of 2018.

### "Are 37 Double-leak countries the full picture?"

No, it is a lower bound. 64 countries have LAYS but no primary and secondary enrolment pair from 2010 on. 24 of them have 2020 LAYS below 7, including Nigeria, DR Congo, Uganda and Bangladesh.

## Charles: problem, solution and close

### 7. "Why is this an SDG 12 problem and not just an SDG 4 problem?"

Because the waste is real resources. Every classroom, textbook and device bought for a child who then leaves before secondary school, or sits in class without learning, is consumption that produces nothing. Across 110 countries, drop-off before secondary and low learning go together (correlation −0.81), so the same countries waste twice. SDG 12 asks us to get more out of what we already use; in education that means making sure what is bought is used by a child who stays and learns. That is also where sustainability lessons reach the most children.

### 8. "Who would use the dashboard, and how?"

A ministry planner or a donor deciding where the next budget goes. They open the priority list, filter by region, click a country and see its three leaks, its group and the response that fits. Chad, for example, is a double leak with girls far behind, so the first spend is keeping girls in school through the move to secondary, not new classrooms. Every number on the page shows its source, and the whole pipeline is open on GitHub, so an analyst can rerun it when new data comes out.

### 9. "Is this feasible? What would it take to use it for real?"

The tool itself is cheap: it runs on public data and open code, and rebuilds in seconds. Three steps would make it operational. First, refresh it with the latest UNESCO and World Bank releases, which would also fill gaps such as Nigeria. Second, run it below country level with a ministry's own school data, so it points to districts and schools, not just countries. Third, add costs: what each response costs per child kept in school or per year of learning gained. The recommendations themselves are already being used. Chad, for instance, runs UNICEF cash grants to keep girls in school through the transition, which is the response our index points to.

## Rehearsals

| # | Date | Time taken | What to change |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
