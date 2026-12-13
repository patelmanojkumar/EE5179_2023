# EE5179 Course Guide

This guide organizes the available material for **Deep Learning for Imaging**
at IIT Madras. It is a repository-level study guide, not an official course
document.

## 1. Python and scientific computing

- Python data structures and control flow
- NumPy arrays, broadcasting, indexing, and aggregation
- Matplotlib visualization
- Recommended resources: `Tutorials/Tutorial_1/Python_Basics.ipynb`

## 2. Linear models

- Linear regression
- Mean squared error
- Gradient-based parameter updates
- Recommended resources: `Tutorials/Tutorial_1/Lin_Reg.ipynb`

## 3. Neural networks and multilayer perceptrons

- Tensors and automatic differentiation
- Fully connected layers
- ReLU and sigmoid activations
- Softmax and cross-entropy
- Backpropagation
- Training, validation, and test splits
- Recommended resources:
  - `Tutorials/Tutorial_2/pytorch_basics.py`
  - `Assignments/Assignment_1/`

## 4. MNIST workflow

Assignment 1 demonstrates a typical imaging pipeline:

1. Download and inspect the dataset.
2. Split training data into training and validation subsets.
3. Flatten or batch image tensors.
4. Implement a multilayer perceptron.
5. Train with an optimizer and a cross-entropy loss.
6. Evaluate on held-out test data.
7. Inspect a confusion matrix and common failure cases.
