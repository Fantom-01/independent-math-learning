# 2. Distributions and Visual Summaries

**Starting point:** Tables, fractions, percentages, and coordinate axes.

**Destination:** Build and read frequency tables, histograms, bar charts, dot plots, time-series plots, and scatterplots; describe shape; and recognise a display that hides or exaggerates variation.

## Readiness check

- **2.R1:** In the list \(2,3,3,4,4,4,5\), how many times does 3 occur?
- **2.R2:** Find the range of \(3,8,5\).
- **2.R3:** Why is a bar chart usually a poor choice for the distribution of a continuous variable?

If frequency tables or axes are unfamiliar, review the relevant sections of Volume 3.

## 2.1 A distribution records values and frequencies

The **distribution** of a variable describes which values occur and how often. For a categorical variable, the natural summary is a count or proportion for each category. For a quantitative variable, the distribution also has a shape, a centre, and a spread.

A **frequency table** lists values or intervals and their counts. A **relative frequency** is a count divided by the total; a **cumulative frequency** adds counts up to a point.

### Worked example: a small frequency table

The observations

\[
2,\ 3,\ 3,\ 4,\ 4,\ 4,\ 5
\]

give the following table.

| Value | Frequency | Relative frequency | Cumulative frequency |
|---:|---:|---:|---:|
| 2 | 1 | \(1/7\approx0.143\) | 1 |
| 3 | 2 | \(2/7\approx0.286\) | 3 |
| 4 | 3 | \(3/7\approx0.429\) | 6 |
| 5 | 1 | \(1/7\approx0.143\) | 7 |

Relative frequencies should sum to 1 apart from rounding. Cumulative frequencies should end at the sample size. These are quick arithmetic checks, not proofs that the data are correct.

For a continuous variable, exact values may repeat rarely. We group them into **bins** or **class intervals**. A bin such as \(10\le x<20\) includes 10 but not 20. Consistent boundaries prevent double counting. The **bin width** is the distance between consecutive lower boundaries; for boundaries 10, 20, 30, the width is 10.

## 2.2 Bar charts and histograms are different tools

A **bar chart** displays counts or proportions for categories. The bars are separated because the categories are distinct; the order of bars may be arbitrary, unless the categories are ordinal.

A **histogram** displays a quantitative distribution. Its bars touch, because adjacent bins represent neighbouring intervals on a number line. The horizontal axis has a numerical scale and a consistent bin width. Reordering the bins would change the meaning.

:::figure bar-vs-histogram
Bar charts compare separate categories; histograms show how a quantitative variable is distributed across adjacent intervals.
:::

A **dot plot** places one dot per observation above its value. It preserves individual values and works well for small samples. A **stem-and-leaf plot** separates each value into a leading stem and a trailing digit; it is a dot plot with the original digits retained.

A **boxplot** (Chapter 3) summarises quartiles and possible outliers, but it hides gaps and multiple peaks. A **density plot** or smooth curve can show shape, but smoothing choices can create apparent features that are not in the data.

The choice of display should answer the question. To compare categories, use a bar chart. To see the shape of a quantitative distribution, use a histogram, dot plot, or stem plot. To show change over time, use a time-series plot. To show the relationship between two quantitative variables, use a scatterplot.

## 2.3 Shape: symmetry, skew, peaks, and outliers

A distribution is **symmetric** if the left and right sides are approximately mirror images. It is **skewed right** (positively skewed) if the long tail extends to the right; it is **skewed left** if the long tail extends to the left.

A **unimodal** distribution has one main peak; **bimodal** has two; **multimodal** has more than two. A **uniform** distribution has roughly equal frequencies across its range.

:::figure histogram-shapes
Shape describes the overall pattern. A single extreme value is an outlier or a feature to investigate, not by itself a “skewed distribution.”
:::

Shape affects summaries. In a right-skewed distribution, a few large values pull the mean upward, while the median stays near the middle of the bulk. In a symmetric distribution, mean and median are often close. Neither is universally “better”: the mean uses all values and has convenient algebra; the median resists extreme values.

**Outliers** are values unusually far from the bulk. They may be data errors, rare but real events, or members of a different population. Do not delete an outlier merely because it is inconvenient. Investigate its provenance, and report analyses with and without it when the choice matters.

### Worked example: reading a histogram

Suppose age at first employment has bins \(15\)–\(19\), \(20\)–\(24\), \(25\)–\(29\), \(30\)–\(34\), \(35\)–\(39\), with counts \(8,22,15,6,2\). The distribution is right-skewed: most people start in their early twenties, with a tail of older starters. The modal bin is \(20\)–\(24\).

The histogram does not tell us the exact ages. A person aged 20 and a person aged 24 are in the same bin. Reporting “the average age is 23.4” from binned data requires an assumption about where values lie inside each bin; the raw mean may differ.

## 2.4 Bin width changes the picture

There is no universal best bin width. A histogram with too few bins hides gaps, peaks, and outliers. A histogram with too many bins looks noisy and can suggest patterns that are just sampling variation.

Always report the bin width and the sample size. Two histograms with the same shape but different bin widths are not directly comparable by eye. If bins have unequal widths, the height of a bar should represent **density** (count divided by bin width), not raw count; otherwise a wide bin looks more populous simply because it is wide.

A useful routine is to try two or three reasonable bin widths. If a conclusion changes dramatically, the conclusion is fragile. If the main shape persists, it is more credible.

## 2.5 Time series and scatterplots

A **time-series plot** puts time on the horizontal axis and the measured variable on the vertical axis. Consecutive points are connected to show order. This is appropriate when the order matters; a histogram would destroy the temporal pattern.

:::figure time-series
A time series preserves order. Trends, cycles, and abrupt changes are visible; a histogram of the same values would not show when they occurred.
:::

A **scatterplot** displays two quantitative variables for each case, one on each axis. It shows direction (positive or negative), strength, form (linear or curved), and unusual points.

:::figure scatter-direction
In a positive association, larger x tends to accompany larger y. In a negative association, larger x tends to accompany smaller y. Association is not yet causation.
:::

A **categorical** variable can be added to a scatterplot by using different markers or colours. This often reveals that a single overall pattern is a mixture of groups—an early warning about confounding or Simpson's paradox (Chapter 14).

## 2.6 Graphs can mislead

A graph is an argument in visual form. Common distortions:

- **Truncated vertical axis.** Starting a bar chart at 90 rather than 0 makes a change from 91 to 94 look enormous. For bars, length encodes the value, so the baseline should normally be zero.
- **Inconsistent scales.** Comparing panels with different axis ranges exaggerates one panel.
- **Area or volume encoding.** Doubling every dimension of a picture quadruples area and multiplies volume by eight; the visual impression outruns the data.
- **Missing labels or units.** A number without a unit is not a measurement.
- **Cherry-picked time window.** A short window can make a random fluctuation look like a trend.
- **Overplotting.** Many points drawn on top of one another hide density; use transparency, jitter, or binning.
- **Dual axes.** Two vertical axes can be aligned to manufacture an apparent relationship.
- **3-D effects.** Perspective distorts lengths and areas without adding information.

A good graph states the population, sample size, units, and any transformations. It does not rely on colour alone, and it remains readable in greyscale or for a reader with colour-vision deficiency.

## 2.7 Cleaning data without inventing it

Data cleaning is part of analysis. Typical steps include checking types, removing exact duplicate records, resolving inconsistent category labels, handling missing values, and checking impossible values.

Each step needs a rule and a record. If “N/A,” “unknown,” and blank all mean missing, standardise them. If a height of 170 cm is stored as 1700 mm in one row, correct it only if the unit is known. Do not silently replace a suspicious value with the mean; that invents information and shrinks variability.

Missingness can be **missing completely at random**, **missing at random conditional on observed variables**, or **missing not at random**. The labels are technical, but the practical point is simple: deleting incomplete rows can bias a result if the missingness is related to the outcome.

### Guided practice

- **2.G1:** Build a frequency and relative-frequency table for \(2,3,3,4,4,4,5\).
- **2.G2:** For \(1,2,2,3,4,5,5,6,7,8,9,9,10,12,14,15,20\), count observations in bins \(1\)–\(4\), \(5\)–\(8\), \(9\)–\(12\), \(13\)–\(16\), \(17\)–\(20\) and describe the shape.

## Chapter summary

A distribution describes values and frequencies. Frequency tables, bar charts, histograms, dot plots, stem plots, time-series plots, and scatterplots answer different questions. Shape, centre, spread, and outliers are separate features. Bin width and axis choices change appearance; a graph should be read with its construction in mind. Cleaning is a documented modelling decision, not a cosmetic step.

## Independent exercises

### A. Fluency

- **2.01:** In \(3,7,7,8,7,9,7,6\), how many times does 7 occur?
- **2.02:** A survey has 15 “yes” responses out of 60. Find the relative frequency of “yes.”
- **2.03:** A frequency table has counts 4, 6, 5, 2 for values 1, 2, 3, 4. Find the cumulative frequency through value 3.
- **2.04:** Bins are labelled \(10\)–\(19\), \(20\)–\(29\), \(30\)–\(39\). What is the bin width?

### B. Understanding

- **2.05:** State two visual differences between a bar chart and a histogram.
- **2.06:** What happens to a histogram's appearance if the bin width is too large? Too small?
- **2.07:** Counts across increasing bins are \(18,12,7,4,2,1\). Describe the shape.
- **2.08:** In a right-skewed distribution, which is usually larger: the mean or the median? Explain briefly.

### C. Error analysis

- **2.09:** A histogram uses bins of width 5, 5, 10, 20 but plots raw counts as bar heights. Why is this misleading?
- **2.10:** A bar chart's vertical axis starts at 90. A bar of height 94 sits beside a bar of height 91. What impression is created?
- **2.11:** A bar chart has no zero baseline but the bars are drawn as rectangles from the bottom of the plot. What should the designer do?

### D. Applications

- **2.12:** Monthly sales are \(20,25,22,30,28,35\) for months 1–6. What display shows the trend, and what is the direction?
- **2.13:** Points \((1,5),(2,4),(3,3),(4,2),(5,1)\) show what kind of association?
- **2.14:** Which display is most appropriate for counts of five blood types: bar chart, histogram, or scatterplot?
- **2.15:** Which display is most appropriate for the distribution of 200 reaction times: histogram, bar chart, or pie chart?

### E. Transfer and review

- **2.16:** Reconstruct the data from the stem plot: `1 | 2 4`, `2 | 0 3 3 7`, `3 | 1 5`.
- **2.17:** A frequency table has values 0, 1, 2 with counts 2, 5, 3. Find the mean.
- **2.18:** For the same table, find the cumulative relative frequency through value 2.

### F. Optional challenge

- **2.19:** A table contains two rows with the same ID and identical values. What should you check before deleting one?
- **2.20:** A graph shows a dramatic rise because the vertical axis begins at 50 and the data range from 52 to 55. Rewrite the caption to describe the change honestly.

<!-- SOLUTIONS -->

**2.R1** Twice: positions 2 and 3.

**2.R2** \(8-3=\boxed{5}\).

**2.R3** A bar chart separates categories and does not use a numerical bin scale. A continuous distribution needs adjacent intervals, so a histogram or dot plot is appropriate.

**2.G1** Frequencies: 2 occurs once, 3 twice, 4 three times, 5 once. Relative frequencies are \(1/7,2/7,3/7,1/7\), approximately \(0.143,0.286,0.429,0.143\).

**2.G2** Bins \(1\)–\(4\), \(5\)–\(8\), \(9\)–\(12\), \(13\)–\(16\), \(17\)–\(20\) contain \(5,5,4,2,1\) observations. The long right tail makes the distribution right-skewed.

**2.01** \(\boxed{4}\) times.

**2.02** \(15/60=\boxed{0.25}\), or 25%.

**2.03** \(4+6+5=\boxed{15}\).

**2.04** \(\boxed{10}\) units, since consecutive lower boundaries differ by 10.

**2.05** Bar-chart bars are separated and categories can be reordered; histogram bars touch and their order is fixed by the numerical scale. A histogram's horizontal axis is quantitative.

**2.06** Too large: detail, gaps, and multiple peaks are hidden. Too small: the display becomes noisy and suggests features that may be sampling variation.

**2.07** The frequencies decrease steadily as the bin values increase, so the distribution is right-skewed.

**2.08** The mean is usually larger. Large right-tail values contribute heavily to the sum but affect the median only by their count, not their distance.

**2.09** A wide bin collects more observations simply because it covers more of the number line. Raw count heights make wide bins look disproportionately important; height should be count divided by bin width.

**2.10** The 3-unit difference looks like a large fraction of the visible bar length, exaggerating a small change. A zero baseline would show that both values are close.

**2.11** Start the bars at zero. If a truncated axis is essential for showing fine detail, use a line or dot plot and label the truncation clearly.

**2.12** A time-series plot with month on the horizontal axis. Sales generally increase, from 20 to 35, with a small dip at month 3.

**2.13** A negative association: as x increases, y decreases.

**2.14** A bar chart, because blood type is categorical.

**2.15** A histogram or dot plot, because reaction time is quantitative and continuous.

**2.16** The values are \(12,14,20,23,23,27,31,35\).

**2.17** \((0\cdot2+1\cdot5+2\cdot3)/10=11/10=\boxed{1.1}\).

**2.18** \((2+5+3)/10=10/10=\boxed{1}\). The final cumulative relative frequency is always 1 (up to rounding).

**2.19** Check whether the rows are genuinely duplicate records or two distinct events that happen to share an ID—for example, two visits by the same patient. Verify the ID definition, timestamps, and source before deleting.

**2.20** “Values rose from about 52 to 55, a change of roughly 3 units, or about 6% of the starting value. The vertical axis is truncated at 50.” This states the actual change and the display choice.
