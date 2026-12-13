# EE5179: Deep Learning for Imaging

Course resources for **EE5179 (2023), IIT Madras**. This repository contains
introductory tutorials and the first programming assignment on multilayer
perceptrons.

## Repository structure

```text
.
├── Tutorials/
│   ├── Tutorial_1/
│   │   ├── Python_Basics.ipynb
│   │   ├── NumPy.ipynb
│   │   └── Lin_Reg.ipynb
│   └── Tutorial_2/
│       └── pytorch_basics.py
├── Assignments/
│   └── Assignment_1/
│       ├── MA22M006_MLP_1.ipynb
│       ├── MA22M006_MLP_1.pdf
│       └── Pytorch_MLP.ipynb
├── COURSE_OUTLINE.md
└── requirements.txt
```

## Getting started

Python 3.9+ is recommended. Create a virtual environment and install the
course dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Launch the notebooks:

```bash
jupyter lab
```

Open the notebooks under `Tutorials/` before starting Assignment 1. The
assignment uses MNIST and contains both a PyTorch implementation and a
from-scratch NumPy implementation.
