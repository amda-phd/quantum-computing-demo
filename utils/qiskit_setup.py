"""
Shared Qiskit setup for IBM Quantum notebooks.

Usage in any notebook:

    from qiskit_setup import setup
    sampler, prepare = setup(use_simulator=True)

    # Then run circuits the same way regardless of backend:
    job = sampler.run([prepare(my_circuit)], shots=1000)

`prepare(circuit)` handles transpilation transparently:
  - Simulator: returns the circuit unchanged (no transpilation needed).
  - Real QPU:  transpiles the circuit to the backend's native ISA.

Credentials are read from a .env file in the project root:
    IBM_QUANTUM_TOKEN=your-api-token-here
    IBM_QUANTUM_CHANNEL=ibm_quantum_platform   # or ibm_cloud
    IBM_QUANTUM_INSTANCE=                      # optional; leave blank for default
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the project root (two levels up from utils/)
load_dotenv(Path(__file__).parent.parent / ".env")


def setup(use_simulator: bool = True, min_qubits: int = 1):
    """
    Initialise a Qiskit sampler and circuit-preparation function.

    Args:
        use_simulator: If True, use the local StatevectorSampler (no
            credentials required). If False, connect to the least-busy
            real IBM QPU that has at least `min_qubits` qubits.
        min_qubits: Minimum number of qubits required on the real QPU.
            Ignored when use_simulator=True.

    Returns:
        sampler: A Qiskit SamplerV2-compatible object ready to run jobs.
        prepare: A callable that takes a QuantumCircuit and returns a
            circuit ready for execution (transpiled for real QPU,
            unchanged for simulator).
    """
    if use_simulator:
        from qiskit.primitives import StatevectorSampler

        sampler = StatevectorSampler()
        prepare = lambda qc: qc

        print("Backend   : StatevectorSampler (local, noiseless)")
        print("Max qubits: unlimited")

    else:
        from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
        from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

        token    = os.getenv("IBM_QUANTUM_TOKEN", "").strip()
        channel  = os.getenv("IBM_QUANTUM_CHANNEL", "ibm_quantum_platform")
        instance = os.getenv("IBM_QUANTUM_INSTANCE", "").strip()

        if not token or token == "your-api-token-here":
            raise ValueError(
                "IBM_QUANTUM_TOKEN is not set. "
                "Copy .env.example → .env and fill in your credentials."
            )

        service_kwargs = dict(channel=channel, token=token)
        if instance:
            service_kwargs["instance"] = instance

        service = QiskitRuntimeService(**service_kwargs)
        backend = service.least_busy(
            simulator=False, operational=True, min_num_qubits=min_qubits
        )
        pm = generate_preset_pass_manager(backend=backend, optimization_level=1)

        sampler = Sampler(mode=backend)
        prepare = pm.run

        print(f"Backend   : {backend.name}")
        print(f"Qubits    : {backend.num_qubits}")

    return sampler, prepare
