# Qwen Efficient Inference

**Quantize the Target, Quantize the Drafter: Efficient Inference with Qwen3.5-4B**

[![Paper](https://img.shields.io/badge/arXiv-2607.04244-b31b1b.svg)](https://arxiv.org/abs/2607.04244)
![Status](https://img.shields.io/badge/status-scaffolding-yellow)

> **Status: scaffolding only.** No functionality implemented yet. See
> `/home/team/shared/implementation_plan.md` for the full implementation plan.

## Overview

End-to-end efficient inference for Qwen3.5-4B targeting a 6.978x speedup on A10G
via: AWQ INT4 target with Quantization-Aware Distillation (QAD) quality recovery,
a GPTQ INT4 DFlash block-diffusion drafter (~537M params, 16-token draft blocks),
sliding window attention, and speculative decoding.

*Placeholder — documentation will be filled in as phases are implemented.*

## Getting Started

*Placeholder — installation and usage instructions will be added.*

## Project Layout

```
qwen-efficient-inference/
├── configs/       # YAML hyperparameter configs per phase
├── src/models/    # target loader, DFlash drafter, projection, quantizer
├── src/quantization/  # AWQ loader, QAD trainer, GPTQ, repack
├── src/drafter/   # data generation, training, loss
├── src/inference/ # SWA attention, speculative decoding, pipeline
├── src/data/      # dataset, packing, calibration
├── src/evaluation/# benchmarks, latency, metrics
├── scripts/       # phase entry point scripts (01..06)
├── tests/         # unit tests
├── examples/      # usage examples
└── benchmarks/    # benchmark scripts
```

## License

*Placeholder.*
