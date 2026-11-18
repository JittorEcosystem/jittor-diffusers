"""Step a DDIM scheduler on Jittor tensors through the official diffusers API.

Unverified in this checkout: install the pinned diffusers and a Jittor profile
with jittor.compat enabled first.
"""
import jittor as jt
from diffusers import DDIMScheduler

scheduler = DDIMScheduler(num_train_timesteps=8)
scheduler.set_timesteps(4)
sample = jt.randn((1, 4, 8, 8))
for timestep in scheduler.timesteps:
    sample = scheduler.step(sample * 0.1, timestep, sample).prev_sample
print(tuple(sample.shape), float(sample.abs().mean()))
