PY ?= python

view:
	$(PY) sim.py --view

sim:
	$(PY) sim.py --no-show

post:
	$(PY) sim.py --post-only --no-show

clean:
	rm -rf runs/

.PHONY: view sim post clean
