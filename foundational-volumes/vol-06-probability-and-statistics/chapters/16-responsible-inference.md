# 16. Responsible Inference and Statistical Computing

**Starting point:** The full sequence: data, probability, models, inference, regression, and design.

**Destination:** Use simulation and computation without confusing them with evidence, communicate uncertainty honestly, recognise selective and biased reporting, and conduct a reproducible, ethically aware analysis.

## Readiness check

- **16.R1:** What does a random seed do in a simulation?
- **16.R2:** A simulation repeats an experiment 1,000 times and records 350 successes. Estimate the success probability.
- **16.R3:** Why is a simulation not an exact mathematical proof?

Review the simulation examples from earlier chapters.

## 16.1 A reproducible analysis workflow

A defensible analysis is more than a final number. A useful workflow:

1. **State the question and estimand.** What population, outcome, comparison, and time horizon?
2. **Document the data source and selection.** Who is included, who is missing, and how were variables measured?
3. **Write a analysis plan.** Primary outcome, model, exclusions, and sensitivity analyses.
4. **Inspect the data before modelling.** Types, ranges, duplicates, missingness, and impossible values.
5. **Fit and check.** Residuals, assumptions, influence, and calibration.
6. **Quantify uncertainty.** Standard errors, intervals, or posterior intervals.
7. **Run sensitivity analyses.** What changes if a questionable choice is altered?
8. **Report honestly.** Include limitations, negative results, and deviations from the plan.

The order matters. Choosing the model after seeing which result is significant turns confirmation into exploration.

## 16.2 Simulation as a model calculator

A simulation has four ingredients:

- a **model** with stated parameters;
- a **random mechanism** or pseudo-random generator;
- a **summarisation rule** (mean, proportion, interval coverage, etc.);
- a **repetition count** \(B\).

:::figure simulation-loop
Simulation generates synthetic data from a model, summarises it, and repeats. It shows what the model implies; it does not establish that the model is true.
:::

For a Bernoulli simulation with true \(p=0.3\) and \(B=10{,}000\), the estimated probability \(\hat p\) has Monte Carlo standard error approximately

\[
\sqrt{\frac{p(1-p)}{B}}
=\sqrt{\frac{0.3(0.7)}{10{,}000}}
\approx0.0046.
\]

The estimate is therefore uncertain at the fourth decimal place, even though the computer reports many digits. More repetitions reduce Monte Carlo error, but they do not remove model error or bias.

A **seed** sets the pseudo-random sequence. It makes a run reproducible; it does not make the sample representative of reality. Different seeds should give similar answers within Monte Carlo error if \(B\) is large and the model is fixed.

## 16.3 Exact calculation, simulation, and reality

Three different things are often confused:

1. **Exact calculation:** solve the model analytically. For a fair coin, \(P(HH)=1/4\).
2. **Simulation:** approximate the model by repeated random draws. It has Monte Carlo error.
3. **Empirical data:** observe the real world. It has sampling, measurement, and design limitations.

A simulation can check an exact calculation or explore a model too complex for a formula. It cannot tell you whether the model matches reality. Empirical data can test a model, but only within the study's design and measurement limits.

## 16.4 Exploratory and confirmatory analysis

**Exploratory analysis** generates hypotheses. **Confirmatory analysis** tests pre-specified hypotheses. Both are legitimate, but they must be labelled.

Problems arise when exploration is presented as confirmation:

- testing many outcomes and reporting the significant one;
- choosing subgroups after seeing the data;
- changing the outcome or model until \(p<0.05\);
- stopping when the result looks favourable;
- excluding observations using a rule invented after inspection.

This is **p-hacking** or the **garden of forking paths**. The p-value no longer has its nominal meaning because the reported analysis was selected from many possibilities.

:::figure p-curve
Selective reporting distorts the distribution of reported p-values. A literature dominated by just-significant results is a warning sign, not proof of a real effect.
:::

A pre-analysis plan, registered report, or clear separation between exploration and confirmation reduces the problem. It does not eliminate it; deviations must be reported.

## 16.5 Publication and reporting bias

**Publication bias** occurs when studies with significant or favourable results are more likely to be published, cited, or submitted. The published literature can then overstate effects.

**Selective outcome reporting** occurs within a study: several outcomes are measured, but only the favourable ones are reported. **Spin** is a related problem in abstracts and press releases.

Funnel plots, trial registries, and meta-analytic methods can detect or adjust for some biases, but none is a complete remedy. The most important safeguard is transparency before and after the analysis.

## 16.6 Frequentist and Bayesian reasoning

Frequentist inference treats parameters as fixed and evaluates procedures by their long-run behaviour: coverage, Type I error, power.

Bayesian inference treats parameters as having a prior distribution and updates it to a posterior using the likelihood:

\[
p(\theta\mid\text{data})\propto p(\theta)p(\text{data}\mid\theta).
\]

It can answer questions such as “what is the posterior probability that the effect is positive?” under the model and prior. That is not the same as a p-value or a frequentist confidence interval.

The prior is an assumption. A vague prior is not the same as no assumption, and a prior can matter when data are sparse. **Prior sensitivity analysis** refits under several reasonable priors and reports how conclusions change.

Neither framework is universally superior. The question, the design, and the audience determine which is appropriate. Mixing interpretations—using a confidence interval as if it were a posterior interval—is a common error.

## 16.7 Prediction, explanation, and algorithmic fairness

A model can predict well without explaining causation. A spam filter may predict accurately from word frequencies; that does not mean those words cause spam.

Predictive models require:

- validation on data not used for fitting;
- performance measures appropriate to the decision;
- calibration, not only discrimination;
- stability under distribution shift;
- monitoring after deployment.

**Algorithmic bias** can arise from biased training data, proxy variables, label choices, and feedback loops. A model that predicts credit risk from postcode may reproduce historical discrimination. Removing a sensitive variable is not enough if correlated proxies remain.

**Data privacy** requires more than deleting names. Small groups, linkage with other data sets, and model memorisation can reveal individuals. Collect only what is needed, secure it, and assess re-identification risk.

## 16.8 Missing data and sensitivity

Missingness can be:

- **missing completely at random (MCAR):** unrelated to any variable;
- **missing at random (MAR):** related to observed variables but not to the missing value after conditioning;
- **missing not at random (MNAR):** related to the unobserved value itself.

Complete-case analysis can bias results unless missingness is MCAR and the loss is small. Multiple imputation and model-based methods can help under MAR, but they rely on assumptions. Report the amount and pattern of missingness, and run sensitivity analyses.

## 16.9 Auditing a causal claim

Ask:

1. What is the estimated causal effect, in units?
2. What is the comparison, and who is in each group?
3. Was assignment randomised? If not, what confounders are measured?
4. What unmeasured confounders remain plausible?
5. Does the timing support the claimed direction?
6. Is there a dose–response or replication across designs?
7. Do sensitivity analyses change the conclusion?
8. Does the claim generalise beyond the study population?

A causal claim without these answers is at best a hypothesis.

## 16.10 Reproducibility and reporting

A reproducible analysis records:

- data version and source;
- code and software versions;
- random seeds;
- exclusions and transformations;
- model specification and sensitivity analyses;
- the exact output behind each reported number.

A **pre-registration** states hypotheses and analyses before data collection or analysis. It reduces, but does not eliminate, selective reporting. A **registered report** adds peer review before the results are known.

A report should distinguish:

- what was planned versus exploratory;
- statistical significance versus practical importance;
- association versus causation;
- the study population versus the target population;
- what is known versus what is assumed.

### Guided practice

- **16.G1:** Design a simulation to check whether a die is fair. State the model, repetitions, summary, and seed policy.
- **16.G2:** A simulation of 10,000 rolls gives face proportions close to \(1/6\). Interpret the result and its limits.

## Chapter summary

Simulation is a model calculator with Monte Carlo error, not evidence about reality. Reproducibility requires documented data, code, seeds, and choices. Exploratory and confirmatory analyses must be distinguished. Publication and selective reporting bias distort the literature. Frequentist and Bayesian inferences answer different questions and rest on different assumptions. Prediction, explanation, fairness, privacy, and missing data each require explicit treatment. Causal and general claims need design and sensitivity analysis, not only a small p-value.

## Independent exercises

### A. Fluency

- **16.01:** List the four ingredients of a simulation.
- **16.02:** For \(B=1{,}000\) and estimated \(p=0.3\), compute the approximate Monte Carlo SE.
- **16.03:** What is the purpose of a random seed?
- **16.04:** Name three items that should be recorded for reproducibility.
- **16.05:** Define p-hacking in one sentence.

### B. Understanding

- **16.06:** What is selective outcome reporting?
- **16.07:** What is publication bias?
- **16.08:** Why must a model's assumptions be stated even if the fit looks good?
- **16.09:** Rewrite “the result is significant, so the effect is large” to communicate uncertainty and effect size.

### C. Error analysis

- **16.10:** State one key difference between a frequentist confidence interval and a Bayesian credible interval.
- **16.11:** What is prior sensitivity analysis?
- **16.12:** How can an algorithm be biased even if a sensitive variable is removed?

### D. Applications

- **16.13:** Why is deleting names not sufficient for anonymisation?
- **16.14:** Distinguish MCAR, MAR, and MNAR in one sentence each.
- **16.15:** List three questions to ask before accepting a causal claim.

### E. Transfer and review

- **16.16:** Distinguish a confidence interval for a mean response from a prediction interval for an individual observation.
- **16.17:** Why can a literature of significant results overstate effects?

### F. Optional challenge

- **16.18:** What is pre-registration, and what does it not guarantee?
- **16.19:** Write five items for a statistical report checklist.
- **16.20:** A company reports that its model “predicts employee performance with 90% accuracy.” List four questions you would ask before using it for hiring.

<!-- SOLUTIONS -->

**16.R1** It fixes the pseudo-random sequence so the simulation can be reproduced.

**16.R2** \(350/1{,}000=\boxed{0.35}\).

**16.R3** Simulation approximates a model by random sampling; it has Monte Carlo error and depends on the assumed model. It does not prove a general mathematical statement or establish that the model is true.

**16.G1** Specify a fair die model, generate many rolls with a fixed seed, count each face, compare relative frequencies with \(1/6\), and report Monte Carlo uncertainty. Repeating with different seeds checks stability.

**16.G2** The simulated proportions should be close to \(1/6\), with deviations consistent with Monte Carlo error. A large systematic deviation suggests a coding error or a non-fair model, not a proof about a physical die unless the model is meant to describe it.

**16.01** Model and parameters; random mechanism; summarisation rule; number of repetitions.

**16.02** \(\sqrt{0.3(0.7)/1000}=\sqrt{0.00021}\approx\boxed{0.0145}\).

**16.03** To make the pseudo-random results reproducible and allow debugging or verification.

**16.04** Data version/source, code, software versions, random seeds, exclusion rules, model specification, and outputs. Any three.

**16.05** Trying many analyses, subgroups, or stopping rules and reporting only those that produce a small p-value, without disclosing the selection.

**16.06** Measuring several outcomes but reporting only the favourable ones, so the reported p-value does not reflect the selection.

**16.07** The tendency for significant or favourable studies to be published or cited more often, making the published literature overrepresent positive results.

**16.08** A good fit does not prove the assumptions or the causal structure. Predictions and inferences can fail under different data, and unmeasured confounding or distribution shift may remain.

**16.09** “The estimated effect was X units (95% CI ...), which is statistically significant but should be judged against the practical importance threshold of Y.” Replace X and Y with the actual values.

**16.10** A confidence interval has coverage over repeated samples; a credible interval has posterior probability given a prior and model. They answer different questions.

**16.11** Refitting the Bayesian model under several reasonable priors and reporting whether conclusions change.

**16.12** Correlated proxy variables can carry the same information. For example, postcode may proxy for race or income even if race is excluded. Training labels and historical decisions can also encode bias.

**16.13** Individuals can be re-identified by combining small groups, timestamps, locations, or linking with other data sets. Model outputs can also memorise rare records.

**16.14** MCAR: missingness is unrelated to any variable. MAR: missingness depends on observed variables but not on the missing value after conditioning. MNAR: missingness depends on the unobserved value itself.

**16.15** What is the comparison and assignment mechanism? What confounders are measured, and which remain unmeasured? Does the timing, dose–response, and replication support the claimed direction? Any three.

**16.16** A confidence interval for the mean response describes uncertainty about the average \(y\) at a given \(x\). A prediction interval describes uncertainty for one new individual and is wider because it includes individual variation.

**16.17** Significant results are more likely to be published, and selective analyses are more likely to be reported. The literature is a selected sample, not all conducted studies.

**16.18** Pre-registration records hypotheses, outcomes, and analyses before results are known. It reduces selective reporting but does not guarantee good design, correct analysis, or honest reporting; deviations can still occur.

**16.19** Question and estimand; data source and exclusions; model and assumptions; effect size and uncertainty; exploratory versus confirmatory; limitations and sensitivity analyses. Any five.

**16.20** What is the outcome, and how was “performance” measured? Who is in the training data, and does it represent the hiring population? What is the validation design, and does accuracy hold across groups? How is the model used in decisions, and what appeal or oversight exists? Also: what proxies remain, and how is privacy protected?
