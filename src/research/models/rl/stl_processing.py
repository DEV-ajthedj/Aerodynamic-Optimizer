import numpy as np
import torch
import trimesh


def import_stl(file_path):
    mesh = trimesh.load_mesh(file_path, process = True)

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError("The loaded mesh is not a valid Trimesh object.")

    vertices = np.asarray(mesh.vertices, dtype=np.float32)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    normals = np.asarray(mesh.vertex_normals, dtype=np.float32)
    
    vertex_area = np.zeros(len(vertices), dtype=np.float32)
    face_areas = mesh.area_faces.astype(np.float32)
    np.add.at(vertex_area, faces.reshape(-1), np.repeat(face_areas / 3, 3))

    edges = np.asarray(mesh.edges_unique, dtype=np.int64)

    src = np.concatenate([edges[:, 0], edges[:, 1]])
    dst = np.concatenate([edges[:, 1], edges[:, 0]])
    edge_index = np.stack([src, dst])

    edge_vectors = vertices[dst] - vertices[src]
    edge_lengths = np.linalg.norm(edge_vectors, axis=1, keepdims=True)
    edge_attr = np.concatenate([edge_vectors, edge_lengths], axis=1).astype(np.float32)

    x = np.concatenate([vertices, normals, vertex_area[:, None]], axis=1)

    graph = {
        "x": torch.tensor(x, dtype=torch.float32),
        "pos": torch.tensor(vertices, dtype=torch.float32),
        "edge_index": torch.tensor(edge_index, dtype=torch.long),
        "edge_attr": torch.tensor(edge_attr, dtype=torch.float32),
        "faces": torch.tensor(faces, dtype=torch.long)
    }

    return graph, mesh

