#An implementation of a GraphSAGE graph encoder

import torch
import torch.nn as nn
import torch.nn.functional as F


def create_adjacency_matrix(edge_index, num_nodes):
    src = edge_index[0]
    dst = edge_index[1]

    degree = torch.bincount(dst, minlength=num_nodes).float()
    degree = degree.clamp(min=1)
    values = 1.0 / degree[dst]

    indices = torch.stack([dst, src], dim=0)
    adjacency = torch.sparse_coo_tensor(indices, values, (num_nodes, num_nodes), check_invariants=True)
    return adjacency.coalesce()


class GraphSAGELayer(nn.Module):
    def __init__(self, input_features, output_features):
        super().__init__()
        self.linear = nn.Linear(input_features * 2, output_features)
        self.norm = nn.LayerNorm(output_features)
    def forward(self, node_features, adjacency):
        neighbor_mean = torch.sparse.mm(adjacency, node_features)
        combined = torch.cat([node_features, neighbor_mean], dim=1)
        updated = self.linear(combined)
        updated = self.norm(updated)
        return F.relu(updated)

class GraphSAGEGraphEncoder(nn.Module):
    def __init__(self, input_features = 7, hidden_features = 128, num_layers = 3):
        super().__init__()
        layers = []
        current_features = input_features
        for _ in range(num_layers):
            layers.append(GraphSAGELayer(current_features, hidden_features))
            current_features = hidden_features
        self.layers = nn.ModuleList(layers)
    def forward(self, node_features, adjacency):
        current_features = node_features
        for layer in self.layers:
            current_features = layer(current_features, adjacency)
        return current_features


