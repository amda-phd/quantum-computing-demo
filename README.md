# Quantum Computing Demo (Qiskit)

This repository contains a set of **interactive Jupyter notebooks** designed to introduce the core concepts of **quantum computing** through simple, visual, and progressively more sophisticated examples.

The goal is **not to be mathematically exhaustive**, but to build **intuition**—starting from a single qubit and ending with a full quantum algorithm.

---

## 🎯 Purpose

This project is intended for:

- 🧠 Engineers and developers new to quantum computing
- 🎤 Live demos and presentations
- 📚 Self-guided learning using Qiskit

The notebooks walk through the **key ideas that make quantum computing powerful**:

- Superposition
- Probability amplitudes
- Phase and interference
- Entanglement
- Quantum algorithms (Grover’s)

---

## 🧭 Learning Path (Recommended Order)

The notebooks are designed to be followed **in order**. Each step builds on the previous one.

---

### 1️⃣ [Random Number Generator](notebooks/random_number_generator.ipynb)

**Concept:** Classical vs Quantum randomness  

- Compare classical randomness with quantum randomness
- Introduces measurement and probabilistic outcomes

---

### 2️⃣ [Quantum RNG (Hadamard)](notebooks/quantum_rng.ipynb)

**Concept:** Superposition  

- Create a qubit in a 50/50 state using `H`
- Demonstrates intrinsic quantum randomness

👉 First key idea:
> A qubit can exist in multiple states simultaneously

---

### 3️⃣ [Qubit Biasing](notebooks/qubit_biasing.ipynb)

**Concept:** Controlling probabilities  

- Use `Ry(θ)` rotations
- Tune probabilities continuously (not just 50/50)

👉 Key insight:
> Quantum computing lets you *program probabilities*, not just observe them

---

### 4️⃣ [Single Qubit Interference](notebooks/single_qubit_interference.ipynb)

**Concept:** Phase → interference  

- Shows how phase changes affect outcomes
- Demonstrates:
  - `H → H` → always `0`
  - `H → Z → H` → always `1`

👉 Key insight:
> Phase is invisible—but becomes observable through interference

---

### 5️⃣ [Bell State](notebooks/bell_state.ipynb)

**Concept:** Entanglement  

- Create the Bell state:  
  \[
  \frac{1}{\sqrt{2}}(|00⟩ + |11⟩)
  \]

- Observe perfect correlation:
  - Only `00` and `11` appear
  - Never `01` or `10`

👉 Key insight:
> Qubits can be correlated in ways that are impossible classically

---

### 6️⃣ [Grover's Algorithm](notebooks/grover_algorithm.ipynb)

**Concept:** Amplitude amplification  

- Search among 4 states
- Use:
  - superposition
  - phase marking (oracle)
  - interference (diffuser)

👉 Result:
- Correct answer amplified to ~100% probability

👉 Key insight:
> Quantum algorithms don’t try answers faster—they reshape probability so the right answer emerges

---

## 🧠 Big Picture

This sequence builds a complete mental model:

| Step | Concept | Key idea |
| ---- | ------- | -------- |
| Classical RNG | Deterministic chaos | Randomness as an algorithm |
| Quantum RNG | Superposition | True randomness from nature |
| Qubit biasing | Amplitude control | Program the bias, not just the flip |
| Interference | Phase → outcome | Invisible phase becomes measurable |
| Bell state | Entanglement | Correlations beyond classical probability |
| Grover | All combined | Interference as a computational tool |

---

## 🛠 How to Make This Work

### Prerequisites

You need **Python 3.9+** and **Jupyter** installed. If you don't have Jupyter yet:

```bash
pip install jupyter
```

### Set up a virtual environment

It's recommended to run everything inside a virtual environment to keep dependencies isolated:

```bash
python -m venv .venv
source .venv/bin/activate       # macOS / Linux
# .venv\Scripts\activate        # Windows

pip install -r requirements.txt
```

Then launch Jupyter from the project root:

```bash
jupyter notebook
```

Open any notebook from the `notebooks/` folder.

### Run on a real quantum computer (optional)

All notebooks support switching between a **local simulator** (default) and a **real IBM quantum computer** — just toggle one line:

```python
USE_SIMULATOR = False   # in the Configuration cell of any notebook
```

To use a real QPU you need a free IBM Quantum account. Sign up at:

**👉 <https://quantum.cloud.ibm.com/>**

Once registered, copy your API token and add it to a `.env` file in the project root (use `.env.example` as a template):

```
IBM_QUANTUM_TOKEN=your-token-here
IBM_QUANTUM_CHANNEL=ibm_quantum_platform
IBM_QUANTUM_INSTANCE=          # leave blank to use the default
```

The free tier gives access to several real quantum processors with no cost.