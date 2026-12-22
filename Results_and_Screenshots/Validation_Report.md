# Recorded validation

The original Colab run reported 9 of 9 checks passing. These results refer to the original executed notebook, not a fresh execution of the reconstructed local notebook.

| Check | Expected | Recorded result | Status |
|---|---|---|---|
| One-qubit gates and mapping | H then matching measurement | H on qubit 0, measurement to bit 0 | Pass |
| Four-qubit gates and mapping | Four H gates and matching measurements | Each qubit measured to its matching bit | Pass |
| One-bit simulation | 64 valid shots | 26 zeros, 38 ones | Pass |
| Four-bit simulation | 64 valid shots | Counts summed to 64 | Pass |
| Binary conversion | Integers 0–15 | All 16 conversions correct | Pass |
| Statistical calculations | Count, mean and chi-square agree | 1,024, 7.4346, 12.2500 | Pass |
| Chart generation | 16 bars with correct heights | 16 bars | Pass |
| Dashboard bit function | Text and chart output | Both present | Pass |
| Dashboard number function | Text and chart output | Both present | Pass |

An earlier test encountered a missing Matplotlib pyplot import. Adding the import and rerunning the checks resolved it.

The recorded four-bit frequencies are in Four_Bit_Counts.csv. Each of the 16 outcomes has an expected count of 64 in 1,024 ideal shots. The chi-square test uses 15 degrees of freedom. Its p-value of 0.6600 does not establish physical randomness.

The simulator runs on a classical computer. No physical quantum hardware was used.
