"""Decode a small latent through the official AutoencoderKL."""
import jittor as jt
from diffusers import AutoencoderKL

vae = AutoencoderKL(
    in_channels=3,
    out_channels=3,
    block_out_channels=(32,),
    layers_per_block=1,
    latent_channels=4,
    sample_size=32,
)
latent = jt.randn((1, 4, 32, 32))
print(tuple(vae.decode(latent).sample.shape))
