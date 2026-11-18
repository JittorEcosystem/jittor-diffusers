"""本仓最小接入示例：在 Jittor 下复用 diffusers 官方 API。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
import jittor as jt
from diffusers import DDIMScheduler

scheduler = DDIMScheduler(num_train_timesteps=8)
scheduler.set_timesteps(4)
sample = jt.randn((1, 4, 8, 8))
for timestep in scheduler.timesteps:
    sample = scheduler.step(sample * 0.1, timestep, sample).prev_sample
print(tuple(sample.shape), float(sample.abs().mean()))
