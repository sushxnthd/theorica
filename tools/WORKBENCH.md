# THEORICA / Choose the next experiment

Compare two candidate laws on your observations. Find the unmeasured point where their predictions disagree most.

[Launch the tool](https://sushxnthd.github.io/kernellum/tools/theorica/) or open `tools/workbench.html` in a modern browser offline. No package installation, network request or account is needed for the calculations.

Least squares fits use centered, scaled x values. Leave-one-out error refits on every training fold. The proposed x maximizes the absolute prediction gap among the unmeasured candidates you provide.

Large gaps may reflect extrapolation. Check feasibility and safety independently. These calculations compare two hypotheses and cannot establish a scientific law.

Use the example first. Edit the inputs and run again. Export JSON and reopen the report to recompute it locally. The import reads inputs only. Generated reports are unsigned and contain the inputs.

Run `node --test tools/workbench.test.cjs` with Node 22 or later.
