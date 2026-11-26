# openEMS-course (self study project)
This is a Claude-generated course for openEMS that is meant to cover everything from 
installing and running your first openEMS script, to professional level EM simulation.

The course is a total of 29 modules, estimated to take about 190 hours to complete.
Expect full course materials to be posted by January 2026.

The above text is written by a Human :)
As-is the install guide. I will do my best to keep authorship clear.

# Repository Layout
```
openems-course/
├── README.md            # index of projects, one key plot each
├── INSTALL.md           # openEMS commit + version you built (1.1)
├── env.sh               # source before working (1.1)
├── pyproject.toml       # makes emlib importable: pip install -e .
├── requirements.txt     # pip freeze, updated when the env changes
├── .gitignore
├── emlib/               # reusable helpers, grown over the course
│   ├── __init__.py
│   ├── mesh.py          #   edge-aware mesh helpers (2.1)
│   ├── post.py          #   S-params, Touchstone, plotting (2.6)
│   ├── checks.py        #   automatic sanity checks (2.5)
│   └── materials.py     #   FR-4, Rogers, copper (2.4)
├── fdtd-from-scratch/   # 1.5 and 1.6
├── projects/
│   ├── _template/       # copied for each new project
│   └── 01-first-patch/
│       ├── sim.py       # geometry + run + post, with CLI flags
│       ├── Makefile     # view / sim / post / clean
│       ├── NOTES.md     # lab notebook for this project
│       ├── results/     # COMMITTED: .s1p/.s2p, .csv, .png, run.json
│       └── runs/        # IGNORED: raw solver output (MB to GB)
├── hardware/            # KiCad projects for test boards (4.2)
└── measurements/        # raw VNA files, cal notes, photos (4.1)
```
