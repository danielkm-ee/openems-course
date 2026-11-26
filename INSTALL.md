# Installing openEMS (written by danielkm-ee)
Linux users build from source, this project is running openEMS v0.37.0 release candidate built on Nov 25th 2026.

## Installation paths
| component | path |
|:--- |:--- |
| openEMS binaries | ~/.local/opt/openEMS/bin  |
| openEMS-Project  | ~/.local/src/             |
| openEMS venv     | ~/.local/opt/openEMS/venv |

# Installing Dependancies
These are for rpm-based systems (Fedora, RedHat, Rocky). Look up equivalent
packages for your system.

```bash
# minimum
sudo dnf install gcc gcc-c++ cmake git \
                 boost-devel tinyxml-devel hdf5-devel zlib-devel
# AppCSXCAD viewer (recommended)
sudo dnf install vtk-devel vtk-qt
# Python tooling and ParaView
sudo dnf install python3-pip python3-devel paraview
# for vim navigation (Step 5)
sudo dnf install ctags
```

# Clone and Build openEMS-Project
The openEMS-Project repo acts as a meta-package and keeps it's main branch buildable, though
it's a rolling developent branch. You may switch to a tagged release if you require a stable
openEMS environment.

```bash
mkdir -p ~/.local/src && cd $_
git clone --recursive https://github.com/thliebig/openEMS-Project.git
cd openEMS-Project
./update_openEMS.sh ~/.local/opt/openEMS --python --njobs=8
```
# Activate the openEMS python environment
This project uses python scripts to run openEMS, which requires the python environment
is active. You can run the environment activation script `env.sh`.
```bash
source env.sh
```

You may alternatively add the following to `.bashrc`
```bash
export PATH="$HOME/opt/openEMS/bin:$PATH"
alias opems="source '$HOME/.local/opt/openEMS/venv/bin/activate' && export OMP_NUM_THREADS=1"
```
run `opems` to activate the python environment.

# Installing project dependencies
After activate the python environment, install the following packages for this project.
```bash
pip install scikit-rf ipython
```

# Check the install
```bash
python -c "import CSXCAD, openEMS; print(openEMS.__version__, CSXCAD.__version__)"
openEMS --help | head -3
AppCSXCAD &          # should open an empty 3D window
```
First line should appear with your version of openEMS
```
0.37.0rc3.post1.dev16+g5b1ecb124 0.7.0rc3.post1.dev1+gbd2c13339
```

Also run one of the openEMS Tutorial scripts:
```bash
cd ~/src/openEMS-Project/openEMS/python/Tutorials
python Rect_Waveguide.py
```
If it runs sucessfully you are ready to go.

# (optional) Set up vim to read the API
```bash
cd ~/src/openEMS-Project
ctags -R --languages=Python --langmap=Python:+.pyx \
      CSXCAD/python openEMS/python
```

Add to `~/.vimrc`
```
" jump into the openEMS/CSXCAD source with Ctrl-] on any API name
set tags+=~/src/openEMS-Project/tags
" run the current project's Makefile target from vim (see 1.2)
set makeprg=make\ -s
nnoremap <leader>s :make sim<CR>
nnoremap <leader>v :!make view<CR>
```
Place the cursor on `ContinuousStructure` in any of the Tutorial scripts and press `Ctrl+]`. Vim will pull up the source code. Use `Ctrl+t` to jump back to the script.
