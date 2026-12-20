# Simullus (`simullus`)

**The On-Premises Calibration & Reliability Layer Between Engineering Simulation and Physical Hardware.**

`simullus` is the official Python namespace package maintained by **Simullus, Inc.** (Delaware C-Corp · San Francisco, CA).

## Overview

Simullus helps thermal, 2.5D/3D-IC packaging, and cooling engineering teams:

1. **Calibrate exported CAE / CFD fields** (Ansys Icepak / Fluent, Siemens Flotherm, OpenFOAM, HotSpot) against **4–16 sparse lab bench sensors** (thermocouples & pressure-drop logs) in the narrow `55°C–85°C` operating band.
2. **Screen thousands of parametric DoE & tolerance sweeps locally** on a single workstation GPU with zero cloud data upload.
3. **Gate out-of-distribution (OOD) geometries & negative cross-revision transfer**, automatically routing unfamiliar candidates back to full CFD sign-off and generating zero-code HTML/CSV diagnostic reports.

## Air-Gapped Enterprise Pilot Distribution

Full C++/CUDA/PyTorch calibration kernels (`SimullusTherm`, bounded active residual calibrator, Dual OOD/Transfer Gate, and HTML/CSV CAE diagnostic generator) are distributed as **code-signed, air-gapped offline wheels & containers** for private customer evaluations.

- **Website**: [https://www.simullus.com](https://www.simullus.com)
- **Audited Benchmark Suite**: [https://simullus.dev/en/](https://simullus.dev/en/)
- **Request On-Premises Evaluation Wheel**: `jerry@simullus.com`

---
© 2026 Simullus, Inc. All rights reserved.
