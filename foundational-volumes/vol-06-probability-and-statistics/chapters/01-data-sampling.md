# 1. Data, Variables, and Sampling

**Starting point:** Arithmetic, percentages, simple tables, and the idea of a set.

**Destination:** Describe a data set precisely, classify variables, distinguish a population from a sample, and recognise how a sampling method can distort a conclusion.

## Readiness check

- **1.R1:** Is “number of pets in a household” a categorical or quantitative variable? Is it discrete or continuous?
- **1.R2:** A researcher measures the mean height of 40 randomly selected students to estimate the mean height of all 3,000 students. Identify the population, sample, parameter, and statistic.
- **1.R3:** Calculate the mean of \(4,6,8,10\).

Review percentages, averages, and set notation if these are unfamiliar.

## 1.1 Cases, variables, and a data table

A data set is not just a pile of numbers. It records **cases** (also called units, individuals, or observations) and **variables** measured on those cases.

In a table, each row usually represents one case and each column one variable. A row might be a person, a school, a day, or a single computer session. The case definition matters: “average waiting time” computed per customer is not the same quantity as average waiting time computed per day.

:::figure data-table
A rectangular data table stores cases in rows and variables in columns. The column headings are part of the data definition, not decoration.
:::

A value such as `34` has no meaning until its variable, unit, and coding are known. Is 34 an age in years, a count of employees, or a code for a category? **Metadata**—variable names, units, allowed values, missing-value codes, and collection method—is part of the data. A table without metadata can be arithmetically valid and scientifically useless.

Two common data shapes deserve names:

- **Wide data:** one row per case, one column per variable. This is the usual table for a cross-sectional study.
- **Long data:** one row per case-and-measurement, with columns identifying the case, the variable, and the value. Repeated measurements are often stored this way.

The shape affects computation. Counting rows in wide data counts cases; counting rows in long data counts measurements.

## 1.2 Types of variables

A **categorical** variable records labels or groups. A **quantitative** variable records a numerical amount for which arithmetic is meaningful.

Categorical variables split into:

- **Nominal:** categories with no natural order, such as blood type, city, or treatment group.
- **Ordinal:** categories with a meaningful order but not necessarily equal spacing, such as a pain rating of mild, moderate, severe.

Quantitative variables split into:

- **Discrete:** separate values, usually counts, such as the number of children or the number of failures.
- **Continuous:** values on a continuum, at least in principle, such as height, time, or temperature.

These labels describe the variable in context, not the way it happens to be stored. A hospital record may store sex as 0/1, but the variable is categorical. A rating stored as 1–5 may be ordinal, and treating it as continuous requires an additional modelling assumption.

:::figure variable-types
Categorical and quantitative describe the values; explanatory and response describe the role in a question. The two classifications answer different questions.
:::

A variable can also play a **role** in a study:

- The **explanatory variable** is proposed as a possible input, cause, or predictor.
- The **response variable** is the outcome being studied.
- A **confounding variable** is related to both and can distort the apparent relationship.
- A **lurking variable** is an unobserved variable that may explain part of an association.

Roles are not permanent properties. Age can be explanatory in a study of blood pressure and a response in a study of diet. A well-posed question states the roles before the analysis.

### Worked example: classify before calculating

A clinic records four variables for each patient:

1. age in completed years;
2. blood type (A, B, AB, O);
3. pain score from 1 to 5;
4. number of previous visits.

Age is quantitative continuous in principle, though recorded in whole years. Blood type is nominal categorical. Pain score is ordinal categorical unless a model justifies treating the spacing as equal. Previous visits is quantitative discrete.

If the clinic asks whether older patients report higher pain scores, age is explanatory and pain score is response. The classification does not tell us whether age causes pain; it only organises the measurement.

## 1.3 Populations, samples, parameters, and statistics

The **population** is the complete set about which we want to learn. It may be concrete (all 3,000 students at a college) or hypothetical (all future runs of a manufacturing process). The **sample** is the subset we actually observe.

A **parameter** is a numerical summary of the population: the population mean \(\mu\), the population proportion \(p\), or the population standard deviation \(\sigma\). Parameters are usually unknown. A **statistic** is a numerical summary of a sample: the sample mean \(\bar x\), the sample proportion \(\hat p\), or the sample standard deviation \(s\).

The Greek/Latin convention is a useful reminder, not a law. Some books use different symbols. What matters is whether the quantity describes the whole population or only the observed sample.

A **census** attempts to measure every member of the population. It can still contain measurement error, nonresponse, and coverage problems. A sample is not automatically worse: a well-designed sample can be more accurate than a badly conducted census.

### Sampling variability

If two different random samples are drawn from the same population, their statistics usually differ. This is **sampling variability**, not necessarily a mistake. Statistical inference begins with the question: how much would a statistic vary under repeated sampling?

A **sampling distribution** is the probability distribution of a statistic over repeated samples. It is the bridge from a single observed sample to a statement with uncertainty. Chapters 10–12 develop it.

## 1.4 How samples are selected

A **simple random sample (SRS)** of size \(n\) gives every set of \(n\) distinct population members the same chance of selection. It requires a sampling frame: a list of population members from which to draw.

A **stratified sample** divides the population into groups (strata) and samples within each stratum, often in proportion to stratum size. It can guarantee representation of each group and reduce variability when strata are internally similar.

A **cluster sample** divides the population into groups (clusters), randomly selects clusters, and then observes members within selected clusters. It is useful when a complete list of individuals is unavailable but a list of groups exists. Cluster sampling usually loses precision relative to an SRS of the same size because members of a cluster may be similar.

A **systematic sample** selects every \(k\)th member from a list after a random start. It is simple to operate but can fail badly if the list has a periodic pattern matching \(k\).

:::figure sampling-methods
Simple random, stratified, and cluster samples all use randomness, but they choose different units. The label alone does not guarantee freedom from bias.
:::

A **convenience sample** selects whoever is easy to reach. A **voluntary response sample** relies on people choosing to participate. Both can produce large samples with severe bias, because the selection mechanism is related to the variables being studied.

The mode of selection matters more than the sample size for representativeness. A million self-selected responses can be less informative about a population than a carefully drawn sample of a thousand.

## 1.5 Bias in the data-collection process

**Bias** is a systematic tendency for a statistic to differ from the population quantity in a particular direction. Random variability shrinks with sample size; bias does not necessarily shrink.

Common sources:

- **Undercoverage:** some population members have no chance of selection. A telephone survey that excludes people without telephones undercovers them.
- **Nonresponse:** selected people do not respond, and responders differ from nonresponders. A 20% response rate is not automatically fatal, but it demands evidence about who is missing.
- **Voluntary response:** participation is self-selected, often attracting strongly opinionated people.
- **Response bias:** questions, interviewers, or social pressure distort answers. People may underreport sensitive behaviour.
- **Wording effects:** leading or ambiguous questions change responses.
- **Measurement bias:** the instrument systematically reads high or low.
- **Recall bias:** people remember past events selectively.

A **sampling frame** is the operational list from which the sample is drawn. The difference between the target population and the frame is a coverage error. If the frame is a list of landline numbers, the population reachable by the frame is not the whole city.

### Worked example: three failures in one survey

A city wants to estimate the proportion of residents who support a new bike lane. It posts a poll on a social-media page, offers a small discount to respondents, and reports results from 4,000 replies.

The frame is social-media users who see the post, not all residents. Participation is voluntary, so enthusiastic cyclists and opponents may be overrepresented. The discount may attract people with particular shopping habits. A large count does not repair these selection problems. A probability sample of 800 residents, with follow-up for nonresponse, would provide a more defensible estimate.

## 1.6 Observational studies and experiments

In an **observational study**, the researcher observes without assigning the explanatory variable. In an **experiment**, the researcher assigns a treatment or intervention.

Observational studies can reveal associations, but association alone does not establish causation. A randomised experiment, when ethical and feasible, supports causal claims more directly because randomisation tends to balance unobserved confounding variables across groups.

This distinction is developed in Chapter 15. For now, keep three questions separate:

1. **Who was studied?** The population and sample determine the scope of generalisation.
2. **How were they selected?** The sampling method determines selection bias and the meaning of “random.”
3. **Who received which condition?** Assignment determines whether a causal interpretation is credible.

A study can have excellent random sampling but no random assignment. It can then describe the population well while remaining unable to prove causation. Conversely, a randomised experiment in a narrow volunteer group can support a causal claim for that group while generalising poorly.

## 1.7 Data provenance and responsible description

Before calculating, write down:

- the case definition, population, and time period;
- how the sample was selected and how large it was;
- the exact wording of questions and the units of measurements;
- missingness, exclusions, and data cleaning;
- who collected the data, for what purpose, and with what consent;
- known limitations and conflicts of interest.

These are not administrative details. Changing the exclusion rule or the population definition can change the conclusion. A transparent data description lets another person reproduce the reasoning.

Data can also be personal. Aggregation is not automatically anonymisation; small groups and linked data sets can reveal individuals. Chapter 16 returns to privacy and algorithmic fairness.

### Guided practice

- **1.G1:** Classify age, blood type, pain score (1–5), and number of siblings. In a study of whether age predicts blood pressure, identify the explanatory and response variables.
- **1.G2:** A college has 1,200 students. Describe how to draw (a) a simple random sample, (b) a stratified sample by year, and (c) a cluster sample by tutorial group. State one advantage of each.

## Chapter summary

Cases are rows; variables are columns. Classify variables by type and by role. A parameter describes a population, a statistic describes a sample, and sampling variability is the variation of a statistic across samples. Random selection—simple, stratified, cluster, or systematic—is different from convenience or self-selection. Undercoverage, nonresponse, wording, and measurement can bias results in ways that a larger sample does not fix. Keep sampling, assignment, and scope distinct when interpreting a study.

## Independent exercises

### A. Fluency

- **1.01:** Classify “city of residence” as nominal, ordinal, discrete quantitative, or continuous quantitative.
- **1.02:** A satisfaction question offers “very dissatisfied, dissatisfied, neutral, satisfied, very satisfied.” Classify the variable.
- **1.03:** Classify “height in centimetres” and give its units.
- **1.04:** Classify “number of children in a household.”

### B. Understanding

- **1.05:** A table has columns `ID`, `age`, `treatment`, `outcome`. How many variables are there, and what is a case?
- **1.06:** Identify each as a parameter or a statistic: (a) the true proportion of all voters supporting a candidate is 0.62; (b) a sample of 500 voters gives 0.58.
- **1.07:** What property makes a sample a simple random sample? How does it differ from a stratified sample?

### C. Error analysis

- **1.08:** A researcher samples every 10th name on an alphabetical list. Name one way this could go wrong.
- **1.09:** A reporter surveys shoppers in a mall at noon and calls the result “representative of the city.” What is the main problem?
- **1.10:** An online poll receives 20,000 self-selected responses. Why is the large size not a cure for bias?

### D. Applications

- **1.11:** A telephone survey uses only landline numbers. What kind of coverage problem is likely?
- **1.12:** A mailed health survey has a 20% response rate. Why might the estimate be biased even if the sample was initially random?
- **1.13:** Explain how the question “Do you support the reckless new tax?” could bias responses.
- **1.14:** A researcher applies fertiliser to plots and compares growth with untreated plots. Is this an observational study or an experiment?

### E. Transfer and review

- **1.15:** Find the sample mean of \(2,4,4,9\).
- **1.16:** Find the median of \(2,4,4,9\).
- **1.17:** Design a study to compare two teaching methods for 60 volunteers. State the assignment, a comparison, and one way to reduce bias.

### F. Optional challenge

- **1.18:** A sample is selected by randomly choosing 10 classrooms and testing every student in them. Name the design, one advantage, and one reason its precision may be lower than an SRS of the same number of students.
- **1.19:** A company reports that “95% of surveyed users are satisfied,” based on responses from 300 users who clicked a pop-up after a purchase. List three distinct reasons the 95% may not estimate satisfaction for all users.
- **1.20:** A data table stores `sex = 0/1`. Explain why the storage format does not make sex a quantitative variable.

<!-- SOLUTIONS -->

**1.R1** Quantitative and discrete. A household can have 0, 1, 2, … pets; fractional counts are not meaningful.

**1.R2** Population: all 3,000 students. Sample: the 40 selected students. Parameter: the mean height of all 3,000. Statistic: the mean height of the 40.

**1.R3** \((4+6+8+10)/4=28/4=\boxed{7}\).

**1.G1** Age: quantitative continuous (recorded in whole years). Blood type: nominal categorical. Pain score: ordinal categorical. Siblings: quantitative discrete. In “age predicts blood pressure,” age is explanatory and blood pressure is response.

**1.G2** A random-number list applied to all 1,200 students gives a simple random sample. Sampling separately within each year, in proportion to year size, is stratified. Randomly selecting tutorial groups and taking everyone in them is cluster sampling. Cluster sampling is operationally convenient but may be less precise if students within a tutorial group are similar.

**1.01** Nominal categorical.

**1.02** Ordinal categorical: the categories are ordered, but equal spacing is not guaranteed.

**1.03** Continuous quantitative, measured in centimetres.

**1.04** Discrete quantitative.

**1.05** Four variables. A case is one row, for example one person or one treated unit identified by `ID`.

**1.06** (a) Parameter, because it describes all voters. (b) Statistic, because it is computed from a sample.

**1.07** Every set of \(n\) distinct population members has the same probability of being selected. A stratified sample first divides the population into groups and samples within every group; an SRS does not force each group to be represented.

**1.08** If the list has a repeating pattern with period 10—for example, every tenth entry is a supervisor—the sample can systematically overrepresent that type. A random start helps only if the periodic pattern is not aligned with the spacing.

**1.09** Shoppers at noon are a convenience sample, not a probability sample of the city. People who are at the mall at that time may differ in age, employment, income, and shopping habits from the population.

**1.10** Bias depends on who chooses to respond, not only on how many respond. A very large self-selected group can be confidently wrong about the population.

**1.11** Undercoverage: people without landlines, or who use only mobile phones, have little or no chance of selection. Their omission can bias estimates of age, income, or technology use.

**1.12** Responders may differ from nonresponders—for example, people with more health problems may be more likely to reply. The original random selection does not protect against nonresponse bias.

**1.13** “Reckless” is a loaded judgement. It encourages respondents to oppose the tax regardless of their view of the policy itself. A neutral wording would describe the tax and its purpose without evaluative language.

**1.14** An experiment: the researcher assigns the fertiliser treatment. Random assignment of plots would strengthen the causal comparison.

**1.15** \((2+4+4+9)/4=19/4=\boxed{4.75}\).

**1.16** The ordered values are \(2,4,4,9\); the middle pair is \(4,4\), so the median is \(\boxed{4}\).

**1.17** Randomly assign 30 volunteers to each method, using a random-number list. Teach the same material for the same time, use the same exam, and mark blindly. Compare mean scores and report uncertainty. Random assignment balances unobserved differences such as prior preparation; blind marking reduces measurement bias. The volunteers may still not represent all students.

**1.18** Cluster sample. Advantage: a list of classrooms may be available even when a list of all students is not, and testing whole classes is practical. Precision may be lower because students in the same classroom share a teacher and environment, so the effective sample size is smaller than the raw count suggests.

**1.19** (1) Only purchasers saw the pop-up, so the frame excludes non-purchasers and many users. (2) Participation is voluntary, so satisfied users may be more likely to click. (3) The pop-up appears immediately after purchase, when satisfaction is temporarily high. Any one of these can make 95% unrepresentative.

**1.20** The numbers 0 and 1 are labels for categories, not amounts. Adding or averaging them can be a convenient way to count a category, but the result is a proportion of a categorical variable, not a measured quantity of “sex.”
