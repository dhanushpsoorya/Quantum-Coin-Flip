# Quantum Coin Flip / Random Bit Generator

Project 2 · Beginner · Individual project

This project demonstrates the Hadamard gate, measurement and statistical sampling using Qiskit Aer. It generates one-bit outcomes and four-bit integers from 0 to 15. The simulator runs on a classical computer and does not establish physical quantum randomness.

## Files

- `Quantum_Random_Number_Generator.ipynb` — runnable Colab notebook with explanations, plots, dashboard and checks.
- `Quantum_Random_Generator.py` — standalone command-line implementation.
- `Create_Project_Presentation.ps1` — creates the exported 12-section `Project_Presentation.pptx` beside the script.
- `Results_and_Screenshots/` — recorded results and charts, with provenance.
- `References_and_Acknowledgement.md` — references and AI assistance disclosure.

## Run the notebook

Open the notebook in Google Colab and run the cells in order. The first code cell installs free Python packages into the current runtime and needs internet access. After the dashboard cell runs, select a shot count and use either generation button. Widgets require an active runtime. Results vary between runs.

The local notebook is a runnable reconstruction of the executed Colab work. The original execution and its outputs are available in the [Colab notebook](https://colab.research.google.com/drive/1ypSln2OSUJM1rFkki7zYytTCrM8DVVuh). The reconstruction has not been rerun end to end in Colab. The recorded results below refer to the original execution.

## Run the Python script

In a Python environment with Qiskit, Qiskit Aer, NumPy, Matplotlib and SciPy installed, run

    python Quantum_Random_Generator.py --shots 1024

Use `--help` for options. An optional `--seed 42` makes simulator sampling repeatable in the same software environment. Plots are saved in `quantum_results` by default. No hardware credentials are needed.

## Recorded Colab results

| Shots | 0 | 1 | 0 percentage | 1 percentage |
|---:|---:|---:|---:|---:|
| 100 | 48 | 52 | 48.00% | 52.00% |
| 1,000 | 513 | 487 | 51.30% | 48.70% |
| 10,000 | 5,055 | 4,945 | 50.55% | 49.45% |

The 1,024-shot four-bit run had mean 7.4346, population standard deviation 4.6309, chi-square 12.2500 and p = 0.6600. The original validation reported 9 of 9 checks passing.

## Concepts

The Hadamard gate maps |0⟩ to (|0⟩ + |1⟩)/√2. Squared amplitudes give equal measurement probabilities. Four such qubits have 16 equally likely outcomes in the ideal model. Qiskit displays classical bit 0 at the right of a bitstring. Python's `int(bitstring, 2)` converts that string to a decimal integer.

The chi-square test compares observed frequencies to equal expected counts. Its p-value assumes independent samples and sufficiently large expected counts. A high p-value does not prove randomness. Real devices introduce gate and measurement errors. This project makes no cryptographic security claim.

## Presentation preparation

The workspace could not write the binary PowerPoint directly. To materialize the already exported deck, open PowerShell in this folder and run

    .\Create_Project_Presentation.ps1

The script refuses to overwrite an existing presentation. It requires no additional packages. Review the resulting PowerPoint before submission.

Explain the circuit, why probabilities are 50/50, why counts vary, how bitstrings map to integers, and why simulation differs from hardware. The chart images in the results folder are reconstructed from recorded counts. They are labeled accordingly.

## Evidence limitation

The browser blocked direct export of the actual plot image. The SVG files are reconstructed diagrams and charts. The original Colab notebook contains the actual rendered outputs. Actual simulation screenshots still need to be captured from that notebook if required for submission.

## Desktop package
Project_Presentation.pptx has been generated in this folder. The PowerShell generator is retained for reproducibility.

