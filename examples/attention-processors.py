"""Run one diffusers attention block on Jittor tensors."""
import jittor as jt
from diffusers.models.attention_processor import Attention

attention = Attention(query_dim=64, heads=4, dim_head=16)
hidden = jt.randn((2, 16, 64))
print(tuple(attention(hidden).shape))
