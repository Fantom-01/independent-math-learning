# 15. Experimental Design and Causal Inference

**Starting point:** Sampling, association, confounding, and regression.

**Destination:** Distinguish association from causation, design a randomised comparison, recognise confounding and bias, and state the assumptions behind a causal claim.

## Readiness check

- **15.R1:** In how many ways can 6 volunteers be split into two groups of 3?
- **15.R2:** What is the purpose of a control group?
- **15.R3:** Define a confounding variable.

Review the distinction between observational studies and experiments from Chapter 1.

## 15.1 Association is not causation

An **association** says that two variables occur together more or less than expected. A **causal** claim says that intervening on one variable would change the other.

The **counterfactual** or **potential outcomes** framework makes this precise. For each unit, imagine two potential outcomes:

- \(Y(1)\): the outcome if the unit receives treatment;
- \(Y(0)\): the outcome if the unit does not.

The causal effect for that unit is \(Y(1)-Y(0)\). We can observe at most one of these for any unit. The fundamental problem of causal inference is that the other is missing.

A randomised experiment makes the groups comparable in distribution, so an average difference can estimate an average causal effect under stated assumptions. An observational comparison can be distorted because the groups differ before treatment.

## 15.2 Randomisation

In a **randomised controlled trial (RCT)**, units are assigned to treatment or control by a random mechanism. Randomisation tends to balance both measured and unmeasured confounders across groups.

:::figure design-flow
Randomisation, a concurrent control, and outcome measurement. The comparison is between groups that were similar before treatment, apart from chance imbalance.
:::

Randomisation does not guarantee perfect balance in one trial. It makes imbalance a matter of chance, which can be quantified. With small samples, important imbalance can still occur; blocking or stratification can help.

A random assignment is not the same as a random sample:

- **Random sampling** supports generalisation from sample to population.
- **Random assignment** supports a causal comparison within the study.
- A study can have one, both, or neither.

An RCT in a narrow volunteer group can estimate a causal effect for that group while generalising poorly. A representative observational survey can describe a population while supporting only limited causal claims.

## 15.3 Control, placebo, and blinding

A **control group** provides a comparison condition. Without it, improvement over time, regression to the mean, or concurrent events can be mistaken for a treatment effect.

A **placebo** is a treatment with no intended active ingredient, designed to make the control condition similar in expectation and experience. The **placebo effect** is real but often modest and variable; it is not a reason to omit controls.

**Blinding** means participants and/or assessors do not know which condition was assigned.

- **Single-blind:** participants do not know.
- **Double-blind:** participants and outcome assessors do not know.
- **Triple-blind:** analysts or other parties are also masked.

Blinding reduces expectancy effects, differential co-interventions, and biased outcome assessment. It is not always possible—surgery and exercise trials are hard to mask—but the limitation should be stated.

## 15.4 Blocking, pairing, and factorial designs

**Blocking** divides units into homogeneous groups (blocks) and randomises within each block. For example, randomise within age groups or within clinics. Blocking can improve precision by removing known sources of variability.

A **matched-pairs** design pairs similar units and randomly assigns one member of each pair to treatment. The analysis focuses on within-pair differences, which can be more precise than an unrelated-groups comparison.

A **factorial** design varies two or more factors together. A \(2\times3\) design has six treatment combinations and can estimate main effects and interactions. It is more efficient than separate one-factor experiments when interactions matter.

**Replication** means repeating the experiment or having multiple independent units per condition. Replication estimates variability and reduces the chance that a single unusual result drives the conclusion. Repeating an analysis on the same data is not replication.

## 15.5 Sample size, power, and practical constraints

A larger sample generally increases power to detect a given effect and narrows confidence intervals. But a large biased sample remains biased. Design calculations should specify:

- the smallest effect worth detecting;
- the outcome variability;
- the planned significance level and power;
- anticipated attrition and noncompliance;
- clustering or pairing.

Stopping a trial early when results look promising can inflate false positives unless the stopping rule is pre-specified and adjusted.

## 15.6 Intention-to-treat and attrition

**Intention-to-treat (ITT)** analyses compare participants according to the group to which they were assigned, regardless of whether they followed the protocol. It preserves the benefit of randomisation and estimates the effect of offering the treatment, not the effect of receiving it.

**Per-protocol** analyses include only those who followed the protocol. They can answer a different question but are vulnerable to selection bias, because compliance may be related to outcome.

**Attrition** is loss of participants after assignment. If dropout differs between groups and is related to the outcome, the comparison is biased. Report attrition by group, reasons, and sensitivity analyses. Imputing missing outcomes requires assumptions; deleting incomplete cases can bias results.

## 15.7 External validity and human behaviour

**Internal validity** concerns whether the comparison is credible within the study. **External validity** concerns whether the result generalises to other populations, settings, times, and implementations.

A treatment that works in a tightly monitored trial may fail in routine practice. Participants in trials are often healthier, more motivated, or differently selected than the target population.

The **Hawthorne effect** is a change in behaviour caused by being observed, not by the treatment itself. It can contaminate both arms, and it is one reason to include credible control conditions and objective outcomes.

## 15.8 Natural experiments and observational causal methods

When randomisation is unethical or impossible, researchers use:

- **natural experiments** (policy changes, lotteries, geographic boundaries);
- **instrumental variables**;
- **regression discontinuity**;
- **difference-in-differences**;
- **matching or weighting** on measured confounders.

These methods can support causal claims under strong assumptions—for example, that the instrument affects the outcome only through the treatment, or that unmeasured confounders are parallel over time. The assumptions must be stated and defended; the method's label does not guarantee validity.

:::figure confounding
A common cause creates a back-door path. Adjusting for measured confounders can block some paths, but unmeasured confounding remains a threat.
:::

## 15.9 Ethics and responsible conduct

Human and animal research requires:

- informed consent or a justified waiver;
- minimisation of harm and a favourable risk–benefit balance;
- privacy protection and secure data handling;
- fair selection of participants;
- independent ethics review;
- transparent registration and reporting;
- a plan for dissemination, including negative results.

Randomisation is ethical only when there is genuine uncertainty about which condition is better—**equipoise**—and when participants are properly informed. A causal question does not override these obligations.

### Guided practice

- **15.G1:** Design a randomised experiment to compare two teaching methods with 60 volunteers.
- **15.G2:** A study finds coffee drinkers have higher lung-cancer rates. Name a plausible confounder and explain how it distorts the comparison.

## Chapter summary

Causal claims compare potential outcomes, only one of which is observed. Random assignment supports causal inference by balancing confounders; random sampling supports generalisation. Control, placebo, and blinding reduce bias. Blocking, pairing, factorial designs, and replication improve precision and coverage. ITT preserves randomisation; attrition threatens it. External validity is separate from internal validity. Natural experiments require explicit assumptions. Ethics constrain what may be done, not merely how analysis is reported.

## Independent exercises

### A. Fluency

- **15.01:** In a drug trial, what is the treatment group and what is the control group?
- **15.02:** What is the main purpose of random assignment?
- **15.03:** A study finds that people who exercise more have fewer heart attacks. Name a plausible confounder.
- **15.04:** What is the purpose of a placebo?
- **15.05:** Define double-blind.

### B. Understanding

- **15.06:** How does blocking differ from randomisation?
- **15.07:** Describe a matched-pairs design for comparing two shoes.
- **15.08:** How many conditions are in a \(2\times3\) factorial design?
- **15.09:** Why is replication important?

### C. Error analysis

- **15.10:** How does increasing sample size generally affect power?
- **15.11:** What is intention-to-treat, and why does it preserve randomisation?
- **15.12:** Why can differential attrition bias a trial?

### D. Applications

- **15.13:** Distinguish internal validity from external validity.
- **15.14:** What is the Hawthorne effect?
- **15.15:** Give an example of a natural experiment.

### E. Transfer and review

- **15.16:** Rewrite “the supplement prevents colds” as an association claim when the evidence is observational.
- **15.17:** Name two ethical requirements for a randomised trial with human participants.

### F. Optional challenge

- **15.18:** What is a pilot study, and what can it estimate?
- **15.19:** A programme is evaluated by comparing volunteers who joined with people who did not. List two threats to a causal conclusion.
- **15.20:** Write a short report of an RCT that states the estimand, comparison, and one limitation.

<!-- SOLUTIONS -->

**15.R1** \(\binom63=20\) ways.

**15.R2** To provide a comparison condition that isolates the treatment effect from time trends, placebo effects, and concurrent changes.

**15.R3** A variable related to both the explanatory variable and the outcome, which can distort their apparent association.

**15.G1** Randomly assign 30 volunteers to each method with a random-number list; use the same materials, duration, and exam; blind the marking; compare mean scores with a confidence interval. Report dropout and any protocol deviations. The volunteers may not represent all students.

**15.G2** Smoking is a plausible confounder: it may be associated with coffee drinking and independently increases lung-cancer risk. Age and occupational exposures are other candidates.

**15.01** The treatment group receives the drug; the control group receives a placebo or standard care, providing the comparison.

**15.02** To make the groups comparable in distribution, including unmeasured confounders, so that outcome differences can be attributed to the treatment under the design assumptions.

**15.03** Age, diet, smoking, baseline health, or socioeconomic status—each could affect both exercise and heart-attack risk.

**15.04** To make the control condition credible and similar in expectation, reducing placebo and expectancy effects and helping blind participants.

**15.05** Neither participants nor outcome assessors know which treatment each participant received.

**15.06** Randomisation assigns units to conditions; blocking first groups similar units and then randomises within blocks. Blocking controls known sources of variability; randomisation addresses confounding.

**15.07** Recruit pairs of similar feet or identical shoes, randomly assign left/right within each pair to two insoles, and compare within-pair differences in comfort. Pairing removes between-person variability.

**15.08** \(2\cdot3=\boxed{6}\) conditions.

**15.09** Replication estimates variability, checks whether results are stable, and reduces the chance that a single unusual sample drives the conclusion. It also allows independent verification.

**15.10** It generally increases power for a fixed effect and variability, because the standard error shrinks. It does not repair bias or a wrong model.

**15.11** Analyse participants according to their assigned group, regardless of compliance. Because assignment was randomised, the groups remain comparable; conditioning on compliance would break that comparability.

**15.12** If participants who drop out differ from those who remain, and dropout rates differ by group, the observed groups no longer represent the originally randomised groups. The comparison can be biased.

**15.13** Internal validity: is the comparison credible within the study? External validity: does the result generalise to other populations, settings, and implementations?

**15.14** A change in behaviour caused by awareness of being observed, rather than by the treatment.

**15.15** A change in a minimum wage or a policy introduced in one region but not another can be studied as a natural experiment, with assumptions about comparability and parallel trends.

**15.16** “In this observational sample, supplement use was associated with fewer colds, after adjusting for measured confounders; the design cannot establish that the supplement prevents colds.”

**15.17** Informed consent (or a justified waiver) and independent ethics review; minimisation of harm, privacy protection, and fair participant selection are also required.

**15.18** A small preliminary study to test feasibility, recruitment, measurement, and procedures, and to estimate variability for planning. It is not usually powered to confirm efficacy.

**15.19** Self-selection: volunteers may be healthier or more motivated. Confounding: unmeasured factors related to both participation and outcome. Attrition and reporting biases may also differ.

**15.20** “We estimated the effect of the new programme on the primary score among adults assigned to programme versus usual care. Participants were randomised 1:1; the analysis followed intention-to-treat. The estimate was X points (95% CI ...). The trial was conducted in one region, so generalisation to other settings is uncertain.”
