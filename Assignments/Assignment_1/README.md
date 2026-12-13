# Assignment 1: Multilayer Perceptron

This assignment trains a multilayer perceptron on MNIST handwritten digits.

## Files

- `MA22M006_MLP_1.ipynb`: NumPy/PyTorch implementation of forward propagation,
  backpropagation, and training.
- `Pytorch_MLP.ipynb`: PyTorch `torch.nn.Module` implementation.
- `MA22M006_MLP_1.pdf`: Submitted notebook report.

## Learning goals

- Understand flattened image tensors and one-hot targets.
- Implement ReLU, sigmoid, softmax, and cross-entropy concepts.
- Compare a NumPy implementation with a PyTorch implementation.
- Track training and validation loss.
- Evaluate accuracy and inspect the confusion matrix.

## Run the notebook

The MNIST data is downloaded automatically by `torchvision`. The PyTorch
notebook expects PyTorch and torchvision to be available:

```bash
python -m pip install -r ../../requirements.txt
jupyter lab Pytorch_MLP.ipynb
```
