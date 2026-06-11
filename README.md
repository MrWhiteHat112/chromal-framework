# ChromAL: AI-Guided Superalloy Discovery

## 🌟 Overview
ChromAL is a research framework designed to accelerate the discovery of **Chromium-based superalloys**. These alloys are being developed as a sustainable alternative to traditional Nickel-based superalloys (like Inconel), with the goal of reducing dependency on imported Nickel while maintaining high-performance at extreme temperatures (up to 1000°C).

The biggest challenge with Chromium is its brittleness at room temperature. This project uses **Machine Learning (ML)** to "hunt" for the perfect chemical recipe that makes these alloys tough and ductile instead of brittle.

## 🎯 The Ultimate Aim
The goal is to find an alloy composition that achieves:
1. **Low DBTT (< 100°C):** The "Ductile-to-Brittle Transition Temperature" is the point where a metal becomes fragile. We want to lower this as much as possible so the material stays tough during handling and operation.
2. **High Strength:** Able to withstand over 1000 MPa of stress at 900°C.
3. **3D Printability:** Designing compositions that can be used in advanced additive manufacturing to create complex parts like turbine blades.

## 🧠 How the System Works (The ML Core)
The "ML Core" prototype acts as a digital laboratory. Instead of physically melting and testing thousands of different recipes (which is slow and expensive), we use a "Predict-and-Verify" loop:

### 1. The Sanity Filter (Schema)
Before any math happens, the system ensures the alloy recipe is physically possible (e.g., the ingredients must sum to exactly 100%).

### 2. Feature Engineering (The Physics Secret)
ML models are better at predicting properties when they understand the **physics** of the ingredients. Our system automatically calculates metallurgical descriptors like:
- **VEC (Valence Electron Concentration):** Predicts if the atoms will pack into a stable structure.
- **Delta (δ):** Measures how much the different-sized atoms "stretch" the crystal lattice, which adds strength.

### 3. The Surrogate Predictors (The Oracle)
We use two types of models to guess the properties of a new alloy:
- **XGBoost:** A powerful "decision tree" model that gives highly accurate predictions.
- **Gaussian Process (GPR):** A model that not only predicts the property but also tells us **how certain it is**. If the model says "I think the DBTT is 50°C, but I'm only 20% sure," we know we need more data there.

### 4. Bayesian Optimization (The Explorer)
This is the "brain" that suggests what to do next. It looks at all our data and recommends 3 new recipes that have the highest potential to reach our goals. It balances **Exploitation** (testing things near known good recipes) and **Exploration** (testing totally new areas where it's currently uncertain).

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Installed dependencies from `requirements.txt`

### Running the Prototype
To see the system in action using the included sample data, run:
```bash
python main.py
```

### Project Structure
- `src/ml_core/`: The "brains" of the system (Schema, Features, Predictor, Optimizer).
- `data/`: Experimental results and dummy training data.
- `main.py`: The entry point that runs the full discovery loop.

---
**ChromAL Research Team**  
*Developing the future of materials through informatics.*
