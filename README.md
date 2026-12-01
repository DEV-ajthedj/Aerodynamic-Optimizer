# Aerodynamic-Optimizer

This repository hosts models that serve as a comparison of reinforcement and generative deep learning in the context of optimizing the aerodynamics of consumer sedans. Both implementations of learning paradigms are kept as consistent as possible in all equivalent parameters, such as neurons per layer, epochs, and train/val/test splits.

## Directory Tree

The following tree shows folders and files that are tracked by git as well as items that are ignored by the .gitignore file.

```text
git     ROOT/
I       ├── .git/                           <═══ internal git folder
I       ├── .venv/                          <═══ python virtual environment
I       ├── dataset/
I       │   ├── cfd
I       │   │   └── F_D_WM_WW_1/
I       │   │       ├── F_D_WM_WW_0001.vtk
I       │   │       ├── ...
I       │   │       └── F_D_WM_WW_0504.vtk
I       │   └── meshes
I       │       ├── E_S_WW_WM/              <═╗
I       │       ├── E_S_WWC_WM/             <═╣
I       │       ├── F_D_WM_WW/              <═╣
I       │       ├── F_S_WWC_WM/             <═╬═ each folder has corresponding STL meshes inside
I       │       ├── F_S_WWS_WM/             <═╣
I       │       ├── N_S_WW_WM/              <═╣
I       │       ├── N_S_WWC_WM/             <═╣
I       │       └── N_S_WWS_WM/             <═╝
t       ├── models/
t       │   ├── dl/
t       │   └── rl/
t       ├── .gitignore
t       ├── README.md
t       └── requirements.txt
```

The git column specifies whether or not the file/folder is tracked or not, with `I` representing ignored and `t` representing tracked. Some empty directories may not be present in the GitHub repository.