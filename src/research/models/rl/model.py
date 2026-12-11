import torch
from research.models.rl.stl_processing import import_stl
from research.models.rl.graph_encoders.GraphSAGE import GraphSAGEGraphEncoder, create_adjacency_matrix


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
MESH_FOLDER_PATH = "~/Documents/research/src/research/dataset/meshes/"


graph, mesh = import_stl(MESH_FOLDER_PATH + "F_D_WM_WW/F_D_WM_WW_0001.stl")
x = graph["x"].to(device)
edge_index = graph["edge_index"].to(device)

adjacency = create_adjacency_matrix(edge_index = edge_index, num_nodes = x.shape[0]).to(device)

encoder = GraphSAGEGraphEncoder(input_features = x.shape[1], hidden_features = 128, num_layers = 3).to(device)
vertex_embeddings = encoder(x, adjacency)

print("Input shape: ", x.shape)
print("Output shape: ", vertex_embeddings.shape)