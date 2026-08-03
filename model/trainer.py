"""
Patch.ai — PatchGNN Training Loop
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional
import torch
import torch.nn as nn
import torch.optim as optim

from model.gnn import PatchGNN
from graph.graph_builder import IncidentGraph


@dataclass
class TrainConfig:
    epochs: int = 50
    learning_rate: float = 0.001


@dataclass
class TrainMetric:
    epoch: int
    loss: float
    pos_dist: float
    neg_dist: float


class Trainer:
    def __init__(self, model: PatchGNN, config: TrainConfig):
        self.model = model
        self.config = config
        self.optimizer = optim.Adam(model.parameters(), lr=config.learning_rate)

    def train(
        self,
        features: torch.Tensor,
        graph: IncidentGraph,
        node_order: List[str]
    ) -> List[TrainMetric]:
        metrics: List[TrainMetric] = []
        neighbor_indices = PatchGNN.build_neighbor_indices(node_order, graph)

        self.model.train()
        for epoch in range(1, self.config.epochs + 1):
            self.optimizer.zero_grad()
            embeddings = self.model(features, neighbor_indices)

            # Contrastive loss
            pos_loss = torch.mean(torch.norm(embeddings[:-1] - embeddings[1:], dim=-1))
            flipped = torch.flip(embeddings, dims=[0])[:-1]
            neg_loss = torch.mean(torch.relu(1.0 - torch.norm(embeddings[:-1] - flipped, dim=-1)))
            loss = pos_loss + neg_loss

            loss.backward()
            self.optimizer.step()

            metrics.append(TrainMetric(
                epoch=epoch,
                loss=loss.item(),
                pos_dist=pos_loss.item(),
                neg_dist=neg_loss.item()
            ))

        return metrics

    def save_checkpoint(self, checkpoint_path: Path):
        checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(self.model.state_dict(), checkpoint_path)
