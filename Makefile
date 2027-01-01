PYTHON ?= python3

.PHONY: check wilson gpu piongap two-norm charge-pdfs baryon-charge gluon-threshold boosted-stress lepton-frame gauge-probe iron-nickel
check:
	$(PYTHON) controls/spectrum.py
	$(PYTHON) controls/pion_frame.py
	$(PYTHON) controls/maxwell.py
	$(PYTHON) controls/heat_bath.py
	$(PYTHON) controls/seam_flow.py
	$(PYTHON) controls/directional.py
	$(PYTHON) controls/loss_averages.py
	$(PYTHON) controls/window_loss.py
	$(PYTHON) controls/spatial_stress.py
	$(PYTHON) controls/conditional_screening.py
	$(PYTHON) controls/corridor_signs.py
	$(PYTHON) controls/tube_rate.py
	$(PYTHON) controls/box_transmission.py
	$(PYTHON) controls/box_purity.py
	$(PYTHON) controls/adaptive_purity.py
	$(PYTHON) controls/cube_pressure.py
	$(PYTHON) controls/composite_charge.py
	$(PYTHON) controls/fourth_color.py
	$(PYTHON) controls/twisted_purity.py
	$(PYTHON) controls/box_thermal.py
	$(PYTHON) controls/tangent_range.py
	$(PYTHON) controls/seam_response.py
	$(PYTHON) controls/parallel_loss.py
	$(PYTHON) controls/pullback.py
	$(PYTHON) controls/staples.py
	$(PYTHON) controls/staple_gram.py
	$(PYTHON) controls/staple_paths.py
	$(PYTHON) controls/block_rate.py
	$(PYTHON) controls/infrared.py
	$(PYTHON) controls/pion_displacement.py
	$(PYTHON) controls/transverse_displacement.py
	$(PYTHON) controls/axial_loss.py
	$(PYTHON) controls/slices.py
	$(PYTHON) controls/far_information.py
	$(PYTHON) controls/interior.py
	$(PYTHON) controls/trace_pair.py
	$(PYTHON) budget.py --check

wilson:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/cells.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/magnetic.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/wilson.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/temporal_links.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/temporal_spin.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/temporal_lines.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/spin_screening.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/spatial_spectrum.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/magnetic_weight.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/electric_weight.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/shear_weight.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/log_clock.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/response_aliases.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/projected_loss.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/strip_affinity.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/zero_mode_stiffness.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/line_lifetime_table.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/slice_flow_table.py

gpu:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/wilson.py --gpu --side 8
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/magnetic.py --gpu --largest 96
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/line_lifetime.py --check
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/slice_flow.py --check

two-norm:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) controls/two_norm.py

baryon-charge:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/baryon_charge.py

gluon-threshold: boosted-stress
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/gluon_threshold.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/gluon_trigger.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/framed_gluons.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/light_spinor.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/wilson_spinor.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/gap_response.py
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/gluon_cause.py
	$(PYTHON) -B controls/oriented_transport.py
	$(PYTHON) -B controls/flux_splitting.py
	$(PYTHON) -B controls/crossed_threshold.py
	$(PYTHON) -B controls/odd_edge.py

boosted-stress:
	$(PYTHON) -B controls/boosted_stress.py
	$(PYTHON) -B controls/stress_pair.py
	$(PYTHON) -B controls/ward_windows.py
	$(PYTHON) -B controls/current_support.py
	$(PYTHON) -B controls/null_virial.py

lepton-frame:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/lepton_frame.py

gauge-probe:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/gauge_probe.py

iron-nickel:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) -B controls/iron_nickel.py

charge-pdfs:
	$(PYTHON) controls/render_charge_note.py rank-event
	$(PYTHON) controls/render_charge_note.py auxiliary-lines double-window
	$(PYTHON) controls/render_charge_note.py paired-release
	$(PYTHON) controls/render_charge_note.py scale-lines scale-opening
	$(PYTHON) controls/render_charge_note.py frozen-ratio weighted-bounded
	$(PYTHON) controls/render_charge_note.py spectral-atom spectral-rows shift-width
	$(PYTHON) controls/render_charge_note.py dipole-force static-clouds
	$(PYTHON) controls/render_charge_note.py optimal-shift
	$(PYTHON) controls/render_charge_note.py scale-scalar scale-exceptional
	$(PYTHON) controls/render_charge_note.py phase-exchange
	$(PYTHON) controls/render_charge_note.py dressed-bridge sparse-stress
	$(PYTHON) controls/render_charge_note.py stress-cap
	$(PYTHON) controls/render_charge_note.py scale-shoot orthogonal-product
	$(PYTHON) controls/render_charge_note.py frame-pressure angular-time angular-coulomb
	$(PYTHON) controls/render_charge_note.py angular-exchange old-action
	$(PYTHON) controls/render_charge_note.py clover-transfer
	$(PYTHON) controls/render_charge_note.py orthogonal-transfer orthogonal-power
	$(PYTHON) controls/render_charge_note.py stress-ray
	$(PYTHON) controls/render_charge_note.py stress-ladder
	$(PYTHON) controls/render_charge_note.py bounded-force
	$(PYTHON) controls/render_charge_note.py wall-force joint-curvature projected-curvature
	$(PYTHON) controls/render_charge_note.py wilson-step rank-onset soft-glue wilson-transition
	$(PYTHON) controls/render_charge_note.py four-to-three seven-sphere seven-order seven-freeze seven-determinant seven-bridge
	$(PYTHON) controls/render_charge_note.py doubling-force doubling-intervals doubling-ratio doubling-local
	$(PYTHON) controls/render_charge_note.py rank-guide rank-calibration group-induction bracket-induction exceptional-steps orbit-overlap
	$(PYTHON) controls/render_charge_note.py triality-bridge triality-response triality-marks
	$(PYTHON) controls/render_charge_note.py sphere-force sphere-windows sphere-levels sphere-pairs
	$(PYTHON) controls/render_charge_note.py sphere-overlap sphere-rank sphere-conditioning
	$(PYTHON) controls/render_charge_note.py hopf-gluons rank-holonomy rank-spectrum
	$(PYTHON) controls/render_charge_note.py slab-width ward-edge exchange-gap induced-odd-mass electric-ward wilson-partner hadronic-test
	$(PYTHON) controls/render_charge_note.py composite-charge fourth-color baryon-charge
	$(PYTHON) controls/render_charge_note.py gluon-threshold gluon-trigger framed-gluons gap-response lepton-frame light-spinor gluon-cause gauge-probe low-energy-extension
	$(PYTHON) controls/render_charge_note.py oriented-transport flux-splitting crossed-threshold odd-edge boosted-stress stress-pair ward-windows current-support null-virial

PIONGAP ?= ../piongap
piongap:
	$(PYTHON) controls/piongap.py "$(PIONGAP)"

# Notes whose PDF comes straight from the Markdown source
READING = antipodal-layers axial-curvature box-purity center-reconstruction charged-threshold flat-wilson higgs-loop hotter-box isolated-pole local-detector mixed-twists neutral-bridge neutral-flux reflected-flux spin-accumulation stopped-purity stress-preparation thresholds twist-shape
.PHONY: reading-pdfs
reading-pdfs: $(READING:%=notes/%.pdf)
# Preserve GitHub anchors beginning with section numbers in the two box papers.
notes/box-purity.pdf notes/stopped-purity.pdf: MARKDOWN_EXTENSIONS = +gfm_auto_identifiers
$(READING:%=notes/%.pdf): notes/%.pdf: notes/%.md
	cd notes && pandoc $*.md --from=markdown$(MARKDOWN_EXTENSIONS) --shift-heading-level-by=-1 --pdf-engine=xelatex -V documentclass=article -V papersize=a4 -V fontsize=11pt -V geometry:margin=23mm -V colorlinks=true -V linkcolor=NavyBlue -V urlcolor=NavyBlue -o $*.pdf
