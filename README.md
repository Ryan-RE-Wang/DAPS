## Overview & Purpose

This repository provides the compiled binary module and necessary encrypted data files required to run the proprietary **DAPS (Digital Arm Performance Scale)** feature extraction and scoring algorithm.

The output is the **DAPS Score**, a single scalar value derived from tri-axial acceleration data. The score quantifies **upper limb motor deficit** for tracking post-stroke rehabilitation recovery.


## Restriction

**This module is provided strictly for non-commercial research use only. Any business or commercial use is explicitly prohibited.**




## Clinical Validation & Impact

The DAPS algorithm has been **rigorously validated**, demonstrating significant clinical utility compared to traditional clinical assessments (e.g., ARAT, FMA-UE). Key performance characteristics include:

* **Exceptional Reliability and Validity:** Demonstrated excellent reliability, sensitivity, concurrent validity, known-groups validity, discriminant validity, and responsiveness.
* **Clinical Trial Efficiency:** Enables a nearly **60% reduction in the required sample size** for clinical trials compared to traditional assessment methods, offering substantial time and resource savings.

More detailed validation information can be found in the attached [manuscript](https://www.medrxiv.org/content/10.1101/2025.01.13.25320461v1). 

## DAPS Score Interpretation

The final DAPS score provides a direct, quantitative measure of upper limb motor condition:

| | Description |
| :--- | :--- |
| **Theoretical Range** | The DAPS score has a theoretical range of **0 to 1**. |
| **Practical Interpretation** | Scores exceeding **1.0** are common and expected for healthy individuals, reflecting neurological intact movement characteristics. |


## Usage 

The **`DAPS.ipynb`** Jupyter Notebook serves as the primary starting point, containing the necessary code structure and instructions to generate the DAPS score.


## Environment

The compiled binary module is version-specific. You must use the exact Python version it was compiled against.

* **Python Version:** **Python 3.11.x** (The compiled `.so` file is linked to the Python 3.11 Application Binary Interface—ABI).
* **Dependencies:** All external Python libraries required (e.g., NumPy, SciPy) are listed in `requirements.txt`.
