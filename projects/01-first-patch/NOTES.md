# Patch Antenna Excercise Notes
Exercies:
1.  Move feed_x to −3 and −10 mm. Track Re{Zin} at resonance and the S11 depth. What position gives exactly 50 Ω?
2.  Change L by ±2 mm. Does the resonance move as the TL model predicts?
3.  Set sub_cells=8 and change /20 to /40 in the mesh resolution. Does the resonance move? This is your first convergence check (2.5).
4.  Plot port_ut_1 vs. time from runs/baseline/. Find the ringing after the pulse: that is the resonance's stored energy (1.7 uses it).
5.  Grow sub_size to 120 mm and watch the front-to-back ratio.

## Exercise 1 response
I looked into this after performing the excercise, but I learned that the port attached to a patch antenna should *not* be placed at the center of the antenna, this is because a port attached to the center of the antenna sees a short circuit (capacitor) at high frequency.


