"""Small, dependency-light introduction to PyTorch tensors and autograd."""

import torch


def main() -> None:
    # Tensors are PyTorch arrays. A device can be CPU or CUDA.
    x = torch.tensor([[1.0], [2.0], [3.0]], requires_grad=True)
    w = torch.tensor([[2.0]], requires_grad=True)
    b = torch.tensor([1.0], requires_grad=True)

    y_pred = x @ w + b
    y_true = torch.tensor([[5.0], [7.0], [9.0]])

    loss = torch.mean((y_pred - y_true) ** 2)
    loss.backward()

    print("Prediction:", y_pred.detach().flatten().tolist())
    print("MSE loss:", loss.item())
    print("Gradient dL/dw:", w.grad.item())
    print("Gradient dL/db:", b.grad.item())

    model = torch.nn.Sequential(
        torch.nn.Linear(784, 256),
        torch.nn.ReLU(),
        torch.nn.Linear(256, 10),
    )
    print("Example MLP:", model)


if __name__ == "__main__":
    main()
