"""Target model loader: load AWQ INT4 checkpoint (cyankiwi/Qwen3.5-4B-AWQ-4bit), dequantize to BF16, expose frozen teacher (BF16) and trainable student (fake-quantized) for QAD."""

# Scaffold stub.
# See implementation plan (/home/team/shared/implementation_plan.md) for the
# intended behavior and hyperparameters of this module.
