import torch
import torch.nn as nn


class ThreeBodyNet(nn.Module):

    def __init__(
        self,
        input_size=14,
        hidden_sizes=(64, 64, 32),
        num_classes=4
    ):
        super().__init__()

        layers = []
        previous_size = input_size

        for hidden_size in hidden_sizes:

            layers.append(
                nn.Linear(previous_size, hidden_size)
            )

            layers.append(nn.ReLU())

            previous_size = hidden_size

        layers.append(
            nn.Linear(previous_size, num_classes)
        )

        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x)