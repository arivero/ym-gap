PYTHON ?= python3

.PHONY: check wilson gpu
check:
	$(PYTHON) controls/spectrum.py
	$(PYTHON) controls/heat_bath.py
	$(PYTHON) budget.py --check

wilson:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/wilson.py

gpu:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/wilson.py --gpu --side 8
