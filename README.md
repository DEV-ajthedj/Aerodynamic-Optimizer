# Aerodynamic-Optimizer

This repository hosts models that serve as a comparison of reinforcement and generative deep learning in the context of optimizing the aerodynamics of consumer sedans. Both implementations of learning paradigms are kept as consistent as possible in all equivalent parameters, such as neurons per layer, epochs, and train/val/test splits.

## Directory Tree

> [!WARNING]
> This tree may not be updated as frequently as code is committed!!

The following tree shows folders and files that are tracked by git as well as items that are ignored by the .gitignore file.

```diff
git     ROOT/
-       ├── .git/                   <═══ internal git folder
-       ├── .venv/                  <═══ python virtual environment
-       ├── dataset/
-       │   ├── cfd
-       │   │   └── F_D_WM_WW_1/
-       │   │       ├── F_D_WM_WW_0001.vtk
-       │   │       ├── ...
-       │   │       └── F_D_WM_WW_0504.vtk
-       │   └── meshes
-       │       ├── E_S_WW_WM/      <═╗
-       │       ├── E_S_WWC_WM/     <═╣
-       │       ├── F_D_WM_WW/      <═╣
-       │       ├── F_S_WWC_WM/     <═╬═ each folder has corresponding STL meshes inside
-       │       ├── F_S_WWS_WM/     <═╣
-       │       ├── N_S_WW_WM/      <═╣
-       │       ├── N_S_WWC_WM/     <═╣
-       │       └── N_S_WWS_WM/     <═╝
+       ├── models/
!       │   ├── dl/
+       │   └── rl/
+       │   ├── __pycache__/
+       │   │   └── stl_processing.cpython-314.pyc
+       │   ├── graph_encoders/
+       │   │   ├── GINE.py
+       │   │   ├── GraphSAGE.py
+       │   │   └── modified_GINE.py
+       │   ├── model.py
+       │   └── stl_processing.py
+       ├── .gitignore
+       ├── README.md
+       └── requirements.txt
```

The git column specifies whether or not the file/folder is tracked or not, with `-` representing ignored and `+` representing tracked. Also, the ignored items are shown in red and the tracked items are shown in green. Some empty directories may not be present in the GitHub repository. These empty directories are shown in orange and are represented with a `!`.
