# RC Step Response

A 5 V step into a 1 kΩ resistor and 1 µF capacitor. Compare the closed-form transient with a runnable LTspice netlist.

![RC step response plot](rc_curve.svg)

The time constant is **1 ms**. With an initially discharged capacitor, Vout(t) = 5(1 − exp(−t/RC)).

| Time | Python model | LTspice transient |
| --- | ---: | ---: |
| 1 ms | 3.1606 V | 3.1606 V |
| 5 ms | 4.9663 V | 4.9663 V |

Run `python rc_step.py` to regenerate the CSV and plot. In LTspice, open and run `RC-Step.cir` and plot `V(out)`. The netlist uses a finite 1 ns source rise time. Double R to 2 kΩ and predict how long reaching 63.2% of the final voltage will take before running again.
