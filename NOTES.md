# Study Log: Therapeutics Data Commons (TDC) Datasets

Overview of key PyTDC dataset categories, schemas, and attribute formats.

---

## 1. Single-Instance Predictions (`ADME`, `Tox`, `HTS`)

Evaluates properties of individual molecular compounds in isolation (e.g., toxicity, solubility, assay activity).

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID`** | String | Unique compound identifier in standard chemical databases. | `"DB00316"` or `"CHEMBL25"` |
| **`Drug`** | String (SMILES) | 2D molecular structure encoded as simplified text. | `"CC(=O)Nc1ccc(O)cc1"` |
| **`Y`** | Integer / Float | Measured experimental result (binary classification or continuous metric). | `1` (Toxic) or `2.45` (Solubility) |

---

## 2. Drug Response Predictions (`DrugRes`)

Evaluates how specific chemical compounds interact with specific human biological cell lines.

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID`** | String | Unique compound identifier. | `"NSC-757797"` |
| **`Drug`** | String (SMILES) | Chemical structure of the drug. | `"CN1C=NC2=C1C(=O)N..."` |
| **`Cell Line_ID`** | String | Name or ID for the target biological cell line. | `"MCF7"` (Breast Cancer) |
| **`Y`** | Float | Cell sensitivity score (such as IC50 concentration or AUC). | `1.84` |

---

## 3. Clinical Trial Outcomes (`TrialOutcome` / `ClinicalTrial`)

Tracks human clinical trial progression and approval endpoints for specific drug-disease pairings.

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID` / `Drug`** | String / SMILES | Identifier or chemical representation of the drug candidate. | `"DB00945"` |
| **`Disease_ID` / `Disease`** | String | Standard MeSH or ICD-10 disease classification code. | `"D001943"` (Breast Neoplasms) |
| **`Phase`** | Integer / String | Stage of the clinical trial. | `1`, `2`, or `3` |
| **`Y`** | Binary (0 or 1) | Trial endpoint outcome. | `1` (Approved) or `0` (Failed) |# Study Log: Therapeutics Data Commons (TDC) Datasets

Overview of key PyTDC dataset categories, schemas, and attribute formats.

---

## 1. Single-Instance Predictions (`ADME`, `Tox`, `HTS`)

Evaluates properties of individual molecular compounds in isolation (e.g., toxicity, solubility, assay activity).

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID`** | String | Unique compound identifier in standard chemical databases. | `"DB00316"` or `"CHEMBL25"` |
| **`Drug`** | String (SMILES) | 2D molecular structure encoded as simplified text. | `"CC(=O)Nc1ccc(O)cc1"` |
| **`Y`** | Integer / Float | Measured experimental result (binary classification or continuous metric). | `1` (Toxic) or `2.45` (Solubility) |

---

## 2. Drug Response Predictions (`DrugRes`)

Evaluates how specific chemical compounds interact with specific human biological cell lines.

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID`** | String | Unique compound identifier. | `"NSC-757797"` |
| **`Drug`** | String (SMILES) | Chemical structure of the drug. | `"CN1C=NC2=C1C(=O)N..."` |
| **`Cell Line_ID`** | String | Name or ID for the target biological cell line. | `"MCF7"` (Breast Cancer) |
| **`Y`** | Float | Cell sensitivity score (such as IC50 concentration or AUC). | `1.84` |

---

## 3. Clinical Trial Outcomes (`TrialOutcome` / `ClinicalTrial`)

Tracks human clinical trial progression and approval endpoints for specific drug-disease pairings.

| Attribute | Data Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| **`Drug_ID` / `Drug`** | String / SMILES | Identifier or chemical representation of the drug candidate. | `"DB00945"` |
| **`Disease_ID` / `Disease`** | String | Standard MeSH or ICD-10 disease classification code. | `"D001943"` (Breast Neoplasms) |
| **`Phase`** | Integer / String | Stage of the clinical trial. | `1`, `2`, or `3` |
| **`Y`** | Binary (0 or 1) | Trial endpoint outcome. | `1` (Approved) or `0` (Failed) |

---

# Application 1: Post-Selection Bias in High-Throughput Screening (HTS)

## 1. The Problem: Post-Selection Bias & The Winner's Curse

Post-Selection Bias (often called the **Winner's Curse**) is a statistical distortion where top-performing candidates in a massive screening assay look significantly better on paper than they actually are in reality.

* **High-Throughput Screening (HTS)**: In drug discovery, HTS uses automated robotics to rapidly test tens or hundreds of thousands of chemical compounds against a disease target.
* **The Random Noise Problem**: Every laboratory experiment contains random measurement noise (fluctuations in temperature, chemical concentration, or sensor readings). A compound's raw test score is a mix of its true drug potency plus random experimental luck.
* **Why "Selection" Causes Bias**: When you isolate only the top 1% highest-scoring compounds out of 100,000 candidates, you systematically select compounds that received positive measurement noise during that specific run.
* **The Post-Selection Result**: When these winning compounds are tested again in follow-up experiments, their average performance almost always drops. The initial screening score artificially inflated their true value.

---

## 2. The Solution: Decision-Theoretic Post-Selection Estimators

TDC datasets rank large libraries of small molecules based on noisy single-sample measurements. Decision theory provides a mathematical framework for making optimal statistical choices by balancing estimation error against risk.

### What is a "Decision-Theoretic Post-Selection Estimator"?
* **Post-Selection**: Focuses on accurately estimating the true value of candidates *after* picking the top performers from a large pool.
* **Decision-Theoretic**: Instead of only removing bias (which can increase variance), it defines a **Loss Function**—typically Squared Error Loss, $L(\theta_S, d) = (d - \theta_S)^2$—to minimize overall **Risk** (Mean Squared Error), finding the optimal balance between bias and variance.
* **Estimator (Shrinkage / Minimax)**: A mathematical function that inputs raw sample scores and pulls ("shrinks") inflated top scores down toward the global mean or baseline to minimize total error[cite: 1].

### How the Thesis Method Works (Intuition & Logic)
Suppose you screen $p = 10,000$ molecules in a TDC dataset, and Molecule A achieves the highest sample activity score, $X_{(p)} = 9.8$.

* **The Naive Estimate ($X_{(p)}$)**: Claiming Molecule A's true potency is $9.8$ overestimates reality due to positive noise ($X_{(p)} = \theta_A + \epsilon$).
* **The Decision-Theoretic Correction**: The thesis derives estimators of the form[cite: 1]:
  $$\hat{\theta}_S = X_{(p)} - \Delta(X_1, X_2, \dots, X_p, \sigma^2)$$
  where $\Delta(\cdot)$ is a non-negative penalty term based on sample variance ($\sigma^2$) and the distribution of all candidate scores[cite: 1].
* **Gap-Dependent Shrinkage Logic**:
  * **Small Gap (High Noise Risk)**: If 1st place is $9.8$ and 2nd place is $9.75$, the leader likely won due to random noise. The estimator applies a **larger penalty ($\Delta$)**, shrinking $9.8$ significantly down (e.g., to $8.2$)[cite: 1].
  * **Large Gap (True Winner)**: If 1st place is $9.8$ and 2nd place is $5.1$, Molecule A is a genuine outlier. The estimator applies a **smaller penalty ($\Delta$)**, leaving the score closer to $9.8$[cite: 1].

---

## 3. Step-by-Step Implementation on TDC Datasets

1. **Load TDC Screening Data**: Load high-throughput screening or ADME data to obtain sample measurements ($X_i$) across $p$ compounds.
   ```python
   from tdc.single_pred import HTS

   data = HTS(name="NCATS_Simulated_Screening").get_data()
   # DataFrame columns: ['Drug_ID', 'Drug', 'Y']

2. **Estimate Measurement Noise ($\sigma^2$):** Calculate sample variance ($\sigma^2$) across control wells or repeated assays to quantify experimental noise.

3. **Rank and Identify Top Candidates:** Sort compounds by raw score $Y$ and isolate the top score $X_{(p)}$ (or top $k$ scores).

4. **Compute Shrinkage Adjustment:** Apply the thesis formula (Chapters 2 & 5 minimax/shrinkage rule) to compute the penalty $\Delta$ [cite: 1]:

   - Calculate the grand mean of all screened molecules:
     $$
     \bar{X} = \frac{1}{p}\sum_{i=1}^{p} X_i
     $$

   - Compute total score dispersion:
     $$
     \lvert X - \bar{X} \rvert^2
     = \sum_{i=1}^{p}(X_i-\bar{X})^2
     $$

   - Calculate the shrinkage penalty:
     $$
     \Delta
     = c \cdot
     \frac{\sigma^2}
     {\sum_{i=1}^{p}(X_i-\bar{X})^2}
     (X_{(p)}-\bar{X})
     $$

   - Calculate the adjusted score:
     $$
     \hat{\theta}_S
     =
     X_{(p)}
     -
     c \cdot
     \frac{\sigma^2}
     {\sum_{i=1}^{p}(X_i-\bar{X})^2}
     (X_{(p)}-\bar{X})
     $$
     
     where $c$ is a constant derived in the paper to ensure minimaxity under the specified loss function [cite: 1].

5. **Prioritize Compounds for Synthesis:** Re-rank compounds using the calibrated scores $\hat{\theta}_S$ to ensure wet-lab validation resources target compounds with the highest estimated true potency [cite: 1].

---

# Application 2: Two-Stage Adaptive Clinical Trial Analysis (`ClinicalTrial` & `DrugRes`)

## 1. The Problem: Multi-Stage Dropout Bias in Adaptive Trials

In adaptive clinical trials and sequential cellular screens (found in TDC `ClinicalTrial` and `DrugRes` datasets), researchers frequently use a **Drop-the-Losers Design (DLD)** to conserve experimental resources.

* **Stage 1 ($n_1$)**: $k$ candidate drugs or dosage arms are evaluated on an initial sample of $n_1$ subjects each.
* **The Elimination Step**: Low-performing arms are dropped, and only the single top-performing arm ($S$) is selected to proceed.
* **Stage 2 ($n_2$)**: Additional measurements are collected on $n_2$ new subjects **only** for the selected winning arm.
* **Why Naive Averaging Fails**: Calculating final efficacy by simply pooling all data ($\frac{n_1 X_S + n_2 Y}{n_1 + n_2}$) produces an upwardly biased estimate. Stage 1 data is double-counted: first to *select* the winner and second to *evaluate* its final performance. Because the winner likely benefited from positive random noise in Stage 1, direct pooling overstates the true treatment effect ($\mu_S$).

---

## 2. The Solution: Two-Stage UMVCUE & Minimax Estimators

To correct multi-stage distortion, the thesis derives a **Uniformly Minimum Variance Conditionally Unbiased Estimator (UMVCUE)** for multi-stage adaptive designs (Chapters 3 & 4)[cite: 1].

* **Conditional Unbiasedness**: Standard unbiased estimators do not exist if selection is ignored. The thesis constructs an estimator conditioned specifically on the event that candidate $S$ won Stage 1[cite: 1].
* **De-biasing Stage 1**: The estimator takes Stage 1's raw winning average ($X_S$) and subtracts an exact bias-correction term calculated from the joint distribution of all candidate arms[cite: 1].
* **Optimal Stage Fusion**: It mathematically merges the de-biased Stage 1 score with the unselected, pure Stage 2 average ($Y$) to achieve the minimum variance among all conditionally unbiased estimators[cite: 1].

---

## 3. Mathematical Formulation & Variable Breakdown

### The Two-Stage UMVCUE Formula
The exact bias-corrected estimator derived in the thesis is given by[cite: 1]:

$$\hat{\mu}_S^{\text{UMVCUE}} = \underbrace{\frac{n_1 X_S + n_2 Y}{n_1 + n_2}}_{\text{Naive Weighted Average}} - \underbrace{\sigma \sqrt{\frac{n_1}{n_2 (n_1 + n_2)}} \cdot \frac{\phi(Z)}{\Phi(Z)}}_{\text{Exact Selection Bias Correction}}$$

### Standardized Gap Parameter ($Z$)
The parameter $Z$ inside the Inverse Mills Ratio ($\frac{\phi(Z)}{\Phi(Z)}$) measures selection pressure:

$$Z = \sqrt{\frac{n_1 n_2}{n_1 + n_2}} \cdot \left[ \frac{n_2 (Y - X_S) - (n_1 + n_2)(X_{\text{loser}} - X_S)}{n_1 \sigma} \right]$$

### Variable Definitions
* **$n_1$**: Number of subjects tested per treatment arm in **Stage 1**.
* **$n_2$**: Number of additional subjects tested for the winning arm in **Stage 2**.
* **$X_1, X_2$**: Stage 1 sample averages for Treatment Arm 1 and Treatment Arm 2.
* **$X_S$**: Stage 1 sample average of the **winning treatment** ($X_S = \max(X_1, X_2)$).
* **$X_{\text{loser}}$**: Stage 1 sample average of the **dropped treatment** ($X_{\text{loser}} = \min(X_1, X_2)$).
* **$Y$**: Stage 2 sample average measured exclusively on the **winning treatment**.
* **$\sigma$**: Standard deviation (noise level) of the response measurements.
* **$\phi(\cdot)$ & $\Phi(\cdot)$**: Standard Normal Probability Density Function (PDF) and Cumulative Distribution Function (CDF).

### How the Formula Works
1. **Naive Baseline**: Starts with the raw pooled mean $\frac{n_1 X_S + n_2 Y}{n_1 + n_2}$.
2. **Evaluates Selection Pressure via $Z$**:
   * **Stage 1 Margin ($(X_{\text{loser}} - X_S)$)**: A narrow victory in Stage 1 indicates high noise contamination[cite: 1].
   * **Stage Consistency ($(Y - X_S)$)**: Evaluates whether performance dropped between Stage 1 and Stage 2.
3. **Applies Inverse Mills Ratio Penalty ($\frac{\phi(Z)}{\Phi(Z)}$)**: Dynamically scales the subtracted penalty[cite: 1]. If the Stage 1 margin was tight, the penalty increases, yielding an accurate, conditionally unbiased treatment effect ($\hat{\mu}_S$)[cite: 1].

---

## 4. Step-by-Step Implementation on TDC Datasets

1. **Partition Stage Data**: Split dataset observations into initial screening samples ($n_1$) and follow-up validation samples ($n_2$).
   ```python
   from tdc.single_pred import DrugRes

   # Load cellular response data
   data = DrugRes(name="GDSC1").get_data()
   # Separate sample measurements into Stage 1 (n1) and Stage 2 (n2)

2. **Apply Selection Criteria**: Identify winning arm $S$ ($X_S = \max(X_1, X_2)$) based on Stage 1 performance and drop inferior arms ($X_{\text{loser}}$).

3. **Calculate Stage Statistics**: Compute sample averages $X_1$, $X_2$, winning score $X_S$, dropped score $X_{\text{loser}}$, Stage 2 average $Y$, and experimental standard deviation $\sigma$.

4. **Compute the UMVCUE Estimate**: Plug $X_S$, $X_{\text{loser}}$, $Y$, $n_1$, $n_2$, and $\sigma$ into the two-stage formula:

    ```python
    # Calculate Z argument
    term1 = np.sqrt((n1 * n2) / (n1 + n2))
    term2 = (n2 * (Y - X_S) - (n1 + n2) * (X_loser - X_S)) / (n1 * sigma)
    Z = term1 * term2

    # Inverse Mills Ratio
    imr = norm.pdf(Z) / norm.cdf(Z)

    # Selection Bias Correction
    bias_correction = sigma * np.sqrt(n1 / (n2 * (n1 + n2))) * imr

    # Unbiased Effect Estimate (mu_S)
    mu_S_hat = ((n1 * X_S + n2 * Y) / (n1 + n2)) - bias_correction

5. **Evaluate True Efficacy**: Use the calibrated estimate $\hat{\mu}_S^{\text{UMVCUE}}$ to determine if the winning treatment truly meets clinical phase transition or approval benchmarks.


---


# Application 3: Response Uncertainty & Variability (Gamma Entropy)

> **Note on Data Distribution**: TDC datasets (such as `DrugRes`) rarely follow a smooth, symmetric Gaussian (bell) curve. Biological measurements like drug $IC_{50}$ concentrations or cell survival times are strictly non-negative ($Y > 0$) and heavily right-skewed, making a **Gamma distribution** the true underlying model.

## 1. Concept: Post-Selection Entropy

**Entropy** measures statistical unpredictability or randomness. Calculating entropy *after* picking top-performing drug candidates introduces bias: because low-performing cell lines are filtered out, naive sample entropy formulas yield a distorted, overly optimistic picture of candidate predictability.

---

## 2. The Problem: Unmeasured Variability & Biased Entropy

When evaluating drugs in TDC's `DrugRes` (cellular drug response) datasets, selecting candidates based solely on mean efficacy ignores risk. A candidate drug might have a high average cell-kill rate, but suffer from high response variability across patient cell types. Furthermore, calculating entropy on top-ranked candidates introduces post-selection bias, causing you to underestimate the drug's true unpredictability in real-world patients.

---

## 3. The Thesis Solution: Gamma Entropy Shrinkage Estimators

Chapter 6 of the thesis derives decision-theoretic shrinkage estimators for the Shannon entropy of selected populations following Gamma and Exponential distributions.

* **How It Works**: Instead of trusting the raw, biased sample entropy ($H_{\text{sample}}$) of a top-selected candidate, the paper's formula applies a decision-theoretic shrinkage adjustment.
* **The Result**: It pulls the sample entropy toward a risk-minimized estimate based on the shape parameter ($\alpha$) and scale parameter ($\beta$) of the fitted Gamma distribution[cite: 1]. This provides an accurate, unbiased metric of how unpredictable the winning candidate's performance truly is[cite: 1].

### Chapter 6's Entropy Shrinkage Formula
For a Gamma population $G(\alpha, \beta)$, the true Shannon entropy is $H(\alpha, \beta) = \alpha - \ln \beta + \ln \Gamma(\alpha) + (1-\alpha)\psi(\alpha)$. The post-selection shrinkage estimator for the top candidate $S$ is expressed as[cite: 1]:

$$\hat{H}_S = H_{\text{sample}}(S) - \Delta_{\text{entropy}}(\alpha, \beta, n)$$

$$\hat{H}_S = H_{\text{sample}}(S) - c \cdot \frac{\sigma_H^2}{\sum_{i=1}^{p} (H_i - \bar{H})^2} (H_{\text{sample}}(S) - \bar{H})$$

*(where $H_i$ is the individual candidate entropy, $\bar{H}$ is the grand entropy mean across candidates, and $c$ is the shrinkage scaling constant derived in Chapter 6)*[cite: 1].

---

## 4. Step-by-Step Implementation on TDC Datasets

1. **Load TDC `DrugRes` Data**: Extract drug sensitivity scores ($IC_{50}$ or AUC) across multiple human cell lines.
   ```python

   data = DrugRes(name="GDSC1").get_data()
   # DataFrame columns: ['Drug_ID', 'Drug', 'Cell Line_ID', 'Y']

2. **Fit Gamma Distributions**: For each drug candidate, fit a Gamma distribution to its response readings ($Y$) across cell lines to extract shape ($\alpha$) and scale ($\beta$) parameters.

3. **Select Top Candidates**: Filter candidate drugs achieving the highest average cell-killing efficacy (lowest mean $IC_{50}$ values).

4. **Compute Calibrated Entropy**: Apply shrinkage estimator formula to the raw sample entropy of top candidates to adjust for selection bias[cite: 1].
    ```python
    H_bar = raw_entropies.mean()
    H_dispersion = np.sum((raw_entropies - H_bar) ** 2)
    c_entropy = 1.0

    # Compute post-selection calibrated entropy for top selected candidate
    H_top = raw_entropies[top_candidates[0]]
    penalty = c_entropy * (raw_entropies.var() / H_dispersion) * (H_top - H_bar)
    calibrated_entropy = H_top - penalty

5. **Dual-Criteria Ranking**: Re-rank selected compounds using a dual score: high efficacy combined with low calibrated entropy (ensuring both high power and consistent, predictable safety)[cite: 1].