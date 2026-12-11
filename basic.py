
import torch

print("Version:", torch.__version__)
print("Is GPU available:", torch.cuda.is_available())

a = torch.tensor([[1, 2], [2, 5]], device="cuda")
print("device:", a.device)