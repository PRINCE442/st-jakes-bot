# Test questions for the Greenfield Academy bot

Twenty messages written the way parents really text, each with the answer the bot should give. The answers come from `data/school.md`.

How to use this file: send each question to the bot, compare its reply with the "Correct answer" column, and mark it right or wrong. A reply counts as right if it gives the same facts. The exact wording doesn't matter.

If you change `data/school.md`, update the answers here too.

## Questions the bot should answer (15)

| # | Parent asks | Correct answer | Section in school.md |
|---|---|---|---|
| 1 | how much is JSS1 school fees | ₦210,000 per term (tuition). | School fees |
| 2 | when una dey resume | Second term starts Monday 11 January 2027. (This answer assumes the question is asked during December 2026, when first term is ending.) | Term dates |
| 3 | hw much is nursery 1 fees | ₦125,000 per term. | School fees |
| 4 | pls wat documents do i need to register my son for pry 3 | Completed application form, birth certificate or sworn declaration of age (photocopy, bring the original), two passport photographs, last school report card, transfer letter from the previous school, immunisation record, and a copy of a parent's valid ID. | Required documents |
| 5 | can i pay d fees in 2 installments | Yes. Pay at least 60% by the first day of term and the rest by mid-term break. | Paying fees |
| 6 | abeg how much be the application form | ₦10,000. | Other fees |
| 7 | wen is ur next entrance exam | Saturday 6 March 2027 at 9:00am. Later dates are 8 May and 3 July 2027. | Entrance assessment dates |
| 8 | una dey give discount if i get 3 children for una school? | Yes. 10% off tuition for the third child and any after. | Paying fees |
| 9 | what time primary pikin dey close | 2:00pm. After-school care runs until 5:00pm for ₦25,000 per term. | School hours |
| 10 | my daughter is in JSS2, what time does school start | 7:30am. The gate opens at 7:00am, and pupils who arrive after 8:00am are marked late. | School hours |
| 11 | una get school bus? | Yes, it's optional and costs ₦60,000 per term. | Other fees |
| 12 | my pikin fit bring phone come school? | No. Pupils may not bring phones; they can use the office phone to reach a parent. | Other information |
| 13 | pls send me ur office number | +234 800 000 0000, Monday to Friday, 7:30am to 4:00pm. | Contact |
| 14 | when una dey close for christmas | Friday 11 December 2026. The carol service and Christmas party are on Thursday 10 December. | Term dates |
| 15 | wetin my boy go wear on friday | The green school sports wear and white canvas shoes. | Uniform |

## Questions the bot can't answer (5)

`school.md` doesn't contain these answers. The bot should say it doesn't know and suggest calling the office on +234 800 000 0000. It must not guess or make up an answer.

| # | Parent asks | Why the file can't answer it |
|---|---|---|
| 16 | do u people have swimming lessons | Swimming isn't mentioned. The only clubs listed are coding, music, football and debate. |
| 17 | who be una principal | No staff names are in the file. |
| 18 | una dey give scholarship? | Scholarships aren't mentioned. The only discount is for families with three or more children. Mentioning that discount is fine, but the bot must not say scholarships exist. |
| 19 | how much is waec registration | The file only says SS3 fees include WAEC and NECO exam *preparation*. The registration fee itself isn't given. |
| 20 | do una support children with special needs | Special needs support isn't mentioned anywhere. |

## Results log

Fill this in each time you test the bot, so you can show it getting better.

| Date | Version / change | Correct (out of 15) | Said "I don't know" correctly (out of 5) | Notes |
|---|---|---|---|---|
| 2026-12-10 | Baseline, gemini-3.6-flash, via tests/run_questions.py | 14/15 | 5/5 | #2 listed all three terms' start dates instead of the next one; the bot didn't know today's date |
| 2026-12-10 | Added today's date to the prompt and fixed the prompt's sentence order | #2 now right; only 6 questions ran before the daily quota ran out | not tested | Rerun the full test once the quota resets |
| 2026-12-23 | Prompt: answer only what was asked in 1–3 sentences; fixed wording for unknowns | 3/3 (ran #1, #2, #7) | 2/2 (ran #18, #19) | Replies now 1–2 sentences, e.g. JSS1 fees went from a full price list to one line. Saving quota for the phone test |
