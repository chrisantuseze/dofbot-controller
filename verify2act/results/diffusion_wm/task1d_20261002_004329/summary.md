# Verify2Act session task1d_20261002_004329

- variant (wm_mode): `diffusion_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.0 |
| real_success_overall | 0.0 |
| verified_rate | 1.0 |
| accepted_without_reflect | 0.0 |
| critic_precision | 0.0 |
| false_accepts | 5 |
| avg_timesteps | 1 |
| avg_replans | 1 |
| avg_vlm_calls | 2 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 164.45 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 8 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1d | 5 | 5 | 0/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1d | 1 | 1 | 2 | True | True | False | 193.2 |
| 2 | task1d | 1 | 1 | 2 | True | True | False | 154.59 |
| 3 | task1d | 1 | 1 | 2 | True | True | False | 139.75 |
| 4 | task1d | 1 | 1 | 2 | True | True | False | 197.99 |
| 5 | task1d | 1 | 1 | 2 | True | True | False | 136.74 |
