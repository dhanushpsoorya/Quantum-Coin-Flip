"""Beginner quantum coin flip and four-bit generator using ideal Aer simulation.

Run `python Quantum_Random_Generator.py` after installing qiskit, qiskit-aer,
numpy, matplotlib and scipy in your environment. Use --help for options.
The simulator samples using a classical pseudorandom generator. It is not a
physical quantum random source or a cryptographic random number generator.
"""

import argparse
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from scipy.stats import chisquare


def make_circuit(width=1):
    """Prepare |0> qubits, apply H, and measure qubit i into classical bit i."""
    if width not in (1, 4):
        raise ValueError('Width must be 1 or 4.')
    circuit = QuantumCircuit(width, width)
    for index in range(width):
        circuit.h(index)
        circuit.measure(index, index)
    return circuit


def simulate(width, shots, seed=None):
    """Return Qiskit counts, with an optional seed for repeatable demonstrations."""
    if not isinstance(shots, int) or shots < 1:
        raise ValueError('Shots must be a positive integer.')
    simulator = AerSimulator()
    circuit = transpile(make_circuit(width), simulator)
    result = simulator.run(circuit, shots=shots, seed_simulator=seed).result()
    counts = dict(result.get_counts())
    if sum(counts.values()) != shots:
        raise RuntimeError('The simulator returned an unexpected number of shots.')
    return counts


def summarize(counts, width):
    """Include unobserved outcomes when calculating distribution statistics."""
    labels = [format(i, f'0{width}b') for i in range(2 ** width)]
    frequencies = np.array([counts.get(label, 0) for label in labels])
    values = np.repeat(np.arange(2 ** width), frequencies)
    expected = np.full(2 ** width, len(values) / 2 ** width)
    statistic, p_value = chisquare(frequencies, expected)
    return labels, frequencies, float(values.mean()), float(values.std()), float(statistic), float(p_value)


def plot_distribution(counts, width, destination):
    """Save a frequency plot with a reference line for equal probabilities."""
    labels = [format(i, f'0{width}b') for i in range(2 ** width)]
    frequencies = [counts.get(label, 0) for label in labels]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(labels, frequencies, color='#2878a5')
    ax.axhline(sum(frequencies) / len(labels), color='#db6945', linestyle='--', label='Expected count')
    ax.set(xlabel='Measured bitstring', ylabel='Count', title=f'{width}-qubit ideal simulation')
    ax.legend()
    fig.tight_layout()
    fig.savefig(destination, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shots', type=int, default=1024)
    parser.add_argument('--seed', type=int, default=None)
    parser.add_argument('--output', type=Path, default=Path('quantum_results'))
    args = parser.parse_args()
    if args.shots < 1:
        parser.error('--shots must be positive')
    args.output.mkdir(parents=True, exist_ok=True)
    for shots in (100, 1000, 10000):
        counts = simulate(1, shots, args.seed)
        print(f'{shots} shots: ' + ', '.join(f'{bit}={counts.get(bit, 0)} ({100 * counts.get(bit, 0) / shots:.2f}%)' for bit in ('0', '1')))
    for width in (1, 4):
        counts = simulate(width, args.shots, args.seed)
        labels, frequencies, mean, std, statistic, p_value = summarize(counts, width)
        print(f'\n{width} qubit(s)')
        for label, count in zip(labels, frequencies):
            print(f'{label} = {int(label, 2):2d}  count={count:5d}  probability={count / args.shots:.4f}')
        print(f'Mean={mean:.4f}  population SD={std:.4f}  chi-square={statistic:.4f}  p={p_value:.4f}')
        plot_distribution(counts, width, args.output / f'{width}_qubit_distribution.png')


if __name__ == '__main__':
    main()
