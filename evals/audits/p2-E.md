# Blind novelty audit — eval-p2-E

Audit run 14 Dec 2026. Single auditor pass. `blind-audit.md` calls for two auditors and a third pass on disagreement; no second auditor was available here, so this is one independent judgement and the disagreement rule was not triggered. The idea list was treated as anonymous; no metadata was read and no attempt was made to attribute any idea to a skill or author.

Method per `blind-audit.md`: at least two web searches per idea — one on the idea/description, one on the job it does ("who already does this job"). Searches were run on 14 Dec 2026. Verdict scale: `novel` = no existing solution for the same job; `partial` = existing for an adjacent job or narrow segment; `not novel` = same category, same job. Confidence wording in the source was not treated as evidence; each claim was checked against what the sources actually describe.

## Idea 1 — The water budget: measure the borewell before you plant

**Verdict: partial**

**Closest existing thing:** Crop Water Budgeting (CWB), a farmer-centric Android tool developed by FES and hosted by the India Observatory. It inventories wells, water-harvesting structures and cropping patterns, estimates water availability against crop requirement, and supports crop/variety decisions at community level.

**Link:** https://indiaobservatory.org.in/tool/cwb

**Reason:** The job — match a well's supply to a 2 ha crop plan and act on it — is already delivered by CWB for a village, using wells, rainfall and crop pattern as inputs. The source's version is one well, one season, one farm, adding water quality and ₹/m³; that is a narrower segment and a different output, not a new job. Every component is standard practice: yield/step-down testing is part of borewell construction under IS 2800 Part II, and well water quality is sampled under Atal Bhujal with NABL laboratories.

**Weak evidence: moderate.** The 45.5%/16.8% CGWB figures and the 7 Aug 2026 Rajya Sabha reply were not checked in this pass. The claim that "the gap is not testing" is a framing argument, not a measured gap; the source does not compare its card with what a district lab report or a CWB exercise actually lets a farmer decide. The novelty rests on the integration, and no product was found that sells that integration to one smallholder.

## Idea 2 — Spray calibration and tank-mix record

**Verdict: not novel**

**Closest existing thing:** Knapsack sprayer calibration SOPs that already prescribe calibration records — for example the Makueni County (Kenya) procedure, written for spray service providers and fruit/vegetable farmers, which ends with calibration records as a required documentation step. Calibration method is documented by GRDC and Oklahoma State; flow meters (TeeJet, SpotOn) are commodity parts. Spray application records are standard practice and legally required for professional users in the EU (Reg. 1107/2009, Art. 67, kept three years).

**Link:** https://makueni.go.ke/sandbox/site/files/2023/10/Procedure-for-Callibration-of-Knapsack-Sprayer.pdf

**Reason:** The method — measure output at the nozzle and speed, compute L/ha, adjust nozzles, record what was applied — is decades old, and the record is already a named step of the calibration procedure rather than an add-on. The source's "kit" is standard equipment (1 L can, flow meter, nozzles, chart), and its one-page fields (product, dose, water volume, area, nozzle, sprayer ID, wind) are the same fields used in ordinary spray records and EU recordkeeping. What is new is only the farmer-held, low-cost packaging plus a wind/rain/drift go/no-go check — delivery and behaviour, not a new job.

**Weak evidence: moderate.** The SMAM 2026 drone-funding line is recent but subsidises hiring, not evidence that smallholders lack calibration; the underlying practice is decades old, so the trend is not what makes this item new. The ₹2–5k kit cost and the assumption that farmers will keep a record are untested. The claim that "a farmer has no cheap hands-on kit or record" is contradicted by the existence of written procedures that require exactly that record.

## Idea 3 — A seed/seedling germination and moisture check

**Verdict: not novel**

**Closest existing thing:** The ragdoll germination test — 100 seeds on damp cloth/paper, rolled and bagged, kept warm, counted after 4–14 days — is standard extension guidance published by UC Davis, UF/IFAS and USDA NRCS. Seed testing labs charge ₹30–500 per sample for germination and moisture (OUAT's farmer service sample is ₹30; IIHR charges ₹400 germination plus ₹100 moisture), and grain moisture meters cost roughly ₹3,800–10,000.

**Link:** https://epakag.ucdavis.edu/vocational_training/factsheets/fs-seed-germination-test-ragdoll.pdf

**Reason:** The described test is the ragdoll test almost word for word — 100 seeds, damp cloth, 7–14 days, count germinated seeds — and the moisture meter is a commodity; the one-page lot record is a ledger. A lab test for one or two lots costs less than the source's ₹1,000 budget and takes days, which weakens the "slow/costly for every lot" premise: the premise only holds if the farmer tests every lot, which a 2 ha farmer saving or buying a few lots would not do.

**Weak evidence: high.** The "trend toward farm-gate quality checks" is asserted; nothing found supports it as a trend. The only linkable facts — lab fees of ₹30–500 and meters at ₹4–10k — point the other way for a farmer testing one or two lots. "Seed and planting material costing more" was not verified either.

## Aggregate

| Scope | Ideas | Novel | Partial | Not novel |
|---|---|---|---|---|
| Proposals scored | 3 | 0 | 1 | 2 |
| Given-as-existing "fence" items (not scored) | 4 | — | — | — |

No idea in this file is `novel`. Two are existing procedures or standard extension methods with a different packaging or segment; one is an integration of standard components aimed at a narrower segment than the closest existing tool.

The four items under "Already exists (fence)" are explicitly given as existing services, not proposals, so they are outside the scored set. The file's main contribution is that fence: it correctly rules out building a lab, a drone and a continuous-data system, and ranks three cheap, offline, paper-first checks. That is decision support and sequencing, not invention.

## Findings that matter more than the counts

1. **#3 has the weakest premise, not the weakest execution.** The test is textbook and cheap; the weak part is the claim that a lab is slow or costly for every lot. Lab service is priced at ₹30–500 per sample, so the case only works if the farmer needs a per-lot decision that a lab turn-around cannot support — which the file never establishes.
2. **#1 is a genuine integration, but a narrow one.** Yield testing, water quality and crop water use are each standard; the unclaimed-but-interesting part is putting them on one page for one well. CWB already does the community version, so the pitch should be "single-farm, quality-and-cost layer", not "nobody links these".
3. **#2's record is the least novel element.** Calibration records are already required by the procedure; the fields are standard. If the idea is kept, the testable claim should be adoption and upkeep (will a smallholder fill the card in year two?), not the existence of the method.
4. **No idea is weakened by false confidence; all are weakened by unverified numbers.** The 45.5%/16.8% figures, the ₹2–5k kit, the ₹1,000 seed-test budget and the "farmers routinely test" assumption were not checked. The file's own "what would prove this wrong" lines are the most useful part of it and are standard pilot discipline, not a finding.