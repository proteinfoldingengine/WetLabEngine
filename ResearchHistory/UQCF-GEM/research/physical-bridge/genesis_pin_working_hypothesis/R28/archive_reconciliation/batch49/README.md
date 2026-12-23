# What survives while either event is possible?

[Independent review](GROK_REVIEW.md) · [Five additional regenerated displays](inspectors.md) · [Decisions by source](review-status.json) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7979430026)

**Historical recovery 49.** A device may be required to leave either of two possible next operations available. In the model below, each operation on its own destroys a particular distinction. Keeping both options open can nevertheless force the device to preserve that distinction before the choice.

[Grouped challenge](challenge.md) · [Seven original texts](sources.json) · [Four duplicate locations](aliases.json) · [Initial decisions](status.json)

## A distinction neither event can read

Take a superposition of 00 and 11, with either a plus or a minus sign. Reading either bit erases the relative sign. A device that erased it *before* the choice could still spoil other inputs. Requiring accurate output states for **every input**, whichever bit is read, constrains that device. The [new proof](bound.md) gives the exact attainable loss even if the event probabilities can change. At an allowed trace distance of 0.05 on each complete operation, someone given the prepared output before either operation could still guess the sign at least 81% of the time with equal priors and an optimal readout. At about 0.146447, erasing the sign altogether first becomes possible.

Run `python -B bound.py` with NumPy. [The controls](bound.json) include 1,000 channels with leakage and 864 tests of the attaining construction. The [code](bound.py) tests the lower bound directly on eight inputs per random channel. The proof establishes universality.

## How the historical questions changed

1. [From predicting averages to reading a single copy](prior.md). The first five reports separate the dimension of a linear predictor, physical implementation, and what one can actually read in one trial. The new calculation reconstructs 96 closure cases, 112 dimension comparisons and 320 conditional comparisons. The predicted average and the single-copy record are different objectives.
2. [Which output has to survive?](history49.md) The last two reports distinguish keeping one event available, keeping either available and comparing only after both have finished. Their original example uses 00 and 10, **adjacent** labels. Here the second event can still see the phase. All of its probabilities can stay unchanged as two perfectly distinguishable quantum outputs become identical. The new bound above uses **opposite** labels.
3. [Batch 48](../batch48/README.md) showed how the information available to a later reader can depend on which device had to work across several comparisons. This packet changes the comparison to preserving two full operations. It does not identify the two models or derive why either operation occurs.

The archive has seven distinct texts at eleven locations. The v15.23 reference already had a path match and adds no credit. The original exact retention claim belongs to v15.22. The approximate bound belongs to this recovery.
