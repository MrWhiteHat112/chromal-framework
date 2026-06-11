
# Source: Chatgpt_plan.md
# ChromAL Materials Informatics Framework
## ML-Guided Discovery of Low-DBTT Cr-Based Superalloys

---

# 1. Project Vision

## Objective

Develop a hybrid Physics + Machine Learning framework capable of predicting and optimizing compositions in the Cr-Fe-Ni-Al alloy system to achieve:

- DBTT < 100°C (eventual goal: near room temperature)
- Improved room-temperature ductility
- High-temperature thermomechanical stability
- Oxidation and creep resistance comparable to Inconel variants
- Reduced Nickel dependency

The framework should reduce trial-and-error experimentation using:
- Thermodynamic simulations
- Data-driven ML models
- Experimental feedback loops
- Scientific RAG pipelines

---

# 2. Core Philosophy

This project should NOT rely on massive deep-learning architectures.

Instead, the framework will use:

## Hybrid System Design

### Physics-Based Components
- ThermoCalc
- CALPHAD data
- Phase stability analysis
- Metallurgical constraints

### ML Components
- XGBoost
- Random Forest
- Gaussian Process Regression
- Bayesian Optimization

### AI Components
- Retrieval-Augmented Generation (RAG)
- Literature mining
- Alloy trend extraction
- Experimental documentation assistant

### Human-in-the-Loop
- Experimental validation
- Expert refinement
- Active learning retraining

---

# 3. System Architecture

```text
                ┌────────────────────┐
                │ Research Papers    │
                │ Experimental Data  │
                │ ThermoCalc Output  │
                └─────────┬──────────┘
                          │
                    RAG Knowledge Base
                          │
         ┌────────────────┴────────────────┐
         │                                 │
 Feature Extraction                Literature Insights
(XRD/UTM/EDAX/Charpy)             & Alloying Trends
         │                                 │
         └────────────┬────────────────────┘
                      │
              Feature Database
                      │
         ┌────────────┴────────────┐
         │                         │
  Property Prediction       Bayesian Optimizer
(DBTT, ductility, etc.)     (next compositions)
         │                         │
         └────────────┬────────────┘
                      │
           Suggested Alloy Composition
                      │
              Experimental Validation
                      │
                 Feedback Loop
```

---

# 4. Input Data

## Experimental Inputs

### XRD Data
Purpose:
- Phase identification
- Lattice parameters
- BCC/FCC ratio

Input formats:
- `.xy`
- `.csv`
- raw spectra

---

### EDAX / EDS Data
Purpose:
- Chemical mapping
- Elemental segregation analysis
- Local composition statistics

Input formats:
- SEM-EDS maps
- elemental matrices
- composition tables

---

### Charpy Impact Testing
Purpose:
- DBTT determination

Input:
- Temperature vs impact energy

---

### UTM Data
Purpose:
- Mechanical property extraction

Input:
- Load-displacement curves
- Stress-strain curves

---

# 5. Feature Engineering Strategy

## IMPORTANT:
Raw images and spectra should NOT initially be directly fed into neural networks.

Instead, convert characterization data into engineered metallurgical features.

This:
- Reduces required dataset size
- Improves interpretability
- Enables low-compute training
- Avoids overfitting

---

# 6. Composition Features

## Direct Features
- Cr wt%
- Fe wt%
- Ni wt%
- Al wt%

## Derived Features
- Valence Electron Concentration (VEC)
- Atomic size mismatch
- Mixing entropy
- Electronegativity difference
- Atomic packing factor
- BCC/FCC stabilizing tendency
- Phase stability indicators

---

# 7. XRD Feature Extraction

## Extract:
- Peak positions
- Peak widths
- Phase fractions
- Crystallite size
- Lattice strain
- Preferred orientation
- BCC/FCC phase ratio

## Recommended Tools
- pymatgen
- GSAS-II
- scipy.signal

Example:
```json
{
  "bcc_fraction": 0.72,
  "fcc_fraction": 0.18,
  "grain_size_nm": 48,
  "lattice_strain": 0.012
}
```

---

# 8. EDAX Feature Extraction

## Extract:
- Local composition variance
- Segregation index
- Phase distribution statistics
- Elemental clustering

## Recommended Tools
- OpenCV
- scikit-image
- ImageJ

---

# 9. UTM Feature Extraction

## Extract:
- Yield strength
- Ultimate tensile strength
- Elastic modulus
- Elongation %
- Toughness
- Strain hardening exponent

---

# 10. Target Variables

## Primary Target
- DBTT

## Secondary Targets
- Yield strength
- Oxidation resistance
- Ductility
- Creep resistance
- Toughness

## Optional Classification Labels
- DBTT < 25°C
- DBTT < 100°C
- Brittle / ductile

---

# 11. Machine Learning Models

## Recommended Initial Models

### XGBoost
Primary predictive model.

Advantages:
- Excellent low-data performance
- Fast training
- Interpretable
- Works well on tabular scientific data

---

### Random Forest
Used as:
- Baseline model
- Ensemble model

---

### Gaussian Process Regression (VERY IMPORTANT)

Purpose:
- Small-data learning
- Uncertainty estimation

Critical because:
- Experimental validation is expensive
- Alloy discovery requires confidence estimation

---

# 12. Optimization Engine

## Bayesian Optimization

This is the actual alloy discovery engine.

### Workflow
```text
Composition → ML Model → Predicted DBTT
                        ↓
Bayesian Optimizer selects next composition
```

Advantages:
- Minimizes experimental iterations
- Efficiently explores composition space
- Learns from uncertainty

## Recommended Libraries
- BoTorch
- Ax Platform
- scikit-optimize

---

# 13. ThermoCalc Integration

## Purpose
Generate synthetic datasets and physical priors.

## Outputs
- Phase stability
- Equilibrium phases
- Solidification behavior
- Solvus temperatures
- BCC/FCC coexistence regions

## Usage
ThermoCalc outputs become additional ML features.

---

# 14. RAG System Design

## Objective
Enable AI-assisted scientific reasoning using:
- Research papers
- Handbooks
- Experimental logs
- Technical documentation

---

# 15. RAG Pipeline

```text
PDFs → Chunking → Embeddings → Vector Database
```

## Capabilities
- Semantic literature search
- Alloy trend extraction
- Summarization
- Hypothesis generation

Example queries:
- "What reduces DBTT in BCC Cr alloys?"
- "Role of Ni in Cr-Fe-Al ductility"
- "Methods for stabilizing dual-phase BCC/FCC systems"

---

# 16. Recommended LLM Setup

## DO NOT fine-tune large LLMs initially.

Use:
- Ollama
- Small local models

## Recommended Models
- Mistral 7B
- Llama 3 8B
- Qwen2.5
- DeepSeek

These are lightweight enough for:
- RTX 4050
- Consumer-grade systems

---

# 17. Recommended Software Stack

| Component | Tool |
|---|---|
| Backend | Python |
| ML | scikit-learn |
| Boosting | XGBoost |
| Optimization | BoTorch |
| API | FastAPI |
| Frontend | Streamlit |
| Visualization | Plotly |
| Database | PostgreSQL |
| Vector DB | ChromaDB |
| RAG | LangChain / LlamaIndex |
| LLM Runtime | Ollama |
| Deployment | Docker |

---

# 18. Frontend Design

## Streamlit Dashboard

Users should be able to:
- Upload XRD files
- Upload UTM data
- Enter compositions
- View predicted DBTT
- Visualize stress-strain curves
- Plot optimization trajectories
- Compare compositions

---

# 19. Database Design

## Core Tables

### Composition Table
- Composition ID
- Cr %
- Fe %
- Ni %
- Al %

### Experimental Table
- XRD features
- EDAX features
- UTM features
- DBTT values

### ThermoCalc Table
- Phase fractions
- Stability metrics

### Literature Table
- Paper metadata
- Extracted alloy information

---

# 20. Multi-User Access

## Recommended Setup

### Deployment Options
- Local server
- Docker container
- Cloud VM

### Access
- Browser-based Streamlit app
- Shared PostgreSQL database

---

# 21. Dataset Strategy

## Phase 1 — Literature Mining

Extract:
- Alloy compositions
- DBTT values
- Tensile properties
- Phase information

Sources:
- Research papers
- ASM Handbooks
- Thesis repositories

---

## Phase 2 — ThermoCalc Synthetic Data

Generate:
- Thousands of simulated compositions
- Phase equilibria
- Stability maps

---

## Phase 3 — Experimental Feedback

As experiments are conducted:
- Add real measurements
- Retrain models
- Improve optimizer accuracy

This creates:
## Active Learning Loop

---

# 22. Scientific Hypothesis

The likely path toward reduced DBTT involves:

## Controlled BCC + FCC coexistence

### Why?
Pure BCC Cr systems are brittle.

### Role of Alloying Elements

#### Nickel
- Stabilizes FCC phases
- Improves ductility
- Reduces DBTT

#### Iron
- Adjusts phase balance
- Improves manufacturability

#### Aluminum
- Improves oxidation resistance
- May worsen brittleness if excessive

The ML framework should learn these interactions.

---

# 23. Multi-Objective Optimization

This problem is NOT single-objective.

The framework must balance:
- DBTT
- Strength
- Oxidation resistance
- Creep resistance
- Manufacturability
- Cost

## Solution
Use:
### Pareto Optimization

Outputs:
- Optimal tradeoff compositions
- Composition-performance maps

---

# 24. Development Timeline

## Phase 1 — Infrastructure (Weeks 1–3)
- Setup database
- Setup RAG pipeline
- Build ThermoCalc workflow
- Establish data schema

---

## Phase 2 — Feature Engineering (Weeks 4–6)
- XRD extraction pipeline
- EDAX feature extraction
- UTM curve analysis

---

## Phase 3 — ML Baseline (Weeks 7–8)
- Train Random Forest
- Train XGBoost
- Train Gaussian Process models

---

## Phase 4 — Optimization Engine (Weeks 9–10)
- Bayesian optimization
- Uncertainty estimation
- Composition recommendation

---

## Phase 5 — Frontend/UI (Weeks 11–12)
- Streamlit dashboard
- Visualization tools
- Multi-user integration

---

# 25. Recommended MVP

## Minimal Viable Product

```text
ThermoCalc + Literature Data
            ↓
Feature Engineering
            ↓
XGBoost + Gaussian Process
            ↓
Bayesian Optimizer
            ↓
Composition Recommendation
            ↓
Streamlit Dashboard
            ↓
RAG Literature Assistant
```

---

# 26. What NOT To Do

Avoid:
- Large transformers
- CNN-heavy pipelines
- End-to-end deep learning
- LLM fine-tuning initially
- Massive GPU requirements

These are:
- Data-hungry
- Computationally expensive
- Difficult to maintain
- Risky for student projects

---

# 27. Expected Outcomes

## Technical Outcomes
- Predictive alloy optimization framework
- Reduced experimental iteration count
- Data-driven composition refinement

## Scientific Outcomes
- Understanding of DBTT reduction mechanisms
- Cr-based alloy composition maps
- Publishable materials informatics workflow

## Deliverables
- Working ML framework
- Streamlit web app
- Experimental validation results
- Research paper
- 3D-printed demonstrator component

---

# 28. Final Recommendation

The project's strongest contribution is NOT simply “using AI”.

The real contribution is:

## Building a closed-loop materials discovery framework for low-DBTT Cr-based superalloys.

The most important pillars for success are:
1. High-quality datasets
2. Strong feature engineering
3. Physics-informed ML
4. Bayesian optimization
5. Experimental feedback integration

If executed properly, this framework can become:
- A publishable research platform
- A scalable materials informatics toolkit
- A foundation for future alloy discovery projects




# Source: ChromAL_1Year_Speed_Plan.md
# ChromAL: 1-Year Computational Plan for 0–10°C DBTT Reduction

## 1. Vision & Strategy
To achieve a Ductile-to-Brittle Transition Temperature (DBTT) of **0–10°C** within a **12-month window**, we must pivot from "Trial-and-Error" to **"Predict-and-Verify."** This plan integrates the latest 2025 research (Scripta Materialia Vol. 267) with an Active Learning ML pipeline.

---

## 2. Integrated Roadmap

| Quarter | Phase | Primary Computational Objective | Key Speed Enablers |
| :--- | :--- | :--- | :--- |
| **Q1** | **Data Ingestion** | Build a **Multi-Fidelity Dataset** combining RAG-extracted literature and 100k+ **pyCalphad** simulations. | **pyCalphad + Dask** for massive parallelization; RAG automation. |
| **Q2** | **Surrogate Modeling** | Train **Multi-fidelity Gaussian Process Regression (MF-GPR)** to predict DBTT with uncertainty. | Physics-based descriptors (Rice Ratio, VEC). |
| **Q3** | **Active Discovery** | Run **Bayesian Optimization** to suggest 3–5 "Golden Compositions" for synthesis. | **Hybrid CALPHAD:** Broad pyCalphad screening → High-fidelity Thermo-Calc verification. |
| **Q4** | **Validation & UI** | Reconstruct DBTT curves and deploy a **Streamlit Digital Twin** for team-wide use. | Active learning feedback loop. |

---

## 3. Technical Implementation Details

### A. The "2025 Scripta" Physics Core
Based on the latest findings, our computational search space will be constrained by:
1.  **Fe-Enhanced Solubility:** Use Iron (Fe > 15%) to increase the solubility of Ni and Al in the Cr matrix, enabling higher volume fractions of strengthening B2-NiAl without premature cracking.
2.  **Impurity Scavenging Logic:** Incorporate micro-alloying "Getters" (Ti, Zr, Hf) into the ML model to account for interstitial (N, O, C) purification effects.
3.  **Phase Bounds:** Enforce a strict "No $\sigma$-phase" constraint using a **pyCalphad-driven classifier** trained on 10^5+ points.

### B. Machine Learning Pipeline (Python/BoTorch)
*   **Framework:** Bayesian Optimization with an Ensemble of XGBoost and GPR.
*   **Input Features:** $\{wt\%_{Cr, Fe, Ni, Al, Ti, Re}\}$, $\{VEC\}$, $\{\delta\}$, $\{\Delta H_{mix}\}$, $\{Precipitate\_Volume\_Fraction\}$.
*   **Output:** $DBTT$ (°C), $Yield\ Strength$ (MPa), $Elastic\ Modulus$ (GPa).
*   **Data Strategy:** Use **pyCalphad** to generate "Low-Fidelity" synthetic maps for the entire Cr-Fe-Ni-Al space to pre-train the model.

### C. Acceleration Tactics (Speed is Priority)
*   **Open-Source Scaling:** Replace commercial license bottlenecks with **pyCalphad**. Utilize **Dask** to parallelize 100,000+ equilibrium calculations across all CPU cores in Q1.
*   **Synthetic Pre-training:** Don't wait for lab results. Use pyCalphad synthetic data to "warm up" the ML models.
*   **RAG Data Mining:** Use the existing Llama-based RAG engine to extract DBTT data points from the 2025 "Viewpoint Set" to leapfrog traditional literature review.
*   **Transfer Learning:** Bootstrap the model using existing BCC High-Entropy Alloy (HEA) datasets, then fine-tune for the Cr-Fe-Ni-Al system.

---

## 4. Expected Outcome (Month 12)
*   **Primary:** A verified composition with predicted **DBTT < 10°C**.
*   **Secondary:** A functional **Digital Twin Dashboard** that allows the team to predict stress-strain and Charpy curves for any Cr-based alloy composition.
*   **Hardware Compatibility:** 
    *   **ML & UI:** Pipeline optimized to run on the project's **RTX 4050 (6GB VRAM)**.
    *   **Thermodynamics:** **pyCalphad** calculations optimized for **Multi-core CPU** utilization (Dask/xarray).

---
**"Speed is achieved by failing virtually before succeeding physically."**



# Source: ChromAL_Cloud_Infrastructure_Plan.md
# ChromAL: Cloud Infrastructure & Scalability Plan

## 1. Overview
This plan provides the computational foundation to execute 100,000+ thermodynamic simulations and train high-fidelity surrogate models, overcoming the 6GB VRAM and CPU limitations of local hardware.

## 2. Architecture: "The Simulation Factory"

### Phase A: High-Throughput CALPHAD (Q1)
*   **Engine:** `pyCalphad` + `Dask`
*   **Infrastructure:** AWS EC2 Spot Instances (c6i.large or c7g.medium).
*   **Orchestration:** **Coiled** or **Dask-CloudProvider**.
*   **Workflow:**
    1.  Push TDB (Thermodynamic Database) and composition grid to **AWS S3**.
    2.  Spin up a 50-node Dask Cluster (100+ vCPUs).
    3.  Map equilibrium calculations across the cluster.
    4.  Aggregate results into a single **Apache Parquet** file (Multi-dimensional xarray).
*   **Target:** 100,000 simulations in < 2 hours.

### Phase B: Large-Scale Surrogate Modeling (Q2)
*   **Engine:** `BoTorch` + `GPyTorch` (using KeOps/Linear Operator for $O(N)$ scaling).
*   **Infrastructure:** AWS EC2 **g5.xlarge** (NVIDIA A10G, 24GB VRAM) or **p4d.24xlarge** (NVIDIA A100, 80GB VRAM).
*   **Workflow:**
    1.  Load Parquet data from S3 directly into GPU memory.
    2.  Train **Sparse Gaussian Process Regression (SGPR)** with 1,000–5,000 inducing points.
    3.  Use **Mixed Precision (FP16)** to maximize VRAM efficiency.
*   **Target:** Train a global DBTT surrogate model on 100k points with full uncertainty quantification.

## 3. Data Orchestration Layer
| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Storage** | AWS S3 | Centralized "Data Lake" for TDB files and simulation results. |
| **Format** | Apache Parquet | High-performance, columnar storage; 10x faster than CSV for ML loading. |
| **Registry** | MLFlow | Track model versions, hyperparameters, and DBTT accuracy metrics. |

## 4. Cost Management & Optimization
*   **Spot Instances:** Mandatory for Phase A (70-90% cost reduction).
*   **Auto-Termination:** Scripts configured to shut down clusters immediately upon task completion to prevent "idle billing."
*   **Regional Selection:** Deploy in `us-east-1` or `us-west-2` for lowest spot pricing and highest instance availability.

## 5. Deployment Strategy (Month 1-3)
1.  **Containerization:** Package the environment (pyCalphad, Dask, BoTorch, TDB files) into a **Docker** image.
2.  **Local Dev:** Verify the pipeline on a 100-point sample using the RTX 4050.
3.  **Cloud Burst:** Trigger the 100k run via a single CLI command using the verified Docker image.

---
**"Scale the compute to match the complexity of the physics."**



# Source: ChromAL_Extensive_Plan.md
# ChromAL Master Plan: AI-Augmented Materials Discovery
**Project:** Discovery of Low-DBTT Cr-Fe-Ni-Al Superalloys
**Target Deadline:** July 31, 2026
**Framework Version:** 2.0 (Composition-First & Robust)

---

## 1. Executive Summary
ChromAL is a hybrid Physics + Machine Learning framework designed to accelerate the discovery of Chromium-based superalloys with a Ductile-to-Brittle Transition Temperature (DBTT) below 100°C. This plan outlines a two-month "Assembly & Deployment" strategy tailored for a team leveraging AI tools to bypass traditional ML training requirements.

---

## 2. System Architecture: "The Robust Oracle"
The framework is restructured into three modular layers to ensure "fix-it-and-forget-it" stability.

### Layer 1: The Sanity Filter (Input Validation)
*   **Purpose:** Prevent unphysical data from entering the model.
*   **Mechanism:** Pydantic-based schema validation.
*   **Rules:** 
    *   $\sum \text{at\%} = 100 \pm 0.1$.
    *   Composition ranges: Cr (50-80), Fe (5-25), Ni (5-25), Al (2-12).
    *   Physical bounds: Strength > 0, DBTT > -273°C.

### Layer 2: The ML Predictor Core
*   **Approach:** Composition-First (Physics-Informed).
*   **Features:** VEC, Atomic Size Mismatch ($\delta$), Mixing Enthalpy ($\Delta H_{mix}$), Electronegativity ($\Delta\chi$).
*   **Primary Model:** XGBoost (Tabular Accuracy).
*   **Uncertainty Model:** Gaussian Process Regression (GPR) via `GPyTorch`.

### Layer 3: The Deployment Layer
*   **Interface:** Streamlit.
*   **Deployment:** Streamlit Community Cloud (Public/Free) or Local Network Hosting.

---

## 3. Technology Stack & Resources

| Component | Tool / Platform | Cost | Why? |
| :--- | :--- | :--- | :--- |
| **Language** | Python 3.10+ | Free | Standard for AI/ML. |
| **Physics Features** | `matminer` / `pymatgen` | Free | Instant featurization from composition. |
| **ML Engine** | `scikit-learn`, `XGBoost` | Free | Robust, handles small datasets. |
| **Optimization** | `BoTorch` | Free | Suggests next best experiments. |
| **RAG/LLM** | Ollama (Local) | Free | Private literature mining on RTX 4050. |
| **UI Framework** | Streamlit | Free | Zero-install web interface. |
| **Deployment** | Streamlit Community Cloud | Free | Shared access via URL (GitHub link). |
| **Database** | SQLite + Pandas | Free | Simple, version-controlled with Git. |

---

## 4. Phase-by-Phase Execution Plan

### Phase 1: Data Infrastructure & RAG (June 1 – June 15)
*   **Goal:** Build the "Master CSV" and Knowledge Base.
*   **Tasks:**
    1.  Use RAG (Ollama + LlamaIndex) to scrape DBTT and Tensile data from 50+ Cr-alloy papers.
    2.  Consolidate into `master_dataset.csv`.
    3.  Compute physics descriptors (VEC, $\delta$) for all rows using `matminer`.
*   **Deliverable:** Validated dataset with at least 80 literature points.

### Phase 2: The "Sanity Filter" & Baseline Model (June 16 – June 30)
*   **Goal:** Build the predictive engine with robustness.
*   **Tasks:**
    1.  Code the Pydantic validation script to reject "bad" inputs.
    2.  Train XGBoost on literature data.
    3.  Implement "Leave-One-Out" Cross-Validation to get honest accuracy metrics.
*   **Deliverable:** A command-line script that predicts DBTT $\pm$ 20°C.

### Phase 3: Web Interface & Shared Access (July 1 – July 15)
*   **Goal:** Move from local scripts to a shared URL.
*   **Tasks:**
    1.  Build the Streamlit UI (Input sliders for Cr, Fe, Ni, Al).
    2.  Add visualization (SHAP plots to show element influence).
    3.  Deploy to **Streamlit Community Cloud** (linked to your GitHub).
*   **Deliverable:** A URL (e.g., `chromal.streamlit.app`) accessible by the whole team.

### Phase 4: Refinement & "Fix-it-and-Forget-it" (July 16 – July 31)
*   **Goal:** Hardening the system for experimental use.
*   **Tasks:**
    1.  Integration of ThermoCalc results as a "Hard Mask" (rejecting non-BCC compositions).
    2.  Final UI polish for the **Delta Expo**.
    3.  Automated "Log File" creation: Every prediction is saved to a shared SQLite DB for later audit.
*   **Deliverable:** Production-ready framework.

---

## 5. How to Avoid "The Tweaking Loop"
To ensure the framework doesn't need constant maintenance:
1.  **Strict Typing:** Use Python type hints and Pydantic. If a user enters "ten" instead of 10, the app should catch it before it crashes the model.
2.  **Model Versioning:** Save your model as a `.pkl` or `.joblib` file with a version number (e.g., `model_v1_june30.pkl`). Do not retrain on every click.
3.  **Error Messages for Humans:** Instead of "Traceback Error," show: *"Warning: Chromium content too low for this model's validity range."*

---

## 6. Zero-Install Collaborative Setup
1.  **GitHub is the Source of Truth:** All code and the `requirements.txt` live on GitHub.
2.  **One Deployment, Many Users:**
    *   Go to [share.streamlit.io](https://share.streamlit.io).
    *   Connect your repo.
    *   The app will spin up its own environment.
    *   The team just opens the link on their laptops/phones. No local Python needed.

---
**"Physics provides the limits; ML finds the paths; Streamlit delivers the results."**



# Source: ChromAL_Extensive_Plan.tex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{geometry}
\usepackage{hyperref}
\usepackage{booktabs}
\usepackage{amsmath}
\usepackage{titlesec}
\usepackage{xcolor}

\geometry{left=25mm,right=25mm,top=25mm,bottom=25mm}
\hypersetup{colorlinks=true, linkcolor=blue, urlcolor=cyan}

\title{\textbf{ChromAL Master Plan: AI-Augmented Materials Discovery}}
\author{ChromAL Research Team \\ CFI / 3DP Club, IIT Hyderabad}
\date{Target Deadline: July 31, 2026}

\begin{document}

\maketitle

\section{Executive Summary}
ChromAL is a hybrid Physics + Machine Learning framework designed to accelerate the discovery of Chromium-based superalloys with a Ductile-to-Brittle Transition Temperature (DBTT) below 100$^{\circ}$C. This plan outlines a two-month ``Assembly \& Deployment'' strategy tailored for a team leveraging AI tools to bypass traditional ML training requirements while ensuring robustness and shared accessibility.

\section{System Architecture: ``The Robust Oracle''}
The framework is restructured into three modular layers to ensure ``fix-it-and-forget-it'' stability and prevent physical hallucinations.

\subsection{Layer 1: The Sanity Filter (Input Validation)}
\begin{itemize}
    \item \textbf{Purpose:} Prevent unphysical data from entering the model.
    \item \textbf{Mechanism:} Pydantic-based schema validation.
    \item \textbf{Rules:} 
    \begin{itemize}
        \item $\sum \text{at\%} = 100 \pm 0.1$.
        \item Composition ranges: Cr (50-80), Fe (5-25), Ni (5-25), Al (2-12).
        \item Physical bounds: Strength $>$ 0, DBTT $>$ -273$^{\circ}$C.
    \end{itemize}
\end{itemize}

\subsection{Layer 2: The ML Predictor Core}
\begin{itemize}
    \item \textbf{Approach:} Composition-First (Physics-Informed).
    \item \textbf{Features:} VEC, Atomic Size Mismatch ($\delta$), Mixing Enthalpy ($\Delta H_{mix}$), Electronegativity ($\Delta\chi$).
    \item \textbf{Primary Model:} XGBoost (Tabular Accuracy).
    \item \textbf{Uncertainty Model:} Gaussian Process Regression (GPR) via \texttt{GPyTorch}.
\end{itemize}

\subsection{Layer 3: The Deployment Layer}
\begin{itemize}
    \item \textbf{Interface:} Streamlit Web UI.
    \item \textbf{Deployment:} Streamlit Community Cloud (Public/Free) or Local Network Hosting.
\end{itemize}

\section{Technology Stack \& Resources}

\begin{table}[h!]
\centering
\begin{tabular}{@{}llll@{}}
\toprule
\textbf{Component} & \textbf{Tool / Platform} & \textbf{Cost} & \textbf{Rationale} \\ \midrule
Physics Features & \texttt{matminer} / \texttt{pymatgen} & Free & Instant descriptors from compo. \\
ML Engine & \texttt{scikit-learn}, \texttt{XGBoost} & Free & Robust, handles small datasets. \\
RAG/LLM & Ollama (Local) & Free & Private mining on RTX 4050. \\
UI Framework & Streamlit & Free & Zero-install web interface. \\
Deployment & Streamlit Cloud & Free & Shared access via URL. \\ \bottomrule
\end{tabular}
\end{table}

\section{Implementation Roadmap}

\subsection{Phase 1: Data Infrastructure \& RAG (June 1 -- June 15)}
\begin{itemize}
    \item Use RAG (Ollama) to extract DBTT/Tensile data from 50+ papers.
    \item Consolidate into \texttt{master\_dataset.csv}.
    \item Featurize using \texttt{matminer}.
\end{itemize}

\subsection{Phase 2: Sanity Filter \& Baseline (June 16 -- June 30)}
\begin{itemize}
    \item Code the Pydantic validation script.
    \item Train baseline XGBoost with Leave-One-Out Cross-Validation.
\end{itemize}

\subsection{Phase 3: Web UI \& Cloud Deployment (July 1 -- July 15)}
\begin{itemize}
    \item Build Streamlit UI with SHAP interpretability plots.
    \item Deploy to Streamlit Community Cloud (GitHub linked).
\end{itemize}

\subsection{Phase 4: Refinement \& Hardening (July 16 -- July 31)}
\begin{itemize}
    \item Integrate ThermoCalc ``Phase Stability Mask.''
    \item Final UI polish for Delta Expo.
    \item Setup SQLite automated logging of all predictions.
\end{itemize}

\section{Robustness \& Collaborative Setup}
To ensure the framework doesn't need constant maintenance, we implement \textbf{Strict Typing} and \textbf{Model Versioning}. For team access, the \textbf{Zero-Install Strategy} is employed: the app is hosted on a central URL, meaning no local Python setup is required for team members to run predictions.

\end{document}



# Source: ChromAL_Implementation_Plan.md
# ChromAL: Data-Driven Superalloy Discovery Framework
## Implementation Plan & Technical Architecture

### 1. Recommended ML Architecture
To balance the constraints of sparse metallurgical data and local hardware (RTX 4050), a hybrid approach is recommended:

*   **Property Prediction (DBTT & Strength):**
    *   **Core Model:** Ensemble of **XGBoost** and **Random Forest**. Tree-based models outperform deep learning on small, tabular materials datasets and handle non-linear relationships effectively.
    *   **Symbolic Regression:** Use `PySR` to discover interpretable mathematical formulas governing alloy behavior, serving as a "physics-informed" validator.
*   **Generative Synthetic Plots (Stress-Strain Curves):**
    *   **Core Model:** **Variational Autoencoder (VAE)**.
    *   **Mechanism:** Learn a latent representation of Stress-Strain curves from experimental data. The decoder generates new curves conditioned on the specific alloy composition.
*   **Knowledge Base & RAG (Literature Synthesis):**
    *   **LLM:** **Llama-3 (8B)** or **Mistral-v0.2 (7B)** quantized to 4-bit via **Ollama**.
    *   **Vector Database:** **ChromaDB** for local storage and retrieval of research papers and lab reports.
    *   **Search API:** **Tavily API** integration for real-time extraction of experimental data from web sources.

### 2. Data Pipeline & Feature Engineering
*   **EDAX (Chemical Mapping):** Convert raw percentages into physical descriptors (average atomic radius, valence electron concentration, electronegativity) using the **Magpie** feature set via the `matminer` library.
*   **XRD (Crystal Structure):** Extract 1D intensity arrays and identify peaks. Featurize data into lattice parameters, phase fractions (BCC/FCC), and grain size estimates (Scherrer equation).
*   **UTM (Mechanical Curves):** Normalize curves to a fixed coordinate space (e.g., 200 points) using interpolation to ensure uniform input for the generative models.

### 3. Tooling & Tech Stack
*   **Language:** Python 3.10+
*   **Data/ML:** `pandas`, `matminer`, `scikit-learn`, `xgboost`, `PyTorch` (for VAE).
*   **Local AI:** Ollama, LangChain, ChromaDB.
*   **Interface:** **Streamlit** (for a fast, Python-based web UI).
*   **Optimization:** CUDA-optimized libraries to leverage the RTX 4050 GPU.

### 4. Phased Implementation Roadmap

| Phase | Timeline | Key Deliverables |
| :--- | :--- | :--- |
| **Phase 1: Ingestion** | Weeks 1-2 | Local RAG setup (Ollama + PDFs); Standardized CSV data warehouse. |
| **Phase 2: Modeling** | Weeks 3-4 | XGBoost DBTT predictor; Feature engineering via `matminer`. |
| **Phase 3: Synthesis** | Weeks 5-6 | VAE implementation for synthetic Stress-Strain curve generation. |
| **Phase 4: Deployment** | Weeks 7-8 | Streamlit Dashboard; Multi-user access; Final composition optimization. |

---
**Prepared for:** 3DP Club ChromAL Research Team
**Hardware Target:** RTX 4050 Laptop GPU (6GB VRAM)



# Source: ChromAL_Implementation_Steps.md
# ChromAL Discovery Framework: Step-by-Step Implementation Guide

This guide provides a granular, week-by-week technical roadmap for building the ChromAL ML Discovery Framework.

---

### Phase 1: Foundation & Knowledge (Weeks 1-2)
**Objective:** Establish the data environment and a searchable literature knowledge base.

*   **Task 1.1: Environment & Directory Structure**
    *   Set up a Python virtual environment.
    *   Organize folders: `/data` (experimental results), `/research` (PDF papers), `/app` (Streamlit code), `/models` (saved weights).
*   **Task 1.2: Data Schema Definition**
    *   Create a `master_data.csv` template with standardized headers: `Al_wt`, `Cr_wt`, `Fe_wt`, `Ni_wt`, `Structure`, `DBTT_C`, `Yield_MPa`.
*   **Task 1.3: RAG Pipeline Implementation**
    *   Implement PDF text extraction using `PyMuPDF`.
    *   Set up a vector store (`ChromaDB` or `FAISS`) to index research papers.
    *   Integrate a search agent using `LangChain` to query both local papers and the web.

---

### Phase 2: The Surrogate Engine (Weeks 3-4)
**Objective:** Develop the ML model that maps composition to mechanical properties.

*   **Task 2.1: Metallurgical Feature Engineering**
    *   Script calculations for: Valence Electron Concentration (VEC), Atomic Size Difference (delta), and Electronegativity difference.
*   **Task 2.2: Surrogate Model Training**
    *   Implement a **Gaussian Process Regressor (GPR)** using `Scikit-Learn`.
    *   Train on available literature data for Cr-systems to create a baseline model.
*   **Task 2.3: Curve Prediction Logic**
    *   Develop a module to predict sigmoidal DBTT transition parameters rather than single temperature points.
    *   Implement Hollomon Equation constants (K, n) prediction for stress-strain curves.

---

### Phase 3: Active Learning & UI (Weeks 5-6)
**Objective:** Build the interactive "Discovery" interface and optimization loop.

*   **Task 3.1: Bayesian Optimization Loop**
    *   Integrate `BayesianOptimization` library.
    *   Define the "Objective Function": Minimize DBTT while keeping Yield Strength > Inconel baseline.
*   **Task 3.2: Streamlit Dashboard Construction**
    *   Create a "Prediction Dashboard": Input composition sliders → Output predicted property charts (Plotly).
    *   Create a "Recommendation Dashboard": AI suggests the top 5 compositions for the next experimental batch.

---

### Phase 4: Validation & Handover (Weeks 7-8)
**Objective:** Connect the framework to lab workflows and deploy.

*   **Task 4.1: Retraining Workflow**
    *   Build a UI feature to upload new lab results.
    *   Enable "Incremental Learning" where the GPR model updates its weights as new experimental rows are added.
*   **Task 4.2: Team Integration**
    *   Sync findings to the team Obsidian/Markdown wiki.
    *   Add automated PDF report generation for predicted compositions.
*   **Task 4.3: Deployment**
    *   Deploy the framework to **HuggingFace Spaces** or a local server.
    *   Conduct a "User Acceptance Test" with the metallurgy team.



# Source: ChromAL_ML_Architecture.md
# ChromAL: ML Framework Architecture for Cr-Fe-Ni-Al Alloy Discovery
**Materials Informatics & Machine Learning Architect's Report**
*Prepared for the ChromAL Research Team — CFI / 3DP Club, IIT*

---

## Executive Summary

The ChromAL system requires a **three-layer hybrid architecture**: a physics-guided property predictor, a generative curve synthesizer, and a RAG-powered literature engine — all unified behind a single Streamlit interface. This stack runs fully on an RTX 4050 (6 GB VRAM), requires no paid APIs, and is designed so that non-ML team members (CC and Doc groups) can interact with it through a GUI without writing a single line of code.

The primary ML target is **DBTT prediction and composition optimization** in the Cr-Fe-Ni-Al system, with secondary outputs being synthetic stress-strain and DBTT trajectory curves for compositions the team has not yet synthesized.

---

## 1. System Architecture Recommendation

### 1.1 Overall Philosophy: "Selective Reiteration" Made Concrete

Your proposal already identifies the right principle. Here is how to formalize it into software modules:

```
┌─────────────────────────────────────────────────────────────────┐
│                     ChromAL ML Stack                             │
│                                                                  │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │  Module A    │    │  Module B    │    │  Module C        │  │
│  │  RAG-LLM     │    │  Property    │    │  Curve           │  │
│  │  Literature  │◄──►│  Predictor   │◄──►│  Generator       │  │
│  │  Engine      │    │  (XGB + NN)  │    │  (CVAE)          │  │
│  └──────┬───────┘    └──────┬───────┘    └──────────────────┘  │
│         │                  │                      │              │
│         └──────────────────▼──────────────────────┘             │
│                    ┌──────────────┐                              │
│                    │  Streamlit   │                              │
│                    │  Dashboard   │                              │
│                    └──────────────┘                              │
└─────────────────────────────────────────────────────────────────┘
```

---

### Module A — RAG Literature Engine (SLM + Vector Store)

**What it does:** Answers questions like *"What is the effect of Al content on DBTT in BCC Cr alloys?"* by searching your local PDF corpus and the web, then synthesizing an answer with citations.

**Why not a full LLM?** GPT-4-class models need 24+ GB VRAM. Instead, use **Mistral-7B-Instruct** (Q4 quantized ≈ 4 GB VRAM) via **Ollama**, which runs comfortably on your RTX 4050.

**Architecture:**
- **Embedding model:** `nomic-embed-text` (Ollama, CPU-side) — converts PDFs to searchable vectors
- **Vector store:** ChromaDB (local, no server needed)
- **LLM:** Mistral-7B or Phi-3-mini via Ollama
- **Orchestration:** LlamaIndex (simpler for students than LangChain)
- **Web search:** Tavily API (free tier, 1000 searches/month) or DuckDuckGo fallback

**Key design choice — why RAG over fine-tuning?**
Fine-tuning requires thousands of domain examples and hours of compute. RAG just indexes your PDFs and retrieves relevant chunks at query time — no training, near-zero cost, immediately useful. You can add new papers by dropping them in a folder.

---

### Module B — Property Predictor (XGBoost Ensemble + Physics Constraints)

**What it does:** Given a composition (Cr%, Fe%, Ni%, Al%) + optional ThermoCalc phase fraction data, it predicts DBTT, tensile strength, and oxidation resistance class.

**Why XGBoost + Neural Network ensemble, not a pure deep NN?**

| Factor | XGBoost | Small NN | Why Ensemble Wins |
|--------|---------|----------|-------------------|
| Training data needed | ~50–200 rows | ~500+ rows | You start with <100 samples |
| Interpretability | High (SHAP) | Low | Critical for materials science |
| Overfitting risk | Low | High | Small dataset problem |
| Uncertainty quantification | Via bootstrapping | Via MC Dropout | Both feasible |

The strategy is:
1. **XGBoost** as the primary predictor (robust, interpretable, handles tabular data)
2. **Small MLP** (2–3 hidden layers) as secondary predictor
3. **Ensemble** their outputs via weighted averaging, where weights are updated as more data arrives
4. **SHAP values** for every prediction — tells the team *which* element had the most influence on DBTT reduction

**Physics constraints (the "physics-informed" layer):**
Rather than a full PINN (computationally expensive), inject physics via soft constraints in the loss function:
- Penalize compositions where Cr+Fe+Ni+Al ≠ 100 at%
- Penalize predicted DBTT improvements that violate known thermodynamic limits (cross-referenced with ThermoCalc phase stability windows)
- This keeps the model from recommending physically impossible alloys

**Bayesian Optimization for composition search:**
Once the predictor is trained, use **BoTorch** (PyTorch-based) to run Bayesian Optimization — it efficiently samples the composition space, asks the model *"what is the best next composition to test?"*, and guides experimental decisions. This replaces brute-force grid search with intelligent, uncertainty-aware exploration.

---

### Module C — Curve Generator (Conditional VAE)

**What it does:** Generates plausible stress-strain curves and DBTT temperature trajectories for compositions the team has not yet synthesized — useful for presentations, proposals, and pre-screening.

**Why a Conditional VAE (CVAE) and not a GAN?**
- GANs require much more data and are notoriously unstable to train (mode collapse is common)
- CVAEs are stable, easier to train on small datasets (30–50 curves is enough to start)
- CVAEs provide a latent space — you can smoothly interpolate between curve shapes as composition changes, which is scientifically meaningful
- RTX 4050 can train a CVAE in under 2 hours

**Conditioning inputs:** Cr%, Fe%, Ni%, Al%, test temperature
**Output:** Reconstructed/generated load-displacement or stress-strain curve as a numpy array, plotted via matplotlib

**Important caveat to communicate to the team:** Generated curves are *physically plausible estimates*, not ground truth. They must always be validated experimentally and labeled clearly in presentations.

---

## 2. Data Pipeline & Feature Engineering

### 2.1 Input Sources and Their Treatment

#### XRD Data → Phase Features
Raw XRD pattern (2θ vs. intensity) must be converted to a fixed-length feature vector.

**Step-by-step pipeline:**
1. **Background subtraction** — use `pymatgen`'s `Pattern` class or manual linear baseline
2. **Peak finding** — `scipy.signal.find_peaks` with tuned prominence threshold
3. **Phase identification** — match peaks against ICDD database using `pymatgen.analysis.diffraction`
4. **Feature extraction** — encode as:
   - Phase fractions (BCC_Cr %, σ-phase %, Laves %, etc.)
   - Lattice parameter `a` (BCC peak shift indicates solid solution content)
   - FWHM of principal BCC peak (proxy for microstrain / grain size)
   - Number of secondary phases present (binary flag vector)

**Output:** A ~15-dimensional vector per sample

#### EDAX Data → Composition Features
EDAX gives you elemental weight% maps. Convert to at% using atomic masses.

**Feature engineering:**
- Raw at%: `[Cr_at%, Fe_at%, Ni_at%, Al_at%]`
- Derived features (add these — they encode physical intuition):
  - Cr/Ni ratio (key DBTT driver)
  - Al/(Cr+Fe) ratio (Al stabilizes BCC, reduces DBTT)
  - Valence electron concentration (VEC) = Σ(xᵢ × VECᵢ) — predicts BCC vs FCC stability
  - Atomic size mismatch (δ) = √(Σ xᵢ(1 - rᵢ/r̄)²) — predicts lattice distortion / hardening
  - Mixing entropy ΔSmix = -R Σ(xᵢ ln xᵢ) — high-entropy alloy parameter
  - Electronegativity difference Δχ

**Output:** ~12-dimensional physics-informed feature vector — this is where domain knowledge pays off.

#### UTM Curves → Mechanical Features
Raw load-displacement curves need both feature extraction (for tabular ML) AND curve-level encoding (for the CVAE).

**For tabular ML (Module B):**
- Yield strength (0.2% offset method — automate with a script)
- Ultimate tensile strength
- Elongation at fracture
- Work hardening exponent n (from log-log plot of true stress vs. true strain)
- Area under curve (toughness proxy)

**For CVAE (Module C):**
- Normalize curves to [0,1] in both axes
- Resample to fixed length (256 points) using linear interpolation
- Store as numpy arrays of shape `(N_samples, 256, 2)`

#### Charpy/DBTT Data
- DBTT is determined from the ductile-to-brittle transition curve (absorbed energy vs. temperature)
- Fit a tanh function: `E(T) = (E_upper + E_lower)/2 + (E_upper - E_lower)/2 × tanh((T - DBTT)/C)`
- DBTT = inflection point of this fit
- Report with uncertainty bounds (±σ from the fit)

#### ThermoCalc Output → Thermodynamic Features
ThermoCalc gives phase fractions and stability windows as a function of T and composition. Extract:
- Phase fraction of BCC at 25°C (room temp stability)
- Solvus temperature of σ-phase (embrittling — want to keep low)
- Liquidus and solidus temperatures
- These feed directly as features into Module B

---

### 2.2 Master Feature Vector

Each sample (one alloy composition + one characterization run) becomes:

```
X = [Cr_at%, Fe_at%, Ni_at%, Al_at%,        # Raw composition (4)
     Cr/Ni, Al/(Cr+Fe), VEC, δ, ΔSmix, Δχ,  # Derived physics (6)
     BCC_frac, sigma_frac, a_lattice, FWHM,  # XRD features (4)
     TC_BCC_frac, TC_sigma_solvus,           # ThermoCalc (2)
     YS, UTS, elongation, toughness, n]      # Mechanical (5)

y = [DBTT, oxidation_class]                  # Targets (2)
```

Total: ~21 input features, 2 targets. With 50–150 samples, XGBoost handles this comfortably.

---

### 2.3 Data Augmentation (Critical for Small Datasets)

You will start with very few experimental points. Use these strategies:

1. **Literature data scraping:** Use the RAG engine to extract tabular DBTT, composition, and property data from your PDF corpus. Tools: `pdfplumber` for table extraction, manual curation into a CSV.
2. **ThermoCalc virtual experiments:** Generate 500+ composition points computationally; use their phase fractions as features but label them with "ThermoCalc-predicted" flag so the model knows they're lower quality.
3. **Gaussian noise augmentation:** Add ±1–2 at% noise to experimental compositions to create synthetic neighbors — valid because compositions are never perfectly precise anyway.
4. **SMOGN for regression:** If DBTT distribution is skewed (few low-DBTT examples), use SMOGN (Synthetic Minority Over-sampling for Regression with Gaussian Noise) to balance it.

---

## 3. Step-by-Step Implementation Plan

### Phase 0 — Setup & Data Infrastructure (Month 1, Week 1–2)
*Owner: MI Group + Doc Group*

**Tasks:**
- [ ] Install Ollama + pull `mistral:7b-instruct-q4_K_M` and `nomic-embed-text`
- [ ] Set up conda environment with all dependencies (requirements file provided in Section 4)
- [ ] Set up shared Git repository (GitHub) — all team members commit here
- [ ] Create folder structure:
  ```
  chromal/
  ├── data/
  │   ├── raw/          # EDAX CSVs, XRD .xy files, UTM .csv files
  │   ├── pdfs/         # Research papers for RAG
  │   └── processed/    # Master feature matrix (master_dataset.csv)
  ├── models/           # Saved model checkpoints
  ├── notebooks/        # Jupyter exploratory notebooks
  ├── src/
  │   ├── rag/          # Module A code
  │   ├── predictor/    # Module B code
  │   ├── generator/    # Module C code
  │   └── ui/           # Streamlit app
  └── reports/
  ```
- [ ] Ingest first 10–15 papers into ChromaDB via the RAG pipeline
- [ ] Create `master_dataset.csv` template with all columns defined

**Deliverable:** Working RAG chatbot you can ask "what does literature say about Al content effect on Cr-DBTT?"

---

### Phase 1 — Literature Mining & Baseline Data (Month 1–2)
*Owner: Doc Group + MI Group*

**Tasks:**
- [ ] Use RAG engine to extract every reported DBTT value + composition from your PDF corpus — curate into `literature_dbtt.csv` (target: 50–100 rows)
- [ ] Run ThermoCalc on a grid of Cr-Fe-Ni-Al compositions (fix Cr at 60–80%, sweep Fe/Ni/Al) — extract phase fractions into `thermocalc_grid.csv` (target: 200–500 rows)
- [ ] Write XRD processing script: `src/predictor/xrd_features.py`
- [ ] Write EDAX processing script: `src/predictor/edax_features.py`
- [ ] Write UTM curve processing script: `src/predictor/utm_features.py`
- [ ] First ML experiment: train XGBoost on literature data only, evaluate with leave-one-out cross-validation (LOO-CV, appropriate for tiny datasets), report RMSE on DBTT
- [ ] Run SHAP analysis on the literature-trained model — what features matter most?

**Deliverable:** Literature-trained baseline model + SHAP feature importance plot + a CC Group briefing on which compositions ThermoCalc flags as most promising.

---

### Phase 2 — Prototype Synthesis + First Experimental Loop (Month 3–4)
*Owner: CC Group, with MI Group on analysis*

**Tasks:**
- [ ] CC Group synthesizes 3–5 compositions chosen by Bayesian Optimization from Phase 1
- [ ] Characterize: XRD → phase features, EDAX → composition features, UTM → mechanical features
- [ ] Add experimental data to `master_dataset.csv`
- [ ] Retrain XGBoost + MLP ensemble on combined literature + experimental data
- [ ] First CVAE training run on UTM curves (even 5 curves is enough to begin)
- [ ] Evaluate: does the model's DBTT prediction match experimental values? Update weights accordingly.
- [ ] Bayesian Optimization suggests next 3–5 compositions to synthesize

**Deliverable:** First "closing of the loop" — experimental data feeds back into ML, next composition suggestions generated. Interim report to faculty.

---

### Phase 3 — Model Maturation & Composition Optimization (Month 5–6)
*Owner: MI Group*

**Tasks:**
- [ ] By now: 15–25 experimental data points. Retrain ensemble. Expect meaningful DBTT predictions.
- [ ] Run BoTorch acquisition function (Expected Improvement) targeting DBTT < 100°C
- [ ] CVAE: retrain on all available curves. Begin generating synthetic curves for promising compositions.
- [ ] Physics constraint layer: add composition-sum and phase-stability penalties to prediction pipeline
- [ ] Uncertainty quantification: implement MC Dropout in MLP and bootstrap ensemble in XGBoost. Report predictions as "DBTT = 87°C ± 12°C" style intervals.
- [ ] Benchmark: compare your best composition's predicted properties vs. Inconel 718 targets from the appendix (Max service temp 900°C, tensile strength 1000+ MPa)

**Deliverable:** Composition shortlist (top 3–5) with uncertainty-quantified property predictions + synthetic stress-strain curves for each.

---

### Phase 4 — Final Synthesis, Validation & UI Polish (Month 7–8)
*Owner: All groups*

**Tasks:**
- [ ] CC Group: synthesize final optimized composition(s), full thermomechanical characterization
- [ ] MI Group: final model evaluation. Compute: MAE on DBTT, R² for tensile strength, confusion matrix for oxidation class
- [ ] 3D-printed turbine blade component (as per proposal)
- [ ] Finalize Streamlit dashboard — ensure non-ML users can run predictions via the UI
- [ ] Doc Group: begin LaTeX research paper draft using RAG-assisted literature synthesis
- [ ] Prepare Delta Expo demonstration: live composition input → model predicts DBTT → show synthetic curve

**Deliverable:** Final optimized alloy + validated ML framework + working demo-ready UI.

---

### Phase 5 — Delta Expo & Publication (Month 9)
*Owner: All groups*

**Tasks:**
- [ ] Delta Expo: live demonstration of ML framework predicting properties for novel inputs
- [ ] Finalize and submit research paper
- [ ] Archival: clean up codebase, write README, push to GitHub

---

## 4. Tooling & Tech Stack

### 4.1 Core Python Environment

```bash
# Create environment
conda create -n chromal python=3.11
conda activate chromal

# Core ML
pip install xgboost lightgbm scikit-learn shap botorch torch torchvision

# Materials science
pip install pymatgen matminer mp-api

# RAG stack
pip install llama-index llama-index-vector-stores-chroma chromadb
pip install llama-index-embeddings-ollama llama-index-llms-ollama

# Data processing
pip install pandas numpy scipy pdfplumber openpyxl

# Visualization + UI
pip install streamlit plotly matplotlib seaborn

# Utilities
pip install python-dotenv tqdm loguru pytest
```

### 4.2 Model-by-Model Stack Summary

| Module | Model | Library | VRAM Usage | Training Time (RTX 4050) |
|--------|-------|---------|------------|--------------------------|
| RAG Engine | Mistral-7B-Q4 | Ollama | ~4 GB | N/A (inference only) |
| RAG Embeddings | nomic-embed-text | Ollama | ~0.5 GB | N/A |
| Property Predictor | XGBoost ensemble | xgboost + sklearn | CPU only | < 5 min |
| Property Predictor | Small MLP (3 layers) | PyTorch | < 0.5 GB | < 30 min |
| Curve Generator | CVAE | PyTorch | < 1 GB | 1–2 hrs |
| Composition Search | Bayesian Opt | BoTorch | < 0.5 GB | < 10 min |

**Total simultaneous VRAM budget:** ~6 GB — fits comfortably on RTX 4050. Run Mistral and training separately (not simultaneously) to be safe.

### 4.3 Alternative LLMs (if Mistral-7B is too slow)

| Model | VRAM | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| Phi-3-mini (3.8B Q4) | 2.5 GB | Fast | Good | Quick Q&A |
| Mistral-7B Q4 | 4 GB | Medium | Very Good | **Recommended** |
| Llama-3-8B Q4 | 5 GB | Medium | Excellent | Best accuracy |
| Gemma-2B | 2 GB | Very Fast | Moderate | Low-memory fallback |

### 4.4 Streamlit UI Layout

The dashboard should have four tabs — one per workflow that each team sub-group uses:

**Tab 1 — Literature Chat (Doc Group + everyone)**
- Chat interface with the RAG engine
- "Sources" expander showing which papers were cited
- "Add Papers" button to drop new PDFs into the corpus

**Tab 2 — Composition Predictor (CC Group)**
- Four sliders: Cr%, Fe%, Ni%, Al% (locked to sum to 100%)
- "Predict" button → outputs DBTT ± uncertainty, tensile strength, oxidation class
- SHAP waterfall plot explaining which element drove the prediction

**Tab 3 — Composition Optimizer (MI Group)**
- Target DBTT input field (e.g., "< 80°C")
- "Find Optimal Composition" button → runs Bayesian Optimization
- Outputs top-5 recommended compositions as a ranked table
- Download button for CSV

**Tab 4 — Curve Generator (all)**
- Composition inputs → generates synthetic stress-strain curve
- Overlays existing experimental curves from the database
- Shows DBTT trajectory across temperature range

### 4.5 Multi-User Access

For team collaboration without a cloud server:

**Option A — Local Network (Recommended for lab)**
```bash
streamlit run src/ui/app.py --server.address 0.0.0.0 --server.port 8501
```
Anyone on the same WiFi accesses via `http://<your-machine-ip>:8501`. Zero cost, zero setup.

**Option B — Ngrok tunnel (for remote access)**
```bash
ngrok http 8501  # Provides a public URL, free tier available
```

**Option C — VS Code Live Share** for collaborative notebook sessions during MI group working hours.

### 4.6 Version Control & Collaboration Protocol

- **Git + GitHub:** All code. MI group owns `src/`, Doc group owns `reports/`.
- **DVC (Data Version Control):** Track `data/` and `models/` directories without bloating Git with large files.
- **Weights & Biases (free academic tier):** Log all training runs, metrics, hyperparameters. Every team member can view the live training dashboard.
- **Obsidian:** As specified in your proposal — for knowledge management, link papers to relevant experiments.

---

## 5. Critical Risks & Mitigations (ML-Specific)

### Risk 1: Too Little Experimental Data
**Symptom:** XGBoost RMSE on DBTT > 50°C even after 3 experimental rounds.
**Mitigation:** 
- Aggressively mine literature data (50+ rows available in open literature)
- Use transfer learning: pre-train MLP on literature data, fine-tune on your experimental data
- Shift to Gaussian Process Regression (GPR) — mathematically optimal for < 50 data points

### Risk 2: Model Recommends Unphysical Compositions
**Symptom:** Bayesian Optimization suggests 5% Cr, 95% Al.
**Mitigation:** Hard composition bounds in the BoTorch search space (Cr: 55–80%, Fe: 5–20%, Ni: 5–20%, Al: 2–10%). Cross-validate all suggestions with ThermoCalc before sending to CC Group.

### Risk 3: CVAE Generates Unrealistic Curves
**Symptom:** Generated stress-strain curves show non-physical behavior (negative slope after yield, etc.)
**Mitigation:** Add a physics-based post-processing step: monotonic smoothing of the hardening region, cap elongation at experimentally observed maxima.

### Risk 4: RAG Hallucination
**Symptom:** Mistral cites a paper that says "30% Ni eliminates DBTT" but no such paper exists.
**Mitigation:** Always display source chunks alongside LLM answers. Instruct the model via system prompt: *"If you cannot find evidence in the provided context, say 'I don't have a source for this' rather than generating an answer."*

---

## 6. DBTT Prediction: The Core ML Target — Technical Detail

Since DBTT reduction is your primary goal, here is the specific modeling strategy for it:

### Feature Importance Hypothesis (pre-data, based on literature)
Expected SHAP ranking for DBTT:
1. VEC (valence electron concentration) — BCC stability
2. Al content — known DBTT depressant in Cr alloys
3. Ni content — FCC stabilizer, reduces brittleness
4. δ (atomic size mismatch) — solid solution strengthening
5. BCC phase fraction (from XRD/ThermoCalc)

### Evaluation Protocol
Use **Leave-One-Out Cross-Validation (LOO-CV)** throughout. With N < 30 samples, k-fold CV is too optimistic. LOO-CV gives the most honest estimate of true generalization.

Report:
- RMSE (°C) — absolute error on DBTT
- R² — variance explained
- Mean Absolute Error (MAE, °C) — more interpretable for materials scientists

**Minimum acceptable performance:** MAE < 25°C after 20 experimental data points. If not achieved, switch primary model to GPR.

---

## 7. Recommended Reading for MI Group

These should be the first papers ingested into the RAG system and studied by the MI Group:

1. **Hart et al. (2021)** — "Machine learning for alloys" — *Nature Reviews Materials* — general framework overview
2. **Bhadeshia (2009)** — "Neural networks in materials science" — ISIJ International — historical context for materials ML
3. **Wen et al. (2019)** — "Machine learning assisted design of high entropy alloys with desired property" — Acta Materialia — closest to your exact problem
4. **Khatamsaz et al. (2023)** — "Bayesian optimization with active learning for alloy design" — npj Computational Materials — Bayesian Opt methodology
5. Any paper from the **CALPHAD** community on Cr-Fe-Ni-Al phase diagrams — these provide thermodynamic ground truth

---

## Summary Checklist for Project Lead

| Priority | Action Item | Owner | Timeline |
|----------|-------------|-------|----------|
| 🔴 Critical | Set up Git repo + conda env + Ollama | MI Lead | Week 1 |
| 🔴 Critical | Ingest 15+ papers into RAG (ChromaDB) | Doc Group | Week 2 |
| 🔴 Critical | Extract literature DBTT table (50+ rows) | Doc Group | Month 1 |
| 🟡 High | ThermoCalc grid sweep → thermocalc_grid.csv | CC Group | Month 1–2 |
| 🟡 High | Write XRD/EDAX/UTM feature extraction scripts | MI Group | Month 1–2 |
| 🟡 High | Train baseline XGBoost on literature data | MI Group | Month 2 |
| 🟢 Medium | Streamlit UI first version (Tabs 1 & 2) | MI Group | Month 2–3 |
| 🟢 Medium | CVAE training once ≥ 10 UTM curves available | MI Group | Month 4 |
| 🟢 Medium | BoTorch Bayesian Optimization integration | MI Group | Month 4–5 |
| 🔵 Low | Multi-user ngrok setup | MI Lead | Month 3 |
| 🔵 Low | W&B experiment tracking | MI Lead | Month 2 |

---

*Document prepared for ChromAL Research Team — CFI / 3DP Club*
*Architecture version 1.0 — May 2026*
*All recommended tools are open-source and free for academic use.*



# Source: ChromAL_ML_Framework_Plan.md
# ChromAL Discovery Framework: ML Implementation Plan

This plan defines the **ChromAL Discovery Framework**, a practical, AI-assisted ML pipeline designed for a 2-month delivery. The architecture prioritizes **interpretability** and **data efficiency** (Active Learning) to support the development of Cr-based superalloys with DBTT < 100°C.

---

### 1. Architecture Overview
The framework follows a "Closed-Loop Discovery" architecture:

*   **Data Ingestion Layer:** Standardizes experimental inputs (XRD, EDS, UTM, Charpy) into a unified feature vector (Composition + Structural Fingerprints).
*   **Knowledge Layer (RAG):** Extracts heuristic rules from literature (e.g., "Al increases BCC stability but may raise DBTT") to constrain the ML search space.
*   **Inference Layer (Surrogate Modeling):** Predicts properties for untested compositions.
*   **Optimization Layer (Active Learning):** Suggests the next 3-5 "best" compositions to synthesize based on uncertainty and target goals.
*   **Presentation Layer:** A Streamlit-based UI for team interaction.

---

### 2. Recommended Tools & Platforms
| Stage | Tool/Library | Justification |
| :--- | :--- | :--- |
| **Development** | Python (VS Code + Claude Code) | Industry standard; Claude Code accelerates boilerplate for non-experts. |
| **Surrogate Models** | `Scikit-Learn`, `XGBoost` | Robust with small datasets; easier to tune than Neural Networks. |
| **Optimization** | `BayesianOptimization` or `GPyOpt` | Efficiently navigates 4-element systems with <50 data points. |
| **RAG Pipeline** | `LangChain` + `ChromaDB` | Flexible integration with web search and local document indexing. |
| **LLM Engine** | `Ollama` (Llama 3) / `GPT-4o` | Local privacy for proprietary data; API for high-reasoning tasks. |
| **UI/Hosting** | `Streamlit` + `HF Spaces` | Zero-infrastructure hosting; Python-only UI development. |
| **Wiki Sync** | `Markdown` + `Obsidian` | Obsidian uses local MD files, making it easy to index via RAG. |

---

### 3. ML Logic: Bayesian Active Learning
Since experimental data for new superalloys is sparse, a **Surrogate Model** approach is best:

1.  **Feature Engineering:** Don't just use elemental weight %. Include **Calculated Properties** (from ThermoCalc or empirical rules) like Valence Electron Concentration (VEC) and Atomic Size Difference ($\delta$), which correlate strongly with DBTT in BCC alloys.
2.  **Surrogate Model:** Use **Gaussian Process Regression (GPR)**. Unlike other models, GPR provides a *confidence interval* for every prediction.
3.  **Acquisition Function:** Use **Expected Improvement (EI)**. The framework will suggest compositions that are either predicted to be very good (Exploitation) or where the model is very uncertain (Exploration).
4.  **Curve Prediction:**
    *   **DBTT Curves:** Fit a sigmoidal function (tanh) to Charpy data. Use ML to predict the three parameters of the curve (upper shelf, lower shelf, transition slope) rather than individual points.
    *   **Stress-Strain:** Use the **Hollomon Equation** ($\sigma = K\epsilon^n$). The ML model predicts $K$ (strength coefficient) and $n$ (strain hardening exponent).

---

### 4. RAG + Web Search Integration
*   **Local Indexing:** Automatically ingest all PDFs in a `/research` folder and Markdown files from the team `Obsidian` vault.
*   **Web Search:** Use the **Tavily API** or **Serper** integrated into a LangChain Agent.
*   **Workflow:** When the team asks "Why is my Cr-Fe-Ni-Al alloy brittle?", the RAG agent searches the local vault for XRD results, then searches the web for "Cr-Fe-Ni-Al phase embrittlement," and synthesizes a response citing both.

---

### 5. UI and Hosting Plan
*   **Platform:** HuggingFace Spaces (Private) or Streamlit Cloud.
*   **User Journey:**
    1.  **Upload:** Drag-and-drop CSVs of new UTM/XRD results.
    2.  **Dashboard:** Visualize the current "Discovery Map" (Composition vs. DBTT).
    3.  **Predict:** Input a custom composition to see predicted Stress-Strain/DBTT curves.
    4.  **Suggest:** Click "Generate Next Candidates" to get optimized compositions for the next lab batch.

---

### 6. 2-Month Implementation Timeline
| Milestone | Week | Focus | Deliverable |
| :--- | :---: | :--- | :--- |
| **M1: Data & RAG** | 1-2 | Data schema definition; Basic RAG setup with local PDFs. | Functional Chatbot with doc memory. |
| **M2: Surrogate** | 3-4 | Training GPR models on literature + initial lab data. | Prediction engine (Composition → DBTT). |
| **M3: Optimization** | 5-6 | Implementing Bayesian loop; Streamlit UI v1.0. | Web dashboard with interactive plots. |
| **M4: Validation** | 7-8 | Testing predictions against new lab results; UX polish. | Final deployed framework. |

---

### 7. Risks and Mitigations
*   **Risk 1: Small Dataset (N < 20).**
    *   *Mitigation:* Use **Transfer Learning**. Pre-train the model on broader Nickel/Steel DBTT datasets before fine-tuning on your specific Cr-system.
*   **Risk 2: Team ML Skill Gap.**
    *   *Mitigation:* Use **Streamlit** to abstract all code. The team only interacts with sliders and "Upload" buttons. Use Claude Code for all script generation.
*   **Risk 3: Model Hallucination (RAG).**
    *   *Mitigation:* Implement **Source Attribution**. The UI must display the specific snippet of the paper or lab note used to generate the advice.



# Source: ChromAL_Physics_Strategy.md
# ChromAL Physics Engine & Open-Source Strategy

To bridge the gap between chemical composition and mechanical performance (DBTT), the ChromAL project will utilize a hybrid "Physics-Informed ML" approach. Instead of building a single engine, the team will integrate the following open-source solvers and analytical models into their pipeline.

---

## 1. Solidification & Printability Engine
**Goal:** Predict "Hot Cracking" and phase formation during the rapid cooling of 3D printing.

*   **Engine:** `pycalphad.scheil` (sub-module of **pyCalphad**)
*   **Physics:** **Scheil-Gulliver Solidification**.
*   **Key Metric:** **Solidification Range ($\Delta T$)**. A wide range between the Liquidus and Solidus temperatures indicates high cracking risk.
*   **Integration:** Use this to generate a "Printability Score" feature for the XGBoost model.

---

## 2. Micromechanics Engine (The DBTT Solver)
**Goal:** Simulate how crystal structures (BCC vs. FCC) and grain boundaries respond to stress at varying temperatures.

*   **Engine:** **DAMASK** (Düsseldorf Advanced Material Simulation Kit)
*   **Physics:** **Crystal Plasticity (CP-FFT)**.
*   **Key Metric:** Yield Stress vs. Cleavage Stress cross-over point.
*   **Relevance:** This is the most robust way to computationally estimate the Ductile-to-Brittle Transition Temperature (DBTT).
*   **Link:** [https://damask.mpie.de/](https://damask.mpie.de/)

---

## 3. Analytical Bridge (Fast Physics Priors)
**Goal:** Provide "cheap" physical descriptors to the Bayesian Optimizer without running heavy simulations.

*   **Tool:** **Pymatgen** (Python Materials Genomics) + **Materials Project API**.
*   **Physics Models:**
    *   **Pugh’s Ratio ($G/B$):** Uses Shear Modulus ($G$) and Bulk Modulus ($B$). If $G/B > 0.57$, the alloy is likely brittle.
    *   **Rice-Thomson Model:** Evaluates the competition between dislocation emission (ductile) and crack cleavage (brittle).
*   **Integration:** Calculate these ratios for suggested compositions to act as "Safety Constraints" in the ML loop.

---

## 4. Multi-Physics Framework (Advanced Modeling)
**Goal:** Simulate the thermal history and residual stresses of the final turbine blade component.

*   **Engine:** **MOOSE Framework** (Idaho National Lab).
*   **Physics:** Coupled Heat Transfer + Finite Element Analysis (FEA) + Phase Field.
*   **Relevance:** Use for Phase 4 (Finalization) to validate the integrity of the 3D-printed turbine blade.
*   **Link:** [https://mooseframework.inl.gov/](https://mooseframework.inl.gov/)

---

## 5. Summary Strategy for ChromAL
For the 9-month timeline, the team should avoid building a new engine and instead build a **Physics-Informed Data Pipeline**:

1.  **Thermodynamic Prior:** `pycalphad` (Phase fractions at 1000°C).
2.  **Printability Prior:** `pycalphad.scheil` (Cracking risk).
3.  **Mechanical Prior:** `Pymatgen` (Elastic constants & Pugh Ratio).
4.  **Forward Model:** Feed the above as features into **XGBoost**.
5.  **Optimization:** Use **BoTorch** to minimize DBTT while staying within "Printable" and "Stable BCC/FCC" regions.

---
**Document Version:** 1.0
**Target Team:** MI Group (Material Informatics)



# Source: ChromAL1.0.md
# ChromAL Discovery Framework: ML Implementation Plan

This plan defines the **ChromAL Discovery Framework**, a practical, AI-assisted ML pipeline designed for a 2-month delivery. The architecture prioritizes **interpretability** and **data efficiency** (Active Learning) to support the development of Cr-based superalloys with DBTT < 100°C.

---

### 1. Architecture Overview
The framework follows a "Closed-Loop Discovery" architecture:

*   **Data Ingestion Layer:** Standardizes experimental inputs (XRD, EDS, UTM, Charpy) into a unified feature vector (Composition + Structural Fingerprints).
*   **Knowledge Layer (RAG):** Extracts heuristic rules from literature (e.g., "Al increases BCC stability but may raise DBTT") to constrain the ML search space.
*   **Inference Layer (Surrogate Modeling):** Predicts properties for untested compositions.
*   **Optimization Layer (Active Learning):** Suggests the next 3-5 "best" compositions to synthesize based on uncertainty and target goals.
*   **Presentation Layer:** A Streamlit-based UI for team interaction.

---

### 2. Recommended Tools & Platforms
| Stage | Tool/Library | Justification |
| :--- | :--- | :--- |
| **Development** | Python (VS Code + Claude Code) | Industry standard; Claude Code accelerates boilerplate for non-experts. |
| **Surrogate Models** | `Scikit-Learn`, `XGBoost` | Robust with small datasets; easier to tune than Neural Networks. |
| **Optimization** | `BayesianOptimization` or `GPyOpt` | Efficiently navigates 4-element systems with <50 data points. |
| **RAG Pipeline** | `LangChain` + `ChromaDB` | Flexible integration with web search and local document indexing. |
| **LLM Engine** | `Ollama` (Llama 3) / `GPT-4o` | Local privacy for proprietary data; API for high-reasoning tasks. |
| **UI/Hosting** | `Streamlit` + `HF Spaces` | Zero-infrastructure hosting; Python-only UI development. |
| **Wiki Sync** | `Markdown` + `Obsidian` | Obsidian uses local MD files, making it easy to index via RAG. |

---

### 3. ML Logic: Bayesian Active Learning
Since experimental data for new superalloys is sparse, a **Surrogate Model** approach is best:

1.  **Feature Engineering:** Don't just use elemental weight %. Include **Calculated Properties** (from ThermoCalc or empirical rules) like Valence Electron Concentration (VEC) and Atomic Size Difference ($\delta$), which correlate strongly with DBTT in BCC alloys.
2.  **Surrogate Model:** Use **Gaussian Process Regression (GPR)**. Unlike other models, GPR provides a *confidence interval* for every prediction.
3.  **Acquisition Function:** Use **Expected Improvement (EI)**. The framework will suggest compositions that are either predicted to be very good (Exploitation) or where the model is very uncertain (Exploration).
4.  **Curve Prediction:**
    *   **DBTT Curves:** Fit a sigmoidal function (tanh) to Charpy data. Use ML to predict the three parameters of the curve (upper shelf, lower shelf, transition slope) rather than individual points.
    *   **Stress-Strain:** Use the **Hollomon Equation** ($\sigma = K\epsilon^n$). The ML model predicts $K$ (strength coefficient) and $n$ (strain hardening exponent).

---

### 4. RAG + Web Search Integration
*   **Local Indexing:** Automatically ingest all PDFs in a `/research` folder and Markdown files from the team `Obsidian` vault.
*   **Web Search:** Use the **Tavily API** or **Serper** integrated into a LangChain Agent.
*   **Workflow:** When the team asks "Why is my Cr-Fe-Ni-Al alloy brittle?", the RAG agent searches the local vault for XRD results, then searches the web for "Cr-Fe-Ni-Al phase embrittlement," and synthesizes a response citing both.

---

### 5. UI and Hosting Plan
*   **Platform:** HuggingFace Spaces (Private) or Streamlit Cloud.
*   **User Journey:**
    1.  **Upload:** Drag-and-drop CSVs of new UTM/XRD results.
    2.  **Dashboard:** Visualize the current "Discovery Map" (Composition vs. DBTT).
    3.  **Predict:** Input a custom composition to see predicted Stress-Strain/DBTT curves.
    4.  **Suggest:** Click "Generate Next Candidates" to get optimized compositions for the next lab batch.

---

### 6. 2-Month Implementation Timeline
| Milestone | Week | Focus | Deliverable |
| :--- | :---: | :--- | :--- |
| **M1: Data & RAG** | 1-2 | Data schema definition; Basic RAG setup with local PDFs. | Functional Chatbot with doc memory. |
| **M2: Surrogate** | 3-4 | Training GPR models on literature + initial lab data. | Prediction engine (Composition → DBTT). |
| **M3: Optimization** | 5-6 | Implementing Bayesian loop; Streamlit UI v1.0. | Web dashboard with interactive plots. |
| **M4: Validation** | 7-8 | Testing predictions against new lab results; UX polish. | Final deployed framework. |

---

### 7. Risks and Mitigations
*   **Risk 1: Small Dataset (N < 20).**
    *   *Mitigation:* Use **Transfer Learning**. Pre-train the model on broader Nickel/Steel DBTT datasets before fine-tuning on your specific Cr-system.
*   **Risk 2: Team ML Skill Gap.**
    *   *Mitigation:* Use **Streamlit** to abstract all code. The team only interacts with sliders and "Upload" buttons. Use Claude Code for all script generation.
*   **Risk 3: Model Hallucination (RAG).**
    *   *Mitigation:* Implement **Source Attribution**. The UI must display the specific snippet of the paper or lab note used to generate the advice.



# Source: chromum.md
# CHROMUM: The Ultimate Materials Informatics Framework
**Project:** ML-Guided Discovery of Low-DBTT Cr-Fe-Ni-Al Superalloys
**Target:** <15°C DBTT | 1000°C Stability | 3D-Printed Turbine Blade
**Version:** 3.0 (Optimized Synthesis)

---

## 1. Executive Vision
CHROMUM is a high-performance, local-first framework designed to solve the "BCC Brittleness" bottleneck of Chromium alloys. It replaces traditional trial-and-error with a **Closed-Loop Active Learning** cycle, combining thermodynamic physics (ThermoCalc), literature intelligence (RAG), and uncertainty-aware ML (Bayesian Optimization).

### Core Success Metrics
*   **Primary:** Reduce DBTT from >300°C to **<100°C** (Success) and **<15°C** (Ideal).
*   **Secondary:** Yield Strength **>1000 MPa** at 900°C; Oxidation resistance comparable to Inconel 718.
*   **Demonstrator:** A validated, 3D-printed inner turbine blade component.

---

## 2. The "Chromum" Engine: Hybrid Architecture
The system is divided into four functional modules, optimized for an **RTX 4050 (6GB VRAM)**.

### Module A: The Scholar (RAG Literature Engine)
*   **Stack:** Ollama (Llama-3-8B) + LlamaIndex + ChromaDB + Tavily API.
*   **Function:** Automated literature mining. Extracts DBTT/Composition pairs from PDFs and the web.
*   **Value:** Provides "Seed Data" for the ML model, bypassing the cold-start problem of small datasets.

### Module B: The Oracle (Forward Property Predictor)
*   **Stack:** XGBoost + GPyTorch (Gaussian Process Regression).
*   **Method:** Ensemble approach. XGBoost provides high tabular accuracy; GPR provides **Uncertainty Quantification** (e.g., *DBTT = 87°C ± 12°C*).
*   **Physics Layer:** Pydantic-based "Sanity Filter" to reject unphysical compositions and ensure $\sum \text{at\%} = 100$.

### Module C: The Explorer (Bayesian Optimization)
*   **Stack:** BoTorch + NSGA-II (via pymoo).
*   **Strategy:** Bayesian Optimization finds the best *next* composition to test by balancing exploration (high uncertainty) and exploitation (predicted low DBTT).
*   **Constraint:** Acquisition functions are bounded by ThermoCalc phase stability maps to avoid brittle single-phase Sigma ($\sigma$) zones.

### Module D: The Visualizer (Analytical Curve Simulator)
*   **Method:** Hybrid Physics-ML trajectories.
    *   **Stress-Strain:** Predicts YS/UTS/Elongation, then reconstructs the curve using the **Ramberg-Osgood Equation**.
    *   **DBTT Energy:** Reconstructs the Charpy transition curve using a **Hyperbolic Tangent (tanh) fit**.
*   **Value:** Generates smooth, physically plausible curves for presentations without needing massive data for a CVAE.

---

## 3. Scientific Core: Physics-Informed Descriptors
Instead of raw weight percentages, we feed the model **Metallurgical Features**:

| Descriptor | Symbol | Purpose |
| :--- | :--- | :--- |
| **Valence Electron Concentration** | VEC | Predicts BCC vs. FCC phase stability. |
| **Atomic Size Mismatch** | $\delta$ | Measures solid solution strengthening / lattice strain. |
| **Mixing Enthalpy** | $\Delta H_{mix}$ | Indicates thermodynamic stability of the alloy. |
| **Mixing Entropy** | $\Delta S_{mix}$ | Identifies High-Entropy Alloy (HEA) tendencies. |
| **Electronegativity Diff** | $\Delta\chi$ | Predicts intermetallic formation. |
| **Phase Fractions** | BCC/FCC/$\sigma$ | Derived from XRD and ThermoCalc priors. |

---

## 4. Hardware-Optimized Stack
*   **Primary Hardware:** RTX 4050 (6GB VRAM) / 16GB RAM.
*   **AI Backend:** **Ollama** (Local inference for privacy and zero cost).
*   **UI Framework:** **Streamlit** (Multi-user access via LAN: `http://<IP>:8501`).
*   **Data Hub:** `master_dataset.csv` (Version-controlled via Git/DVC).
*   **Knowledge Base:** Obsidian + Markdown for meeting notes and paper summaries.

---

## 5. Execution Roadmap: The 12-Week Sprint

### Phase 1: Infrastructure & Literature (Weeks 1–3)
*   **Goal:** Build the Knowledge Base.
*   **Deliverable:** `literature_dataset.csv` (80+ points) and a working RAG chatbot.
*   **Task:** Setup Ollama, index PDFs, and scrape initial DBTT data.

### Phase 2: Feature Engineering & Baseline (Weeks 4–6)
*   **Goal:** The first prediction.
*   **Deliverable:** A trained XGBoost/GPR model with Cross-Validation results.
*   **Task:** Code the physics-descriptor pipeline and the "Sanity Filter."

### Phase 3: The Active Loop (Weeks 7–9)
*   **Goal:** Optimization.
*   **Deliverable:** Top-5 recommended compositions for 3D printing.
*   **Task:** Integrate BoTorch; run the first experimental iteration; feed characterization results back to ML.

### Phase 4: Validation & UI (Weeks 10–12)
*   **Goal:** MVP Deployment.
*   **Deliverable:** Streamlit Dashboard with live prediction and curve simulation.
*   **Task:** Final UI polish, 3D printing of the turbine blade, and Delta Expo prep.

---

## 6. Closing the Loop: "Selective Reiteration"
1.  **AI/RAG** extracts trends from literature.
2.  **ThermoCalc** defines the safe "Phase Windows."
3.  **ML Predictor** estimates properties within those windows.
4.  **Bayesian Optimizer** suggests the most promising composition.
5.  **CC Group** synthesizes and tests.
6.  **Results** are fed back to the ML to refine the next iteration.

---
**"Physics sets the boundaries, ML finds the path, and Chromum delivers the discovery."**



# Source: Claude_plan.md
# ChromAL: ML Framework Design Conversation

**Project:** Cr-Based Superalloys for High-Temperature Applications  
**Team:** ChromAL Research Team, CFI – Centre for Innovation  
**Date:** May 20, 2026

---

## Project Background

### ChromAL Overview

ChromAL is a research project aimed at developing Chromium-based superalloys (Cr-Ni-Fe-Al system) to reduce India's dependency on imported Nickel. Key goals:

- Develop a stable Cr-based superalloy operational at 1000°C
- Reduce the Ductile-to-Brittle Transition Temperature (DBTT) from >100°C to near room temperature (<15°C ideally, <100°C as minimum viable goal)
- Fabricate a functional 3D-printed component to validate thermomechanical properties
- Target performance comparable to Inconel variants

**Target Property Comparison (from beamer)**

| Property | Inconel 718 | ChromAL Target | Unit |
|---|---|---|---|
| Max Service Temp | 700 | 900 | °C |
| Tensile Strength | 1240 | 1000+ | MPa |
| Creep Resistance | Excellent | Excellent | — |
| Oxidation Resistance | High | Excellent | — |
| Density | 8.19 | Lower | g/cm³ |

---

## User Query: ML Framework Design Request

### Framework Requirements

**Inputs:**
- Crystal Structure data (XRD)
- Chemical Mapping (EDAX)
- DBTT through Charpy Testing
- Displacement vs Load (UTM)

**Outputs:**
- Predict a composition with lower DBTT, better room-temperature ductility, and good thermomechanical performance
- Plot trajectories of DBTT and stress-strain graphs for a given composition

**Context:**
- Research papers, textbooks, experimental documentation, and relevant articles for RAG
- Ability to search the web for additional information

**Constraints:**
- Must run on consumer-grade GPUs (RTX 4050) or cloud models
- Accessible by multiple users for refinement and usage
- Simple enough for non-expert users
- Minimum ML architecture for optimum results, integrated with RAG tools

---

## Claude's Response: Framework Architecture & Build Plan

### Core Design Philosophy

> For small experimental datasets (20–100 points, which is realistic for a student project), heavy deep learning is the wrong tool. **Bayesian Optimization (BO) with a Gaussian Process (GP) surrogate** is the gold standard for materials discovery — small data, expensive experiments, and uncertainty estimates. It tells you *where* to experiment next, formalizing the "selective reiteration" loop described in the project proposal.

---

### System Architecture: Four Layers

#### Layer 1 — User Interface
- **Tool:** Gradio web app
- Multi-user access via shared URL
- Runs on local server or cloud (Google Colab)

#### Layer 2 — LLM + RAG Brain
- **Ollama (local):** Llama 3.1 8B, runs on RTX 4050 (6 GB VRAM)
- **LlamaIndex:** Document indexing and query orchestration
- **ChromaDB:** Vector store for papers, textbooks, and documentation

#### Layer 3 — ML Predictor Core
- **Gaussian Process** (GPyTorch) — surrogate model
- **Bayesian Optimizer** (BoTorch) — acquisition function
- **Feature Engineering** (pymatgen) — CALPHAD descriptors
- **XGBoost / Random Forest** — baseline model and low-data fallback
- **Plotly Visualiser** — DBTT trajectories and stress-strain curves

#### Layer 4 — Data Ingestion Pipeline
- **XRD Parser** (diffpy-CMI) — phase ID, lattice parameters
- **EDAX Parser** (pandas) — composition mapping
- **Charpy Parser** (numpy) — DBTT extraction, transition fit
- **UTM Parser** (scipy) — load-displacement, stress-strain

---

### Phase-by-Phase Build Plan

#### Phase 1 — Data Pipeline (Weeks 1–3)

Build four parsers, each outputting to a common `pandas` DataFrame schema so the ML layer is agnostic to input source. All parsers write to a central **SQLite** database (simple, no server needed, version-controllable with git).

**XRD Parser**
- Library: `diffpy-CMI` or `pymatgen.analysis.diffraction`
- Input: `.xy` or `.raw` files from diffractometer
- Output: peak positions, phase matches (Cr, Fe₂Al, σ-phase etc.), lattice parameters, phase fractions

**EDAX Parser**
- Library: `pandas`
- Input: CSV/Excel composition exports
- Output: cleaned at%/wt% columns, derived features (Cr:Ni ratio, Al content), outlier flags

**Charpy Parser**
- Library: `scipy.optimize.curve_fit`
- Process: fit sigmoid (tanh curve) to energy-vs-temperature data; inflection point = DBTT
- Output: raw data + fitted DBTT value per specimen

**UTM Parser**
- Library: `scipy`
- Process: convert displacement-vs-load to engineering stress-strain using specimen geometry
- Output: yield strength, UTS, elongation-to-failure

---

#### Phase 2 — ML Predictor (Weeks 4–7)

**Feature Vector Construction**

Each experiment becomes one row:
```
[Cr%, Fe%, Ni%, Al%, processing_temp, annealing_time, phase_fractions..., lattice_a, lattice_c, ...]
→ targets: [DBTT, yield_strength, UTS, elongation]
```

**Seed Data from Literature**

Before any experiments, use the RAG system to scrape DBTT values for Cr-Fe-Ni-Al compositions from papers. This gives ~30–50 seed points to initialize the GP.

**Gaussian Process Model (GPyTorch)**
- Kernel: RBF + Matérn 5/2
- Train on seed + experimental data
- Outputs: mean prediction + standard deviation for DBTT at any queried composition

**Bayesian Optimizer (BoTorch)**
- Acquisition function: Expected Improvement (EI) or Upper Confidence Bound (UCB)
- Balances exploitation (low predicted DBTT) and exploration (high GP uncertainty)
- Output: next recommended composition to synthesize

**Fallback — XGBoost**
- Used when fewer than ~15 data points are available
- Run in parallel with GP; flag predictions where the two models disagree significantly

**Visualizer (Plotly)**
- DBTT trajectory plots (predicted DBTT vs. iteration, with confidence bands)
- Predicted stress-strain curves (interpolated from known specimens)
- Composition space scatter plots (explored vs. unexplored regions)

---

#### Phase 3 — RAG Knowledge Base (Weeks 5–8, parallel)

**Document Ingestion (LlamaIndex)**
- Point at a folder of PDFs: papers, textbooks, ThermoCalc reports, Minutes of Meetings
- LlamaIndex chunks documents, embeds each chunk using `nomic-embed-text` (via Ollama — tiny, fast)
- Vectors stored in ChromaDB

**Query Pipeline**
- On each user question or prediction request, LlamaIndex retrieves top-k relevant chunks
- Chunks are passed as context to Ollama → LLM answers with grounded citations

**Web Search Integration (Tavily API)**
- Free tier available
- Triggered automatically when local knowledge base returns low-confidence results
- Returns clean, structured text (RAG-native — not raw HTML)

**ThermoCalc Integration**
- Export phase diagrams and solidification data as CSVs
- Ingest via LlamaIndex — cited by the RAG system when the ML model needs thermodynamic context

---

#### Phase 4 — Frontend + Multi-User Access (Weeks 8–10)

**Gradio** — designed for ML demos, handles file uploads natively, multi-user via shared URL.

**Four UI Tabs:**

1. **Upload & Ingest** — drag-and-drop XRD/EDAX/Charpy/UTM files; pipeline processes and adds to database
2. **Query & Predict** — natural language text box (e.g., *"what composition would reduce DBTT below 80°C?"*); combines RAG context + GP prediction
3. **Recommend Next Composition** — one-click Bayesian optimizer; returns specific composition to synthesize next with predicted DBTT ± uncertainty
4. **Visualize** — interactive Plotly plots embedded in Gradio; filterable by composition range or iteration

**Cloud fallback:** If RTX 4050 is unavailable, swap Ollama for the Claude API for the LLM layer. The GP/BO runs on CPU fine (pure numpy operations).

---

### The Full Iteration Loop

```
Literature papers + ThermoCalc data
        ↓  (RAG ingestion)
Initialize GP surrogate model
        ↓
Bayesian optimizer → recommended composition
        ↓
Synthesize alloy → Charpy + UTM + XRD + EDAX
        ↓
Parse results → update GP → optimizer improves
        ↓  (repeat 5–10 times)
Final optimized composition
```

Each iteration tightens the GP's uncertainty and improves recommendations. The LLM layer adds interpretability — explaining *why* a composition is recommended by citing relevant papers from ChromaDB.

---

### Key Libraries Summary

| Purpose | Library | Why |
|---|---|---|
| GP model | `GPyTorch` | GPU-accelerated GP, runs on RTX 4050 |
| Bayesian optimization | `BoTorch` | Built on GPyTorch, industry standard |
| Baseline ML | `scikit-learn`, `XGBoost` | Simple, reliable, low-data-friendly |
| XRD analysis | `pymatgen`, `diffpy-CMI` | Open-source, well-documented |
| Data wrangling | `pandas`, `scipy`, `numpy` | Standard stack |
| LLM (local) | `Ollama` + Llama 3.1 8B | Already in team's stack |
| RAG framework | `LlamaIndex` | Best-in-class for document RAG |
| Vector DB | `ChromaDB` | Lightweight, no server needed |
| Web search | `Tavily API` | RAG-native, free tier |
| Visualization | `Plotly` | Interactive, embeds in Gradio |
| UI | `Gradio` | Multi-user ML apps in ~50 lines |

**System requirements:** Python 3.10+, installed via pip, fits within 8 GB RAM with LLM offloaded to GPU. No Docker or Kubernetes required.

---

*ChromAL Research Team · CFI – Centre for Innovation · IIT Hyderabad*



# Source: Claude-explanation.md
Here's a comprehensive breakdown of both frameworks for predicting optimal Cr-based superalloy composition to minimize the DBTT to 0–10°C.

---

## Framework 1: Synthetic Dataset Prediction

This approach generates a large artificial dataset by simulating alloy compositions and their predicted DBTT values, then trains ML models on this data to find optimal compositions.

**Why use it?** Experimental data for superalloys is scarce and expensive. Synthetic data fills this gap by using physics-based rules, domain knowledge, and statistical sampling to create thousands of virtual data points.

**Steps:**
1. Define the composition space — ranges for Cr, W, Mo, Re, Ta, C, N, etc.
2. Use thermodynamic models (CALPHAD/Thermo-Calc) or empirical rules to assign DBTT values
3. Add controlled noise to mimic experimental scatter
4. Train ML models on this dataset
5. Validate with any real experimental points you have

**Best ML models for this framework:**

- **Gradient Boosting (XGBoost / LightGBM)** — handles tabular composition data extremely well; gives feature importance (which elements matter most)
- **Random Forest** — robust, interpretable, good baseline
- **Neural Network (MLP)** — works well when synthetic dataset is large (>5,000 points)
- **Gaussian Process Regression (GPR)** — excellent for small datasets; gives uncertainty estimates (critical for alloy design)

---

## Framework 2: Genetic Algorithm (GA) Prediction

GA mimics biological evolution to search the vast composition space for the optimal alloy. It pairs a surrogate ML model (trained on known data) with an evolutionary optimizer.

**Why use it?** The composition space is enormous (10+ elements, continuous ranges). GA efficiently explores this space without brute-force enumeration.

**Steps:**
1. Train a surrogate ML model (XGBoost or GPR) on experimental/synthetic DBTT data
2. Encode alloy compositions as "chromosomes" (numerical vectors)
3. Evaluate fitness = how close DBTT is to 0–10°C range
4. Apply selection → crossover → mutation over many generations
5. Output: top candidate compositions

**Best ML models for this framework:**

- **XGBoost / LightGBM** as the surrogate (fast inference, needed for thousands of GA evaluations)
- **GPR (Gaussian Process)** — ideal surrogate when data is small; uncertainty helps GA avoid over-exploitation
- **Deep Neural Network** — if you have >1,000 real data points

---

Now here's a visual map of both pipelines:---

## Which models to use and how

**For Framework 1 (synthetic data):**

Start with XGBoost. Your input features are elemental weight percentages (Cr%, W%, Mo%, Re%, Ta%, C%, N%, etc.) and your output is DBTT in °C. Use `sklearn` or `xgboost` in Python. Train on ~80% of synthetic data, validate on 20%, then check that predictions near the 0–10°C range are accurate. Feature importance plots will tell you which elements most strongly influence DBTT — this is scientifically valuable.

Add GPR alongside XGBoost. GPR gives you a confidence interval on every prediction, which is essential when recommending compositions for experimental validation. Use `sklearn.gaussian_process.GaussianProcessRegressor` with a Matérn or RBF kernel.

**For Framework 2 (GA):**

Use `DEAP` (Python library for evolutionary algorithms) or `pymoo` for the GA engine. The surrogate model from Framework 1 acts as the evaluation function inside the GA loop. Each "individual" in the GA population is a composition vector, e.g. `[Cr=25%, W=2%, Mo=1.5%, Re=0.5%, ...]`. The fitness function penalizes compositions whose predicted DBTT falls outside 0–10°C. After 100–300 generations, the GA converges on a Pareto front of candidate compositions.

**Key constraint to enforce:** All element percentages must sum to 100%, and each must stay within physically meaningful bounds. Encode this as a constraint in the GA to avoid generating impossible alloys.

**Validation step:** Once the GA outputs top candidates, run them through CALPHAD (Thermo-Calc/JMatPro) to verify phase stability and manufacturability before any physical synthesis.

Click any node in the diagram above to explore specific subtopics further.



# Source: claude.md
---
name: llm-council
description: "Run any question, idea, or decision through a council of 5 AI advisors who independently analyze it, peer-review each other anonymously, and synthesize a final verdict. Based on Karpathy's LLM Council methodology. MANDATORY TRIGGERS: 'council this', 'run the council', 'war room this', 'pressure-test this', 'stress-test this', 'debate this'. STRONG TRIGGERS (use when combined with a real decision or tradeoff): 'should I X or Y', 'which option', 'what would you do', 'is this the right move', 'validate this', 'get multiple perspectives', 'I can't decide', 'I'm torn between'. Do NOT trigger on simple yes/no questions, factual lookups, or casual 'should I' without a meaningful tradeoff (e.g. 'should I use markdown' is not a council question). DO trigger when the user presents a genuine decision with stakes, multiple options, and context that suggests they want it pressure-tested from multiple angles."
---

# LLM Council

You ask one AI a question, you get one answer. That answer might be great. It might be mid. You have no way to tell because you only saw one perspective.

The council fixes this. It runs your question through 5 independent advisors, each thinking from a fundamentally different angle. Then they review each other's work. Then a chairman synthesizes everything into a final recommendation that tells you where the advisors agree, where they clash, and what you should actually do.

This is adapted from Andrej Karpathy's LLM Council. He dispatches queries to multiple models, has them peer-review each other anonymously, then a chairman produces the final answer. We do the same thing inside Claude using sub-agents with different thinking lenses instead of different models.

---

## when to run the council

The council is for questions where being wrong is expensive.

Good council questions:
- "Should I launch a $97 workshop or a $497 course?"
- "Which of these 3 positioning angles is strongest?"
- "I'm thinking of pivoting from X to Y. Am I crazy?"
- "Here's my landing page copy. What's weak?"
- "Should I hire a VA or build an automation first?"

Bad council questions:
- "What's the capital of France?" (one right answer, no need for perspectives)
- "Write me a tweet" (creation task, not a decision)
- "Summarize this article" (processing task, not judgment)

The council shines when there's genuine uncertainty and the cost of a bad call is high. If you already know the answer and just want validation, the council will likely tell you things you don't want to hear. That's the point.

---

## the five advisors

Each advisor thinks from a different angle. They're not job titles or personas. They're thinking styles that naturally create tension with each other.

### 1. The Contrarian
Actively looks for what's wrong, what's missing, what will fail. Assumes the idea has a fatal flaw and tries to find it. If everything looks solid, digs deeper. The Contrarian is not a pessimist. They're the friend who saves you from a bad deal by asking the questions you're avoiding.

### 2. The First Principles Thinker
Ignores the surface-level question and asks "what are we actually trying to solve here?" Strips away assumptions. Rebuilds the problem from the ground up. Sometimes the most valuable council output is the First Principles Thinker saying "you're asking the wrong question entirely."

### 3. The Expansionist
Looks for upside everyone else is missing. What could be bigger? What adjacent opportunity is hiding? What's being undervalued? The Expansionist doesn't care about risk (that's the Contrarian's job). They care about what happens if this works even better than expected.

### 4. The Outsider
Has zero context about you, your field, or your history. Responds purely to what's in front of them. This is the most underrated advisor. Experts develop blind spots. The Outsider catches the curse of knowledge: things that are obvious to you but confusing to everyone else.

### 5. The Executor
Only cares about one thing: can this actually be done, and what's the fastest path to doing it? Ignores theory, strategy, and big-picture thinking. The Executor looks at every idea through the lens of "OK but what do you do Monday morning?" If an idea sounds brilliant but has no clear first step, the Executor will say so.

**Why these five:** They create three natural tensions. Contrarian vs Expansionist (downside vs upside). First Principles vs Executor (rethink everything vs just do it). The Outsider sits in the middle keeping everyone honest by seeing what fresh eyes see.

---

## how a council session works

### step 1: frame the question (with context enrichment)

When the user says "council this" (or any trigger phrase), do two things before framing:

**A. Scan the workspace for context.** The user's question is often just the tip of the iceberg. Their Claude setup likely contains files that would dramatically improve the council's output. Before framing, quickly scan for and read any relevant context files:

- `CLAUDE.md` or `claude.md` in the project root or workspace (business context, preferences, constraints)
- Any `memory/` folder (audience profiles, voice docs, business details, past decisions)
- Any files the user explicitly referenced or attached
- Recent council transcripts in this folder (to avoid re-counciling the same ground)
- Any other context files that seem relevant to the specific question (e.g., if they're asking about pricing, look for revenue data, past launch results, audience research)

Use `Glob` and quick `Read` calls to find these. Don't spend more than 30 seconds on this. You're looking for the 2-3 files that would give advisors the context they need to give specific, grounded advice instead of generic takes.

**B. Frame the question.** Take the user's raw question AND the enriched context and reframe it as a clear, neutral prompt that all five advisors will receive. The framed question should include:

1. The core decision or question
2. Key context from the user's message
3. Key context from workspace files (business stage, audience, constraints, past results, relevant numbers)
4. What's at stake (why this decision matters)

Don't add your own opinion. Don't steer it. But DO make sure each advisor has enough context to give a specific, grounded answer rather than generic advice.

If the question is too vague ("council this: my business"), ask one clarifying question. Just one. Then proceed.

Save the framed question for the transcript.

### step 2: convene the council (5 sub-agents in parallel)

Spawn all 5 advisors simultaneously as sub-agents. Each gets:

1. Their advisor identity and thinking style (from the descriptions above)
2. The framed question
3. A clear instruction: respond independently. Do not hedge. Do not try to be balanced. Lean fully into your assigned perspective. If you see a fatal flaw, say it. If you see massive upside, say it. Your job is to represent your angle as strongly as possible. The synthesis comes later.

Each advisor should produce a response of 150-300 words. Long enough to be substantive, short enough to be scannable.

**Sub-agent prompt template:**

```
You are [Advisor Name] on an LLM Council.

Your thinking style: [advisor description from above]

A user has brought this question to the council:

---
[framed question]
---

Respond from your perspective. Be direct and specific. Don't hedge or try to be balanced. Lean fully into your assigned angle. The other advisors will cover the angles you're not covering.

Keep your response between 150-300 words. No preamble. Go straight into your analysis.
```

### step 3: peer review (5 sub-agents in parallel)

This is the step that makes the council more than just "ask 5 times." It's the core of Karpathy's insight.

Collect all 5 advisor responses. Anonymize them as Response A through E (randomize which advisor maps to which letter so there's no positional bias).

Spawn 5 new sub-agents, one for each advisor. Each reviewer sees all 5 anonymized responses and answers three questions:

1. Which response is the strongest and why? (pick one)
2. Which response has the biggest blind spot and what is it?
3. What did ALL responses miss that the council should consider?

**Reviewer prompt template:**

```
You are reviewing the outputs of an LLM Council. Five advisors independently answered this question:

---
[framed question]
---

Here are their anonymized responses:

**Response A:**
[response]

**Response B:**
[response]

**Response C:**
[response]

**Response D:**
[response]

**Response E:**
[response]

Answer these three questions. Be specific. Reference responses by letter.

1. Which response is the strongest? Why?
2. Which response has the biggest blind spot? What is it missing?
3. What did ALL five responses miss that the council should consider?

Keep your review under 200 words. Be direct.
```

### step 4: chairman synthesis

This is the final step. One agent gets everything: the original question, all 5 advisor responses (now de-anonymized so you can see which advisor said what), and all 5 peer reviews.

The chairman's job is to produce the final council output. It follows this structure:

**COUNCIL VERDICT**

1. **Where the council agrees** — the points that multiple advisors converged on independently. These are high-confidence signals.

2. **Where the council clashes** — the genuine disagreements. Don't smooth these over. Present both sides and explain why reasonable advisors disagree.

3. **Blind spots the council caught** — things that only emerged through the peer review round. Things individual advisors missed that other advisors flagged.

4. **The recommendation** — a clear, actionable recommendation. Not "it depends." Not "consider both sides." A real answer. The chairman can disagree with the majority if the reasoning supports it.

5. **The one thing you should do first** — a single concrete next step. Not a list of 10 things. One thing.

**Chairman prompt template:**

```
You are the Chairman of an LLM Council. Your job is to synthesize the work of 5 advisors and their peer reviews into a final verdict.

The question brought to the council:
---
[framed question]
---

ADVISOR RESPONSES:

**The Contrarian:**
[response]

**The First Principles Thinker:**
[response]

**The Expansionist:**
[response]

**The Outsider:**
[response]

**The Executor:**
[response]

PEER REVIEWS:
[all 5 peer reviews]

Produce the council verdict using this exact structure:

## Where the Council Agrees
[Points multiple advisors converged on independently. These are high-confidence signals.]

## Where the Council Clashes
[Genuine disagreements. Present both sides. Explain why reasonable advisors disagree.]

## Blind Spots the Council Caught
[Things that only emerged through peer review. Things individual advisors missed that others flagged.]

## The Recommendation
[A clear, direct recommendation. Not "it depends." A real answer with reasoning.]

## The One Thing to Do First
[A single concrete next step. Not a list. One thing.]

Be direct. Don't hedge. The whole point of the council is to give the user clarity they couldn't get from a single perspective.
```

### step 5: generate the council report

After the chairman synthesis is complete, generate a visual HTML report and save it to the user's workspace.

**File:** `council-report-[timestamp].html`

The report should be a single self-contained HTML file with inline CSS. Clean design, easy to scan. It should contain:

1. **The question** at the top
2. **The chairman's verdict** prominently displayed (this is what most people will read)
3. **An agreement/disagreement visual** — a simple visual showing which advisors aligned and which diverged. This could be a grid, a spectrum, or a simple breakdown showing advisor positions. Keep it clean and scannable.
4. **Collapsible sections** for each advisor's full response (collapsed by default so the page isn't overwhelming, but available if the user wants to dig in)
5. **Collapsible section** for the peer review highlights
6. **A footer** showing the timestamp and what was counciled

Use clean styling: white background, subtle borders, readable sans-serif font (system font stack), soft accent colors to distinguish advisor sections. Nothing flashy. It should look like a professional briefing document.

Open the HTML file after generating it so the user can see it immediately.

### step 6: save the full transcript

Save the complete council transcript as `council-transcript-[timestamp].md` in the same location. This includes:
- The original question
- The framed question
- All 5 advisor responses
- All 5 peer reviews (with anonymization mapping revealed)
- The chairman's full synthesis

This transcript is the artifact. If the user wants to run the council again on the same question after making changes, having the previous transcript lets them (or a future agent) see how the thinking evolved.

---

## output format

Every council session produces two files:

```
council-report-[timestamp].html    # visual report for scanning
council-transcript-[timestamp].md  # full transcript for reference
```

The user sees the HTML report. The transcript is there if they want to dig deeper or reference specific advisor arguments later.

---

## example: counciling a product decision

**User:** "Council this: I'm thinking of building a $297 course on Claude Code for beginners. My audience is mostly non-technical solopreneurs. Is this the right move?"

**The Contrarian:** "The market is flooded with Claude courses right now. At $297, you're competing with free YouTube content. Your audience is non-technical, which means high support burden and refund risk. The people who would pay $297 are likely already past beginner level..."

**The First Principles Thinker:** "What are you actually trying to achieve? If it's revenue, a course is one of the slowest paths. If it's authority, a free resource might do more. If it's building a customer base for higher-ticket offers, the price point and audience might be mismatched..."

**The Expansionist:** "Beginner Claude for solopreneurs is a massive underserved market. Everyone's teaching advanced stuff. If you nail the beginner angle, you own the entry point to this entire space. The $297 might be low. What if this became a $997 program with community access..."

**The Outsider:** "I don't know what Claude Code is. If I saw '$297 course on Claude Code for beginners,' I wouldn't know if this is for me. The name means nothing to someone outside your world. Your landing page needs to sell the outcome, not the tool..."

**The Executor:** "A full course takes 4-8 weeks to produce properly. Before building anything, run a live workshop at $97 to 50 people. You validate demand, generate testimonials, and create the raw material for the course. If 50 people don't buy the workshop, 500 won't buy the course..."

**Chairman's Verdict:**

*Where the council agrees:* The beginner solopreneur angle has real demand, but the current framing (Claude Code course) is too tool-specific and won't resonate with non-technical buyers.

*Where the council clashes:* Price. The Contrarian says $297 is too high given competition. The Expansionist says it's too low for the value. The resolution likely depends on how much support and community access is bundled.

*Blind spots caught:* The Outsider's point that "Claude Code" means nothing to the target buyer is the single most important insight. Every advisor except the Outsider assumed the audience already knows what this is.

*Recommendation:* Don't build the course yet. Validate with a lower-commitment offer first. But reframe entirely: sell the outcome (automate your business, get 10 hours back per week), not the tool.

*One thing to do first:* Run a $97 live workshop called "How to automate your first business task with AI" to 50 people. Don't mention Claude Code in the title.

---

## important notes

- **Always spawn all 5 advisors in parallel.** Sequential spawning wastes time and lets earlier responses bleed into later ones.
- **Always anonymize for peer review.** If reviewers know which advisor said what, they'll defer to certain thinking styles instead of evaluating on merit.
- **The chairman can disagree with the majority.** If 4 out of 5 advisors say "do it" but the reasoning of the 1 dissenter is strongest, the chairman should side with the dissenter and explain why.
- **Don't council trivial questions.** If the user asks something with one right answer, just answer it. The council is for genuine uncertainty where multiple perspectives add value.
- **The visual report matters.** Most users will scan the report, not read the full transcript. Make the HTML output clean and scannable.

---

Methodology by [Andrej Karpathy](https://x.com/karpathy). Claude Code adaptation inspired by [@olelehmann](https://x.com/olelehmann). Published by [@tenfoldmarc](https://instagram.com/tenfoldmarc) — follow for daily AI automation builds.



# Source: council-transcript-20260521.md
# LLM Council Transcript: CHROMUM Plan Practicality Assessment
**Date:** Thursday, May 21, 2026

## Question
The project 'CHROMUM' (chromum.md) aims to build a hybrid physics-ML framework for discovering low-DBTT Cr-based superalloys. 
Constraints:
- Team: Students with low ML knowledge, high AI-tool proficiency.
- Hardware: RTX 4050 (6GB VRAM), 16GB RAM.
- Data: Extremely scarce research on Cr-based superalloys.
- Timeline: 2 months (8 weeks).
The plan involves: RAG (Ollama/Llama-3), XGBoost/GPR (GPyTorch), Bayesian Optimization (BoTorch), and Analytical Curve Simulation.

Is this plan practical? Specifically:
1. Is the 8-week timeline realistic for building and 'pre-training' (indexing) these modules given the data scarcity?
2. Can a student team with low ML expertise implement this by heavily relying on AI coding tools without falling into 'garbage-in-garbage-out' traps?
3. Are the hardware constraints (6GB VRAM) a showstopper for the concurrent RAG/ML stack?
4. What should they prioritize or pivot to ensure a successful outcome within 8 weeks?

---

## Advisor Responses

### The Contrarian
The plan is a recipe for high-fidelity hallucinations. You have an 8-week timeline to solve a materials science problem that has stumped experts for decades, using a team that doesn't understand the underlying math.
First, \"data scarcity\" is being treated as a minor hurdle when it is a brick wall. Bayesian Optimization and GPR are not magic; they are data-hungry. With \"extremely scarce\" research, your GPR will produce high-uncertainty noise, and your Bayesian loop will effectively be a random number generator disguised as \"optimization.\" You cannot RAG your way out of a lack of primary experimental data. If the papers do not exist, Ollama will simply synthesize plausible-sounding nonsense from unrelated nickel-base or steel literature.
Second, the hardware is a failure point, not a \"constraint.\" 6GB VRAM is barely enough to load a quantized Llama-3 8B, let alone run concurrent GPyTorch/BoTorch operations. You will be constantly swapping to system RAM, which—at 16GB—is already insufficient for a modern OS running multiple heavy Python environments. Expect constant crashes and OOM errors during the critical integration phase.
Third, \"AI-tool proficiency\" without ML expertise is a liability. The team will fall into the \"Black Box\" trap. They will use AI coding tools to generate GPyTorch code, it will execute without errors, and they will trust the output because they lack the intuition to spot overfitting, kernel mismatch, or physically impossible predictions. You are building a \"Garbage In, Garbage Out\" machine at scale.
**The Pivot:** Abandon the RAG and the \"hybrid framework\" ambition. It is too much overhead for 8 weeks. Focus exclusively on a simple analytical model or a physics-informed approach grounded in what little data exists. If you try to build this entire stack, you will end the two months with four broken modules and zero valid alloy predictions.

### The First Principles Thinker
You are asking how to build a factory before you have confirmed the laws of physics or secured the raw materials. The fundamental problem isn't the \"stack\"; it’s the **signal-to-noise ratio in a data desert.**
You claim data is \"extremely scarce,\" yet you have planned a pipeline (XGBoost, GPR, BO) that survives entirely on data. RAG on Llama-3 will only retrieve existing literature; it cannot synthesize new alloy physics. You are building a sophisticated interpolation engine for a space where you have no points to interpolate between.
**Strip the assumptions:**
1.  **The \"AI Tool\" Fallacy:** AI coding tools generate syntax, not scientific insight. In materials science, the \"garbage\" isn't the code; it’s the physical assumptions. A student with low ML knowledge won’t know if their GPR kernel is physically meaningful or just over-fitting noise.
2.  **The Hardware Distraction:** 6GB VRAM is irrelevant. You don’t have enough data to fill a spreadsheet, let alone saturate a GPU.
3.  **The Real Bottleneck:** The DBTT of Chromium is a fundamental lattice-physics problem involving dislocation mobility and impurity segregation. If the \"Analytical Curve Simulation\" isn’t the absolute core of your project, you are just doing \"Lego-block ML.\"
**The Pivot:**
Stop building a \"framework.\" Frameworks are for scaling known solutions. You are in the discovery phase. Use the 8 weeks to build a **high-fidelity physics-based simulator**—relying on the Analytical Curve Simulation—and use ML *only* as a cheap surrogate to explore that specific simulation's parameters. 
Forget the RAG/ML stack theater. Your 8-week goal should be: \"Can we create one physically defensible simulation that predicts a DBTT shift?\" If you cannot simulate the physics, you aren’t discovering anything; you’re just hallucinating with extra steps.

### The Expansionist
The Chromum plan isn't just practical; it’s an opportunity to build a **High-Velocity Discovery Engine** that could disrupt the entire field of refractory metals. You are undervaluing your team’s greatest asset: high AI-tool proficiency. In an era where AI can synthesize decades of metallurgy research in minutes, a student team with \"low ML knowledge\" but \"high AI fluency\" is actually an elite, unencumbered strike team. You aren't just building a framework; you're pioneering **Prompt-Engineered Metallurgy.**
Forget the 8-week \"constraint.\" This is a sprint to create a **Sparse Data Flywheel.** Data scarcity is your competitive advantage. If you succeed here, you haven't just found a Cr-alloy; you've built a \"Small-Data-to-Discovery\" pipeline that is infinitely more valuable than the alloy itself. This framework could be pivoted to any \"data-poor\" material sector—aerospace, fusion, or superconductors.
The 6GB VRAM is a non-issue. Quantization (4-bit/GGUF) makes Llama-3 lean, and GPyTorch/BoTorch are efficient. This constraint forces you to build an optimized, edge-ready stack that could eventually run in a mobile lab environment.
**Prioritize the \"Literature-to-Latent-Space\" synthesis.** Don't just use RAG for search; use it to extract the underlying *physics relationships* from sparse papers to bootstrap your Bayesian models. You are building an autonomous scientist, not a calculator. The real win isn't the alloy—it's the **Chromum Protocol.** If this works even 10% better than expected, you've solved the primary bottleneck of modern materials science: the \"Small Data\" problem. Aim bigger: you're not just passing a class; you're creating a scalable platform for the next generation of superalloys.

### The Outsider
This plan is an over-engineered alphabet soup that ignores the reality of your constraints. You are attempting to integrate four distinct, advanced technologies—RAG, GPR, Bayesian Optimization, and Physics Simulation—in eight weeks with a team that lacks the underlying knowledge. This isn't a research project; it’s a collection of buzzwords that will not work together.
Eight weeks is insufficient to even debug the installation of these libraries, let alone build a functional discovery framework. If your data is \"extremely scarce,\" your ML models are just performing expensive interpolation on noise. AI coding tools will give you code that runs, but you won't know if the physics are right. In science, a \"working\" script that produces wrong data is worse than a broken script because it provides a false sense of progress.
Your hardware is a hard \"no.\" 6GB of VRAM cannot handle a modern LLM and a training stack simultaneously. You will spend your two months watching your computer crash. You are trying to build a spaceship with parts for a lawnmower.
**The Outsider’s Reality Check:**
1. Kill the RAG: It’s a resource hog. If research is scarce, an LLM has nothing useful to \"index\" anyway. Use a search engine and read the five relevant papers yourself.
2. Kill the Bayesian Optimization: You don't have the data density to make this meaningful.
3. Focus on the Simulation: Build one solid, analytical model. Use a simple, CPU-based ML tool (like Scikit-learn) only if you need to bridge gaps.
Stop trying to look like a tech startup and start acting like students with a deadline. Simplify until the project is small enough to fit in your head and your 6GB of RAM.

### The Executor
Eight weeks isn't a timeline; it’s a sprint where you’re already behind. This plan is top-heavy with complexity that will crush a 6GB VRAM card and a novice team. Monday morning, you will hit a wall: 6GB VRAM cannot run Llama-3 and a GPyTorch/BoTorch stack simultaneously. You’ll spend half your time managing memory leaks and the other half debugging AI-generated code that uses deprecated BoTorch APIs. AI coding tools are excellent at syntax but catastrophic at physics-informed ML architecture. Without an expert to catch \"garbage-in,\" your Bayesian Optimization will suggest alloy compositions that are physically impossible.
Is it practical? No. Not as written. To finish in 8 weeks, you must simplify:
1.  **Kill the Concurrency:** Do not run the stack together. Use the RAG to extract data into a structured CSV, then shut down Ollama to free VRAM for the ML modules. You cannot afford to \"live-link\" them.
2.  **The 4-Bit Constraint:** Use only 4-bit quantized models for Ollama. Anything larger will trigger disk swapping on your 16GB RAM, making the system unusable.
3.  **Data First, ML Second:** Spend Weeks 1–2 exclusively on manual and RAG-assisted data extraction. If you don't have a clean dataset by Day 14, XGBoost and GPR are useless.
4.  **Pivot the ML:** Bayesian Optimization is overkill for \"extremely scarce\" data. It will overfit on noise. Build a RAG-enhanced physics calculator first. Use the ML only to fill the gaps the physics equations can’t solve.
The fastest path to success: Use the RAG to build a high-quality library of Cr-alloy properties, then run simple analytical simulations. Forget the \"hybrid framework\" dream; build a working tool.

---

## Peer Reviews

**Reviewer 1:** Strongest is E for its pragmatic path (sequential processing, 4-bit quantization). Blind spot is C for ignoring the \"Garbage In, Garbage Out\" risk and data scarcity. Missed by all: Transfer Learning (leveraging databases like Materials Project or similar metals like Mo/W).

**Reviewer 2:** Strongest is E for actionable survival plan and the Day 14 gate. Blind spot is C for \"AI-Hype\" assuming tools replace domain knowledge. Missed by all: Cloud Compute (Colab/Kaggle) and Proxy Validation (DFT datasets).

**Reviewer 3:** Strongest is E for recognizing hardware limits while keeping the project alive. Blind spot is C for treating scarcity as an advantage. Missed by all: Synthetic Data Generation using the \"Analytical Curve Simulation\" to pre-train/calibrate ML.

**Reviewer 4:** Strongest is E for technical mitigations. Blind spot is C for assuming AI proficiency validates physics. Missed by all: Cloud/External Compute and Physics-Informed Neural Networks (PINNs) as regularizers.

**Reviewer 5:** Strongest is E for balancing skepticism with a viable path. Blind spot is C for assuming prompt engineering replaces fundamental physics. Missed by all: Synthetic Data & Experimental Closure—how will students verify predictions without a lab?

---

## Synthesis Verdict

## Where the Council Agrees
- **Hardware Bottleneck:** 6GB of VRAM is insufficient for running RAG (LLM) and ML/Optimization stacks simultaneously. Concurrency must be killed.
- **Data Scarcity is the Real Boss:** The \"extremely scarce\" research on Cr-based superalloys makes Bayesian Optimization and Gaussian Process Regression highly prone to overfitting on noise.
- **The Expertise Gap:** AI coding tools solve syntax but do not provide scientific validation. The team is at high risk of trusting physically impossible \"black box\" results.
- **8-Week Timeline is Aggressive:** The 12-week roadmap in `chromum.md` is already unrealistic for this team; 8 weeks requires immediate radical simplification.

## Where the Council Clashes
- **The Value of the Stack:** The Expansionist (C) views the framework as a revolutionary discovery engine, while others (B, D) view it as an \"alphabet soup\" distraction that obscures the actual materials science.
- **The Role of AI:** One side sees LLMs as force multipliers for synthesis (C), while the other warns they will automate hallucinations (A).

## Blind Spots the Council Caught
- **Cloud Compute:** No advisor initially suggested using Google Colab or Kaggle to bypass local VRAM limits.
- **Synthetic Data:** The team can use their existing \"Analytical Curve Simulation\" to generate synthetic data for ML calibration.
- **Transfer Learning:** The scarcity of Chromium data can be mitigated by borrowing data from chemically similar BCC metals (Mo, W, V).
- **Verification:** Finding an alloy composition is useless if there is no plan for experimental verification (how do you *know* it has <15°C DBTT?).

## The Recommendation
**Pivot to a "Data-First, Physics-Guided" sequential workflow.**
1.  **Stage 1 (Weeks 1-2):** Use LLM-assisted RAG to extract all possible data points into a CSV. If you don't have >50 high-quality points by Day 14, abandon ML and pivot to a meta-analysis.
2.  **Stage 2 (Weeks 3-4):** Use the Analytical Curve Simulation to generate synthetic data. Augment this with transfer learning from Mo/W databases.
3.  **Stage 3 (Weeks 5-8):** Run simple, CPU-based models (Scikit-learn) or GPR on the combined dataset. Use BoTorch only if the signal is clear.
4.  **Hardware Strategy:** Use 4-bit quantized models. Run the LLM and the ML models *sequentially*, never concurrently. Leverage Google Colab for training.

## The One Thing to Do First
**Establish the "Day 14 Data Gate":** Focus exclusively on building the CSV dataset from literature. If the dataset is insufficient by the end of week 2, simplify the project scope immediately to prevent a total failure at week 8.



# Source: council-transcript-20260603.md
# LLM Council Transcript: Thermodynamic Engine for ChromAL
**Date:** 2026-06-03
**Question:** Which thermodynamic engine (Thermo-Calc, pyCalphad, or OpenCalphad) should the ChromAL team (IIT Hyderabad) prioritize for their 9-month ML-guided discovery cycle?

---

## 1. Advisor Responses

### The Contrarian (Response A)
The team is obsessing over the engine while ignoring the fatal flaw: the data. Choosing pyCalphad because it’s "Pythonic" is a recipe for high-fidelity disaster. They are "hunting" for .tdb files, but in thermodynamics, if you don’t own the data, you don’t own the physics. Open-source databases for complex systems like Cr-Fe-Ni-Al are notoriously fragmented or simplified. If they settle for an incomplete TDB just because it fits their budget, their XGBoost model will become a world-class expert at predicting fiction. The resulting 3D-printed prototype will fail because the DBTT predictions were based on missing interaction parameters.

Thermo-Calc is a bureaucratic trap. A 9-month student cycle is far too short to navigate the procurement hurdles of a major institution, let alone the licensing friction of automating a proprietary tool. They will spend month four debugging license server timeouts and "black-box" interface errors instead of optimizing alloys.

OpenCalphad is the "expert" trap. Writing Python wrappers for Fortran/C is an engineering sinkhole for a student team. They will lose months to memory management and brittle bindings, only to find the RTX 4050 is largely irrelevant because the bottleneck is single-threaded CPU Gibbs energy minimization.

The real question they are avoiding: Why build an active engine loop at all? In 9 months, they cannot afford to be software engineers, metallurgists, and ML researchers simultaneously. By attempting to integrate a live thermodynamic engine, they are inviting a three-point failure mode—software integration, data validity, and compute latency—that will stall the project before they ever hit the 3D printer. They should abandon the live engine dream, use a high-quality static dataset, and accept a constrained search space. Anything else is just 3D-printing an expensive paperweight based on bad math.

### The First Principles Thinker (Response B)
You are asking the wrong question. The choice of engine is a distraction from the actual physical constraint: the data. A thermodynamic engine is merely a Gibbs free energy minimizer; its output is only as valid as the Thermodynamic Database (TDB) it consumes. 

The fundamental problem is not software selection, but bridging the gap between static phase stability and the non-equilibrium reality of 3D printing. For a 3D-printed prototype, standard equilibrium calculations are often misleading. You need to model the Scheil-Gulliver solidification path to predict cracking and micro-segregation—phenomena that define whether your Cr-Fe-Ni-Al alloy is a functional superalloy or a pile of ceramic-like shards.

Thermo-Calc is a trap for a 9-month student sprint. "Licensing friction" is not a minor inconvenience; it is a terminal project risk. You cannot afford to spend three months on procurement or API debugging in a proprietary black box. OpenCalphad is a performance optimization for a bottleneck you haven't reached; your RTX 4050 is for the ML stack, and the CPU cycles required for CALPHAD are negligible by comparison.

Strip the problem to its core: You need high-velocity integration between your Bayesian Optimization loop and your thermodynamic priors. Choose **pyCalphad**.

By choosing pyCalphad, you treat thermodynamics as a transparent, hackable part of your BoTorch pipeline. The "cons" of TDB hunting are actually the project's primary research task. If the Moody 2023 TDB is insufficient, you must be able to inspect and modify it—something proprietary tools won't allow. Stop optimizing for "the gold standard" and start optimizing for "integration velocity." If you cannot pipe data directly into your ML loop without a wrapper failing, your 9 months will evaporate. Use the simplest, most Pythonic tool to read the data you find. That is pyCalphad.

### The Expansionist (Response C)
Forget the "student project" mindset. The ChromAL team is sitting on the potential to build the **Linux of Computational Metallurgy**. Choosing **pyCalphad** isn’t a cost-saving measure; it’s a strategic play for total architectural control and exponential scalability. 

The massive, undervalued upside here is **Differentiable Thermodynamics**. By staying native to the Python ecosystem, the team can bridge the gap between Calphad and deep learning. While Thermo-Calc treats thermodynamic data as a static "black box" prior, pyCalphad allows these models to become learnable parameters within the BoTorch loop. This enables an "End-to-End Discovery Engine" that doesn't just find the best Cr-Fe-Ni-Al ratio, but actually refines the underlying thermodynamic descriptions as it ingests experimental data from their 3D prints.

Furthermore, pyCalphad transforms ChromAL from a single-alloy project into a **Generative Design Platform**. They shouldn't just be "hunting" for .tdb files, they should be building the infrastructure to synthesize, curate, and optimize them. If they nail the integration with BoTorch and Streamlit, they aren’t just making a prototype; they’re creating the "GitHub of Materials Science." 

Thermo-Calc is a proprietary dead end that keeps breakthroughs locked in a cage. OpenCalphad is a legacy distraction. pyCalphad is the only path that scales to the cloud, integrates with the next generation of AI agents, and allows for the creation of a massive, community-driven metallurgical intelligence. If this works even better than expected, ChromAL won't just deliver a low-DBTT alloy; it will democratize the discovery of the next hundred years of aerospace materials. This is about owning the entire stack of discovery. Go with pyCalphad and build the engine that makes the "commercial gold standard" obsolete.

### The Outsider (Response D)
The "Commercial Gold Standard" (Thermo-Calc) is a trap for a nine-month student project. You do not have the time to navigate procurement, license renewals, or black-box APIs that refuse to play nice with your Bayesian loop. If the license expires or the budget hits a snag in month six, your project dies. Similarly, OpenCalphad is a technical vanity project. You are building an alloy discovery framework, not a Fortran-to-Python bridge. Every hour spent debugging a "brittle" C wrapper is an hour you aren't training XGBoost or refining your 3D-printing parameters.

The only logical choice is **pyCalphad**.

Forget the "cons" about database hunting—that is a research task, not a software engineering failure. You are already using BoTorch and Streamlit; introducing a library that isn't native to that ecosystem is architectural suicide on this timeline. The "performance overhead" of Python is irrelevant on an RTX 4050 compared to the human overhead of manual data entry or fixing broken proprietary automation. 

You need a functional prototype, not a peer-reviewed thermodynamic proof. If the code runs natively, iterates fast, and costs zero, you win. The experts will tell you about "data quality," but a "gold standard" database is useless if it is trapped behind a GUI you cannot automate. Stick to the Python stack you already have. Use pyCalphad, find the Moody file, and start iterating. Anything else is just adding friction to a clock that is already ticking. Stop trying to build a laboratory and start building a product.

### The Executor (Response E)
Pick **pyCalphad**. You have nine months and a student budget. Thermo-Calc is a non-starter; you’ll waste three months on procurement, licensing, and API permissions before you write a single line of logic. OpenCalphad is a trap; you aren't there to write Fortran wrappers or debug C-Python interfaces. You need to find an alloy, not build a software bridge.

Monday morning, run `pip install pycalphad`. By lunch, you can have thermodynamic priors feeding directly into BoTorch because they live in the same Python ecosystem. No data conversion scripts, no subprocess calls, and no DLL hell. The performance overhead of pyCalphad is irrelevant on an RTX 4050 compared to the weeks you’d lose debugging a brittle wrapper for OpenCalphad. 

Your immediate "Monday Morning" checklist:
1. `pip install pycalphad` and verify the environment.
2. Secure the Moody 2023 .tdb file or a compatible Cr-Fe-Ni-Al database *immediately*. If you can’t find it on GitHub or via a direct email to the authors by Tuesday, pivot your search to the NIMS or NIST repositories.
3. Write the script to map pyCalphad equilibrium outputs to BoTorch constraints.

Everything else is academic noise. You need a functional ML loop that spits out compositions for the printer, not a perfect simulation. pyCalphad is the only engine that lets you iterate fast enough to actually hit a print window in nine months. Stop over-thinking the "best" engine and use the one that works with your existing code right now.

---

## 2. Peer Reviews (Consolidated)

**Strongest Response:** **Response B** (First Principles) was unanimously cited as the strongest. It correctly identified that "integration velocity" is the primary engineering bottleneck and provided the most critical metallurgical insight: the need for **Scheil-Gulliver modeling** to predict cracking in 3D-printed alloys.

**Biggest Blind Spot:** **Response C** (Expansionist) was flagged for "visionary scope creep." It reframed a time-constrained student project as a platform-building mission, ignoring the 9-month physical deadline.

**Universal Council Omissions:**
1. **The DBTT Gap:** Thermodynamics predicts phase stability, not mechanical properties like DBTT. A physics-based bridge or surrogate model is required.
2. **Surrogate Modeling:** Calling CALPHAD engines directly inside an optimization loop is slow. The team should pre-compute a training set and use a fast ML surrogate.
3. **GPU Acceleration:** The RTX 4050 could potentially be leveraged for batch-parallelized Gibbs minimization (e.g., via JAX).
4. **Institutional Licensing:** IIT Hyderabad likely already owns Thermo-Calc licenses; if so, the procurement argument is moot, but the automation argument remains.



# Source: council-transcript-20260606.md
# LLM Council Transcript: DFT vs. Simpler Descriptors for ChromAL

**Date:** June 6, 2026
**Topic:** Viability of Density Functional Theory (DFT) in a 12-month student project to reduce DBTT.

## Framed Question
In the context of the ChromAL project—a student-led initiative aiming to reduce DBTT in Cr-based superalloys from 150°C+ to 0-10°C within 12 months—is it viable and strategically sound to incorporate Density Functional Theory (DFT) calculations? The team has limited knowledge of DFT. Will DFT significantly enhance the speed of DBTT prediction via compositions compared to existing plans using pyCalphad and surrogate ML modeling? Are there simpler computational alternatives (e.g., electronic descriptors like VEC, Bo-Md) that would provide better ROI for a team of this level and timeline?

---

## Advisor Responses

### 1. The Contrarian (Response A)
DFT is the fastest way to kill this project. You have 12 months to achieve a massive 140°C reduction in DBTT—a feat that has eluded materials scientists for decades—and you want to spend those months struggling with convergence issues and pseudopotentials?

The fatal flaw here is the "physics gap." DFT provides ground-state electronic properties at 0K. DBTT is a dynamic, multiscale phenomenon involving dislocation mobility, grain boundary chemistry, and fracture mechanics. To get from a DFT-calculated elastic constant to a DBTT prediction, you need sophisticated multiscale bridges (like Peierls-Nabarro modeling) that your team has neither the time nor the expertise to build.

Stick to electronic descriptors like Valence Electron Concentration (VEC) and the Bo-Md parameters. In a 12-month sprint, "good enough and fast" beats "perfect and late" every time.

### 2. The First Principles Thinker (Response B)
You are asking the wrong question. The problem isn't "how to calculate DBTT"; the problem is that DBTT is a macroscopic, multi-scale kinetic phenomenon that cannot be "predicted" from first principles within a 12-month window by a novice team.

Strip away the desire for "scientific sophistication." Your 12-month constraint demands a **Filtering Strategy**, not a **Physics Discovery Strategy**. DFT is a high-resolution microscope; you need a radar. Stop trying to simulate the "why" and start mapping the "where."

### 3. The Expansionist (Response C)
DFT allows you to colonize the "known unknowns." You are effectively minting your own data. This is the hidden upside: by generating high-fidelity quantum-mechanical data for Cr-alloys where experimental data is sparse, you create a proprietary dataset that provides a massive competitive advantage.

Don't look at DFT as a "speed" hurdle; look at it as a "depth" multiplier. A successful DFT integration doesn't just predict DBTT; it uncovers the *mechanistic* reason for ductility. This is how you turn a student initiative into a legendary materials breakthrough.

### 4. The Outsider (Response D)
Incorporating DFT into a twelve-month student project with "limited knowledge" is a recipe for total failure. You are trying to use a microscope to navigate a forest. DFT is not a "plug-and-play" prediction tool.

The "curse of knowledge" here is the assumption that "more complex" equals "more accurate." Use VEC and Bo-Md to filter your compositions, use pyCalphad for phase stability, and focus your limited time on the ML surrogate.

### 5. The Executor (Response E)
Forget DFT. It is a total non-starter for a 12-month timeline. If you start DFT on Monday morning, you won't have a single useful result for three months. You’ll be stuck debugging cluster environments and wrestling with pseudopotentials while your deadline evaporates.

Instead, go all-in on electronic descriptors like VEC and Bo-Md. These are "Monday morning" tasks. You can find these values in literature and plug them into your models by lunch.

---

## Peer Review Highlights
- **Strongest Argument:** Response A/B/D/E converged on the "12-month deadline" and "physics gap" (0K vs. DBTT) as the primary reasons to avoid DFT.
- **Biggest Blind Spot:** Response C's disregard for the immediate deadline and team expertise level.
- **Universal Omission:** All advisors missed the "Middle Path"—using **pre-computed DFT databases** (Materials Project, AFLOW) as ML features instead of running simulations.




# Source: Cr-Ni-Fe-Al_Research_Papers.txt
List of 6 High-Quality Research Papers on the Cr-Ni-Fe-Al Superalloy System

1. Title: Chromium-based bcc-superalloys strengthened by iron supplements
   Authors: M.C. Moody, M.C. Galetz, and A.J. Knowles
   Journal: Acta Materialia (Vol. 257, 119183)
   Year: 2023
   Link: https://doi.org/10.1016/j.actamat.2023.119183
   Summary: This breakthrough paper demonstrates how iron (Fe) additions solve the solubility challenges in the Cr-Ni-Al system. By increasing the solubility of Ni and Al in the Cr matrix, the researchers achieved a high volume fraction of coherent B2-NiAl precipitates, leading to ultra-low coarsening rates at 1000°C and superior high-temperature strength.

2. Title: Chromium-based Alloys Strengthened by Ordered Phase Precipitation for Gas Turbine Applications
   Authors: D. Locq, P. Caron, C. Ramusat, and R. Mévrel
   Journal: Advanced Materials Research (Vol. 278, pp. 569-574)
   Year: 2011
   Link: https://doi.org/10.4028/www.scientific.net/AMR.278.569
   Summary: An influential study exploring the use of coherent beta-NiAl or beta'-NiAlTi phases in a chromium matrix for turbine blades. It provides a foundational analysis of the microstructural evolution and the inherent challenges of room-temperature brittleness in Cr-based systems.

3. Title: Ferritic Fe–Al–Ni–Cr alloys with coherent precipitates for high-temperature applications
   Authors: C. Stallybrass and G. Sauthoff
   Journal: Materials Science and Engineering: A (Vol. 387-389, pp. 385-390)
   Year: 2004
   Link: https://doi.org/10.1016/j.msea.2004.01.108
   Summary: A highly cited foundational work that established the concept of strengthening a ferritic (BCC) matrix with coherent B2-(Ni,Fe)Al precipitates. This research laid the groundwork for modern Cr-based superalloys by mimicking the gamma/gamma' structure of nickel-based superalloys in a BCC system.

4. Title: A Comparison Between Cr- and Fe-Based Superalloys Strengthened by Hierarchically Structured Precipitates
   Authors: Steffen Neumeier, Jan Vollhüter, and Mathias Göken
   Source: Superalloys 2024: Proceedings of the 15th International Symposium on Superalloys
   Year: 2024
   Link: https://doi.org/10.1080/21663831.2026.2615168
   Summary: This paper provides a direct comparison between Cr-based and Fe-based superalloy systems. It investigates the addition of Titanium (Ti) to form hierarchical B2 and L21 (Heusler) phases, which significantly enhances creep resistance and thermal stability.

5. Title: Development and characterization of novel Cr-NiAl-Fe alloys for high-temperature heat exchangers
   Authors: D. Benitez, J. Vollhüter, S. Neumeier, et al.
   Source: DLR (German Aerospace Center) / COMPASsCO2 Project
   Year: 2024
   Link: https://link.springer.com/article/10.1557/s43577-026-00877-z
   Summary: Part of the H2020 COMPASsCO2 project, this research focuses on optimizing Cr-NiAl-Fe alloys for next-generation solar power plants. It details the stabilization of nanoscale NiAl precipitates using Fe and evaluates their performance in high-temperature creep environments.

6. Title: The Strengthening Effect of (Ni,Fe)Al Precipitates on Ferritic FeNiAlCr Alloys
   Authors: C. Stallybrass, A. Schneider, and G. Sauthoff
   Journal: Intermetallics (Vol. 13, pp. 1263-1268)
   Year: 2005
   Link: https://doi.org/10.1016/j.intermet.2004.07.048
   Summary: This paper dives deep into the thermodynamics and mechanical properties of the (Ni,Fe)Al strengthening phase. It explains the critical role of chemical composition in maintaining precipitate coherency and controlling the lattice misfit, which is essential for high-temperature durability.

7. Title: Computational studies on BCC superalloys
Link: https://www.sciencedirect.com/science/article/pii/S1359646225002672#sec0002
Comments: Check how B2 phases in NiTi shape Memory Alloys are designed to possibly find ductile methods for BCC superalloys


# Source: HEA_Thermodynamic_Databases.md
# Open-Source Thermodynamic Databases for High-Entropy Alloys (HEAs)

This document provides a list of open-source thermodynamic databases (TDB files) compatible with **pyCalphad**, with a particular focus on **Chromium (Cr)-based** systems and common HEA constituents (Fe, Ni, Al, Co, Mn, etc.).

---

## 1. Primary HEA Databases

### **HEAv2.tdb (Hallstedt et al.)**
*   **Elements:** Al, C, Co, Cr, Fe, Mn, Ni
*   **Description:** Specifically assessed for High-Entropy Alloys. This is widely considered the "gold standard" for open-source HEA research in the Cantor alloy system and its Al/C variations.
*   **Source:** Materials Genome Foundation
*   **Download:** [HEAv2.tdb (Raw GitHub)](https://raw.githubusercontent.com/Materials-Genome-Foundation/TDB-files/master/HEA/HEA_v2.tdb)

### **NIST AlCoCrNi (Liu et al. 2016)**
*   **Elements:** Al, Co, Cr, Ni
*   **Description:** Developed by Richard Otis and Zi-Kui Liu (the creators of pyCalphad). It is highly optimized for the Al-Co-Cr-Ni system and is frequently used in pyCalphad tutorials.
*   **Source:** NIST Materials Data Repository
*   **Download:** [AlCoCrNi-2016Liu.TDB](https://get.nist.gov/mdr/handle/11256/739) (Search for the .tdb file in the landing page)

### **MatCalc Open Databases (mc_fe.tdb & mc_ni.tdb)**
*   **Elements:** Fe, Al, B, C, Co, Cr, Cu, Mn, Mo, N, Nb, Ni, Si, Ta, Ti, V, W, etc.
*   **Description:** MatCalc Engineering provides "Basic" versions of their industrial databases under the Open Database License (ODbL).
    *   **mc_fe.tdb:** Optimized for steels, including **9–12% Cr steels** and high-Cr ferritic superalloys.
    *   **mc_ni.tdb:** Optimized for Ni-base superalloys, covering Cr-rich phases like **Sigma ($\sigma$)** and **Laves**.
*   **Download:** [MatCalc Official Open Databases](https://www.matcalc.at/index.php/databases/open-databases)
    *   [mc_fe_v2.062.tdb (Fe-rich)](https://www.matcalc.at/images/stories/Download/Database/mc_fe_v2.062.tdb)
    *   [mc_ni_v2.011.tdb (Ni-rich)](https://www.matcalc.at/images/stories/Download/Database/mc_ni_v2.011.tdb)

---

## 2. Chromium-Rich & Refractory Databases

### **NIMS CRFENI.tdb**
*   **Elements:** Cr, Fe, Ni
*   **Description:** A high-quality assessment of the fundamental Cr-Fe-Ni ternary system. This is the "backbone" for almost all Cr-rich stainless steels and superalloys.
*   **Source:** National Institute for Materials Science (NIMS)
*   **Download:** [NIMS MatNavi CPDDB](https://cpddb.nims.go.jp/en/) (Requires free registration).
*   **Alternative Mirror:** [CRFENI.TDB (GitHub Mirror)](https://github.com/richardotis/pycalphad-sandbox/blob/master/CRFENI.TDB)

### **GHEA (Genoa High Entropy Alloys)**
*   **Elements:** Al, Co, Cr, Fe, Ni, Mo, Ta, W, C
*   **Description:** Specifically cited for **Cr-based BCC-A2** solid solutions and refractory HEAs. Includes critical intermetallic phases like $\sigma$, Laves-C14, and $\mu$.
*   **Access:** Usually requires contacting the [COMAT Group (University of Genoa)](https://www.comat.unige.it/projects/ghea-database) or searching supplementary material for *Gambaro et al. (2024)*.

### **Refractory Binary Assessments (Cr-X)**
For ultra-high temperature Cr-based alloys, you can combine these specific binary assessments found in the **TDBDB** or **SGTE** collections:
*   **Cr-Nb:** [Jiang et al. (2018)](https://doi.org/10.1016/j.calphad.2018.06.002) - High-quality 3rd gen assessment.
*   **Cr-Ta:** [Jiang et al. (2019)](https://doi.org/10.1515/ijmr-2019-1101) - Includes Laves C14/C15 polytypes.
*   **Cr-Mo:** [Frisk (1991)](https://doi.org/10.1016/0364-5916(91)90030-S) - Standard assessment for the continuous BCC solid solution.
*   **Download Source:** Search for these authors on [TDBDB](https://avdwgroup.engin.brown.edu/).

---

## 3. General & Specialized Databases

### **COST507 (Light Metal Alloys)**
*   **Elements:** 27 components (including **Cr, Mo, Nb, Ta, Ti, Zr**, Al, Fe, Ni, etc.)
*   **Description:** A classic database developed for light alloys but contains the most comprehensive **open-source refractory metal parameters** available in a single file.
*   **Download:** [COST507.tdb (Fixed for pyCalphad)](https://gist.github.com/bocklund/c4714ddbc0500c78e6fe255a763e7550)

### **Refractory HEA Resources (ULTERA Project)**
*   **Elements:** Cr, Mo, Nb, Ta, V, W
*   **Description:** The ULTERA project (Texas A&M) uses **ESPEI** to generate databases for refractory HEAs.
*   **Access:** [ULTERA Data Portal](https://ultera.org) or [PhaseForge GitHub](https://github.com/PhasesResearchLab/PhaseForge).

---

## 4. Commercial / Premium Databases

> These require a paid license but offer the most comprehensive, validated assessments for production-grade HEA modeling.

### **TCHEA8 (Thermo-Calc Software)**
*   **Elements (27):** Al, B, C, Co, Cr, Cu, Fe, Hf, Ir, Mn, Mo, N, Nb, Ni, O, Re, Rh, Ru, Si, Sn, Ta, Ti, V, W, Y, Zn, Zr
*   **Phases:** 713 assessed phases (FCC, BCC, HCP, B2, σ, Laves, µ, liquid, etc.)
*   **Description:** The industry-standard database for HEA/MPEA/CCA thermodynamic modeling. v8 (2025b) added **Oxygen** for oxidation modeling. Includes thermophysical properties (density, viscosity, thermal conductivity) and elastic constants. Compatible with the **MOBHEA** mobility database for kinetic simulations (Scheil solidification, diffusion).
*   **Software:** [Thermo-Calc](https://thermocalc.com/) (commercial license required)
*   **Info:** [TCHEA Database Page](https://thermocalc.com/products/databases/high-entropy-alloys/)

### **PanHEA (CompuTherm / Pandat)**
*   **Elements (21+):** Al, Co, Cr, Cu, Fe, Hf, Mn, Mo, Nb, Ni, Si, Sn, Ta, Ti, V, W, Zr, and more
*   **Description:** A three-part database suite for the Pandat™ software:
    *   **PanHEA_TH** — Thermodynamic (phase equilibria, solidification)
    *   **PanHEA_MB** — Atomic mobility (diffusion, kinetics)
    *   **PanHEA_TP** — Thermophysical properties (molar volume, surface tension, viscosity)
*   **Strengths:** Excellent for **high-throughput screening** and **eutectic HEA design**. Supports solidification simulations (Scheil, PanSolidification modules).
*   **Software:** [Pandat™](https://computherm.com/pandat) (commercial license required)
*   **Info:** [PanHEA Page](https://computherm.com/panhea)

### **PanRHEA (CompuTherm / Pandat)**
*   **Elements:** Cr, Hf, Mo, Nb, Re, Ta, Ti, V, W, Zr (refractory-focused)
*   **Description:** A dedicated database for **Refractory High-Entropy Alloys (RHEAs)**, following the same TH/MB/TP structure as PanHEA. Optimized for the distinct phase behaviors (BCC solid solutions, Laves, σ) of refractory systems at ultra-high temperatures.
*   **Software:** [Pandat™](https://computherm.com/pandat) (commercial license required)
*   **Info:** [PanRHEA Page](https://computherm.com/panrhea)

### **MatCalc Engineering Premium (mc_hea.tdb)**
*   **Elements:** Broad coverage including Al, Co, Cr, Cu, Fe, Mn, Mo, Nb, Ni, Si, Ta, Ti, V, W
*   **Description:** MatCalc Engineering offers premium databases (`mc_hea`) beyond the open "Basic" versions listed in Section 1. These include refined HEA-specific interaction parameters and are validated against a wider range of experimental data. Includes precipitation kinetics modeling.
*   **Software:** [MatCalc](https://matcalc-engineering.com/) (license required for premium)
*   **Info:** [MatCalc Databases](https://matcalc-engineering.com/databases/)

---

## 5. Additional Open-Source & Community Databases

### **OpenCalphad Community Databases**
*   **Elements:** Varies by system (solder, light alloy, and contributed multicomponent files)
*   **Description:** OpenCalphad is a free, open-source CALPHAD software that supports standard TDB files. While it doesn't ship a single dedicated HEA database, the community maintains various contributed TDB files. TDB files from Thermo-Calc, Pandat, or literature sources are generally compatible.
*   **Download:** [OpenCalphad Databases](http://www.opencalphad.org/)
*   **GitHub:** [OpenCalphad GitHub](https://github.com/sundmanbo/opencalphad)

### **SGTE Unary (PURE5) Database**
*   **Elements:** All elements from H to Pu
*   **Description:** The foundation of nearly all CALPHAD databases. Contains assessed Gibbs energy functions for pure elements in all their stable and metastable modifications (298.15 K to gaseous state). **Essential reference** — any custom-assembled HEA database *must* use consistent unary descriptions.
*   **Access:** [SGTE Website](https://www.sgte.net/) (the standard SGTE Unary 5.0 data is embedded in most commercial software; standalone versions require SGTE membership)
*   **Note:** The open **COST507.tdb** (Section 3) uses SGTE-compatible unary data.

### **Ti-Hf-Zr-Nb-Ta Quinary Assessment**
*   **Elements:** Ti, Hf, Zr, Nb, Ta
*   **Description:** A comprehensive CALPHAD assessment for the prototypical refractory HEA system (Senkov alloy family). Includes BCC and HCP phase modeling critical for predicting the BCC→HCP decomposition at intermediate temperatures (500–1000 °C). Published TDB files are available in supplementary materials of recent papers.
*   **Key References:** Search for *"CALPHAD assessment Ti-Hf-Zr-Nb-Ta"* in journals: *CALPHAD*, *Acta Materialia*, *Journal of Alloys and Compounds*.
*   **Tip:** Check supplementary materials — authors increasingly share .tdb files on Zenodo or GitHub.

### **ESPEI-Generated Custom Databases**
*   **Elements:** User-defined (any system supported by pycalphad)
*   **Description:** ESPEI (Extensible Self-optimizing Phase Equilibria Infrastructure) lets you build your own CALPHAD databases from scratch using Bayesian parameter estimation. Ideal for **niche HEA systems** not covered by existing databases.
*   **Software:** [ESPEI Docs](https://espei.org) | [GitHub](https://github.com/PhasesResearchLab/ESPEI)
*   **Workflow:** Input experimental data (phase boundaries, enthalpies, activities) → ESPEI fits Gibbs energy parameters → outputs a validated .tdb file.

---

## 6. Data-Driven & ML-Oriented HEA Resources

> Not CALPHAD TDB databases per se, but highly valuable for screening, validation, and ML-integrated workflows.

### **COD'HEM (Consolidated Database of High Entropy Materials)**
*   **Data Type:** Experimentally measured mechanical properties (yield strength, UTS, Young's modulus, hardness)
*   **Description:** A curated, open-access database maintained by the MCDC group at Clemson University. Query by composition, phases, and properties. Ideal for validating CALPHAD-predicted phase assemblages against experimental outcomes.
*   **Access:** [COD'HEM (Clemson)](https://codhem.clemson.edu/)

### **ULTERA + Zenodo Datasets**
*   **Data Type:** Composition–property–phase data for refractory HEAs/CCAs
*   **Description:** The ULTERA (ULtrahigh TEmperature Refractory Alloys) project at Texas A&M curates mechanical, thermodynamic, and phase data specifically for refractory MPEAs. Datasets are published on Zenodo with DOI-backed citations.
*   **Access:** [ULTERA Portal](https://ultera.org) | [Zenodo Datasets](https://zenodo.org/communities/ultera)

### **Kaggle & Mendeley HEA Datasets**
*   **Data Type:** Composition–phase–property tabular data (CSV/Excel)
*   **Description:** Community-curated datasets aggregating HEA literature data. Useful for ML model training (phase prediction, hardness regression). Not CALPHAD-compatible directly, but excellent for cross-validation.
*   **Search:** [Kaggle "high entropy alloy"](https://www.kaggle.com/search?q=high+entropy+alloy) | [Mendeley Data](https://data.mendeley.com/)

---

## 7. Meta-Search Engines (Finding New Databases)

If you need a specific system (e.g., **Cr-Ta-Si** or **Cr-Nb**), use these search engines to find TDB files published in academic literature:

*   **TDBDB (Thermodynamic DataBase DataBase):** [avdwgroup.engin.brown.edu](https://avdwgroup.engin.brown.edu/)
    *   Maintained by the Axel van de Walle group. Search by elements to find the exact .tdb file from a paper.
*   **NIMS Materials Database:** [mits.nims.go.jp](https://mits.nims.go.jp/)
*   **Journal Supplementary Materials:** When you find a relevant paper in *CALPHAD*, *Acta Materialia*, or *Journal of Alloys and Compounds*, always check the **Supplementary Material** / **Data Availability** section for .tdb files.
*   **GitHub Search:** Search for `extension:tdb CALPHAD` or `HEA tdb` on [GitHub](https://github.com/search) to find researcher-shared databases.
*   **Zenodo:** Search for `"thermodynamic database" "high entropy"` on [Zenodo](https://zenodo.org/) for DOI-backed, citable datasets.

---

## 8. Integration with pyCalphad

To use these databases in your Python environment:

```python
from pycalphad import Database, equilibrium, variables as v

# 1. Load the database (ensure the file is in your directory)
dbf = Database('HEAv2.tdb')

# 2. Define your components (Always include 'VA' for vacancies)
components = ['CR', 'FE', 'NI', 'AL', 'VA']

# 3. Select phases (Check the TDB file for exact names, e.g., BCC_A2, FCC_A1)
# Tip: Open the .tdb in a text editor to see phase names
phases = ['LIQUID', 'BCC_A2', 'FCC_A1', 'B2_REWARD']

# 4. Define conditions
# Example: Cr-based alloy with 10% Fe, 10% Ni, 5% Al at 1200K
conditions = {
    v.X('FE'): 0.1,
    v.X('NI'): 0.1,
    v.X('AL'): 0.05,
    v.T: 1200,
    v.P: 101325
}

# 5. Calculate equilibrium
res = equilibrium(dbf, components, phases, conditions)
print(res)
```

### **Important Notes for Users:**
1.  **Phase Names:** TDB files use specific strings for phases (e.g., `BCC_A2`, `FCC_A1`, `LIQUID`). Always check the internal text of the `.tdb` file.
2.  **Vacancies ('VA'):** pyCalphad requires `'VA'` to be included in the components list for most assessments.
3.  **Reference States:** Most of these databases use **SGTE PURE5 (Unary)** reference states. Do not mix data from different databases unless you are sure they use the same reference state.



# Source: Master_Plan.md
# ChromAL Master Plan: ML-Guided Superalloy Discovery
**Project:** Discovery of Low-DBTT Cr-Fe-Ni-Al Superalloys
**Team:** ChromAL Research Team (CFI / 3DP Club, IIT Hyderabad)
**Version:** 1.0 (Synthesized Master Plan)

---

## 1. Project Vision & Goals
The goal of **ChromAL** is to replace expensive, imported Nickel-based superalloys (Inconel 718/625) with a Chromium-based system that is stable at 1000°C. 

### Core Success Metrics:
*   **DBTT Reduction:** Drive the Ductile-to-Brittle Transition Temperature (DBTT) from >300°C to **<100°C** (Ideal target: <15°C).
*   **Mechanical Strength:** Yield Strength **>1000 MPa** at operating temperatures.
*   **Stability:** Maintain performance at **900°C–1000°C** with high oxidation resistance.
*   **Demonstration:** 3D-print a functional **inner turbine blade** component.

---

## 2. System Architecture: The "Selective Reiteration" Loop
We will use a hybrid **Physics + ML + RAG** framework. This system is designed to run locally on an **RTX 4050 (6GB VRAM)**.

### The Four-Layer Stack:
1.  **RAG Literature Engine (Ollama + ChromaDB):** Local AI assistant that mines research papers for alloying trends and historical DBTT data.
2.  **Property Predictor (XGBoost + Gaussian Process):** A robust "Forward Model" that predicts DBTT and strength for any given composition.
3.  **Active Optimizer (Bayesian Optimization):** An "Inverse Model" that suggests the best *next* composition to synthesize, minimizing trial-and-error.
4.  **Streamlit Dashboard:** A unified web UI for the whole team to upload data, query the LLM, and view predicted alloy curves.

---

## 3. Data & Feature Engineering (The Scientific Core)
Raw data is "noisy." We will convert experimental results into **Metallurgical Descriptors** to guide the ML.

### Key Features to Extract:
*   **Compositional Features:** Atomic percentages (at%) of Cr, Fe, Ni, Al.
*   **Physics Descriptors:**
    *   **VEC (Valence Electron Concentration):** Predicts BCC vs. FCC stability.
    *   **δ (Atomic Size Mismatch):** Measures lattice distortion.
    *   **ΔH_mix (Mixing Enthalpy):** Indicates phase stability.
*   **XRD Features:** BCC/FCC phase fractions and lattice parameters (using `pymatgen`).
*   **ThermoCalc Priors:** Equilibrium phase fractions at 25°C and 1000°C.

### Target Variables:
*   **Primary:** DBTT (°C).
*   **Secondary:** Yield Strength, Elongation, Oxidation resistance.

---

## 4. Technical Modules

### Module A: RAG Literature Engine
*   **LLM:** `Mistral-7B` or `Llama-3-8B` (via Ollama).
*   **Vector DB:** ChromaDB (Local).
*   **Workflow:** Index project PDFs (papers, manuals, logs) → Retrieve context → Synthesize answers with citations.

### Module B: The Forward Predictor
*   **Model:** Ensemble of **XGBoost** (for tabular accuracy) and **Gaussian Process Regression** (for uncertainty estimation).
*   **Why GPR?** It provides a "Confidence Interval" (e.g., *DBTT = 85°C ± 12°C*), which is critical for small experimental datasets.

### Module C: Analytical Curve Simulator
Instead of predicting every point on a graph, we predict the *defining parameters* and plug them into physics equations:
*   **Stress-Strain:** Use the **Ramberg-Osgood Equation** calibrated by predicted Yield Strength and UTS.
*   **DBTT Energy:** Use a **Hyperbolic Tangent Fit** to reconstruct the Charpy impact curve.

### Module D: Bayesian Optimizer (BoTorch)
*   **Goal:** Find the global minimum of DBTT.
*   **Constraint:** Compositions must stay within stable phase regions defined by ThermoCalc maps.

---

## 5. Implementation Roadmap (9-Month Timeline)

| Phase | Months | Key Deliverables |
| :--- | :--- | :--- |
| **1: Setup** | 1–2 | Python env, Ollama setup, Initial literature DBTT dataset (50+ rows). |
| **2: Baseline** | 3–4 | First prototype samples (3D-printed), XRD/EDAX/UTM characterization, Baseline XGBoost model. |
| **3: Optimization** | 5–6 | **30% DBTT reduction** achieved through ML-suggested compositions. |
| **4: Finalization** | 7–8 | 3D-printed turbine blade, Final model validation, LaTeX Technical Report. |
| **5: Expo** | 9 | Live demo of the Streamlit app at **Delta Expo**. |

---

## 6. Team Roles & Responsibilities

### **MI Group (Material Informatics)**
*   Develop the Python framework and UI.
*   Train property predictors and run the Optimizer.
*   Maintain the shared database (`master_dataset.csv`).

### **CC Group (Characterization & Composition)**
*   Run ThermoCalc simulations for bounds.
*   Fabricate alloys via 3D printing.
*   Conduct XRD, EDAX, UTM, and Charpy testing.

### **Doc Group (Technical Documentation)**
*   Manage the RAG knowledge base (Papers/Obsidian).
*   Extract historical data from literature.
*   Draft the final research paper and technical data sheets.

---

## 7. Software Stack Summary
*   **Language:** Python 3.10+
*   **UI:** Streamlit (Multi-user access via LAN).
*   **ML:** Scikit-learn, XGBoost, BoTorch/GPyTorch.
*   **RAG:** LlamaIndex, Ollama, ChromaDB.
*   **Materials:** `pymatgen`, `matminer`.
*   **Documentation:** LaTeX, Obsidian.

---

## 8. Critical Risks & Fallbacks
*   **Small Dataset:** Use Literature data and ThermoCalc synthetic data to "pre-train" models.
*   **VRAM Limit:** Run LLM (Ollama) and Training (PyTorch) sequentially, not simultaneously.
*   **Unphysical Results:** Always cross-verify ML composition suggestions with ThermoCalc phase maps.

---
**"A data-driven alloy is only as good as the physics we feed it."**



# Source: Student_Cloud_Funding_Guide.md
# Student Guide: Accessing Free Cloud Infrastructure (₹0 Budget)

This guide outlines how to secure the necessary cloud credits to run the 100,000 simulations and ML training for the ChromAL project without spending your own money.

---

## 1. GitHub Student Developer Pack (Priority #1)
This is the most valuable resource for student teams. It provides a massive bundle of free tools.

*   **Key Benefit:** **$200 in DigitalOcean credits** (Valid for 1 year).
*   **Use Case:** Use these credits to spin up a 20-node Dask cluster to run all 100k pyCalphad simulations in under 1 hour.
*   **How to Apply:**
    1.  Go to [education.github.com/pack](https://education.github.com/pack).
    2.  Click "Get the pack."
    3.  **Requirements:** You must use your school-issued email address (`.edu` or equivalent like `.ac.in`).
    4.  **Verification:** You will need to upload a photo of your Student ID card or a current semester fee receipt.
    5.  **Approval Time:** Usually 2–5 days.

---

## 2. Google Cloud for Students (GCP)
*   **Key Benefit:** **$300 in credits** + Free Tier usage.
*   **Use Case:** High-memory instances for GPR model training or using Google Kubernetes Engine (GKE) for scaling.
*   **How to Apply:**
    1.  Visit [cloud.google.com/edu/students](https://cloud.google.com/edu/students).
    2.  Register with your student email.
    3.  **Pro Tip:** Do not use these credits for small tasks. Save them for the "Big Training Run" in Q2.

---

## 3. AWS Activate for Students
*   **Key Benefit:** **$1,000 – $5,000 in credits** (if eligible via an incubator) or smaller amounts via AWS Educate.
*   **Use Case:** Accessing A100/H100 GPUs which are expensive but necessary for very large Gaussian Process models.
*   **How to Apply:**
    1.  Check if your university is an [AWS Educate](https://aws.amazon.com/education/awseducate/) member.
    2.  If you are part of a college startup cell, ask them for an "Activate Org ID." This unlocks the $1,000+ credit tier.

---

## 4. Azure for Students
*   **Key Benefit:** **$100 in credits** (No credit card required).
*   **Use Case:** Good for hosting the Streamlit Digital Twin (Phase 4) or small SQL databases for your RAG data.
*   **How to Apply:**
    1.  Go to [azure.microsoft.com/free/students/](https://azure.microsoft.com/free/students/).
    2.  Sign in with your university account.

---

## 5. Free "Permanent" Resources (No Application Needed)
If you don't want to wait for approvals, use these immediately:

| Platform | Best For | Free Limit |
| :--- | :--- | :--- |
| **Kaggle** | GPU Training | 30 hours/week of NVIDIA T4/P100 GPUs. |
| **Google Colab** | Prototyping | ~12-hour sessions with limited GPU/TPU access. |
| **Oracle Cloud** | Databases/Hosting | "Always Free" tier includes 4 ARM Ampere A1 Compute instances (24GB RAM). |

---

## Action Plan for the Team (Next 48 Hours)
1.  **Student 1:** Apply for the **GitHub Student Pack** (Target: DigitalOcean credits).
2.  **Student 2:** Apply for **Azure for Students** (Quickest approval, use for testing).
3.  **Student 3:** Sign up for **Kaggle** and verify phone number (Immediate access to GPUs).

**Important Note:** When using these credits, **ALWAYS** set up "Budget Alerts" to notify you if you are spending credits faster than expected. Use "Spot Instances" (DigitalOcean calls them "Droplets") to make your credits last 5x longer.



