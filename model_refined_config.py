# Problem 3 (OPTIONAL): edit or extend this configuration.
# Keep block_size=128, vocab_size=512 and at most 5M parameters.
from dataclasses import dataclass
import os

@dataclass
class GPTConfig:
    vocab_size: int = 512
    block_size: int = 128
    n_layer: int = 6
    n_head: int = 8
    n_embd: int = 256
    dropout: float = 0.1
    pre_ln: bool = os.environ.get("HW8_PRE_LN", "0") == "1"
    rms_norm: bool = os.environ.get("HW8_RMS_NORM", "0") == "1"
    rope: bool = os.environ.get("HW8_ROPE", "0") == "1"
    swiglu: bool = os.environ.get("HW8_SWIGLU", "0") == "1"
