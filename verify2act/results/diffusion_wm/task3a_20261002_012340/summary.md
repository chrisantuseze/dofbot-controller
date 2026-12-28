# Verify2Act session task3a_20261002_012340

- variant (wm_mode): `diffusion_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.4 |
| real_success_overall | 0.4 |
| verified_rate | 1.0 |
| accepted_without_reflect | 0.0 |
| critic_precision | 0.4 |
| false_accepts | 3 |
| avg_timesteps | 1 |
| avg_replans | 1 |
| avg_vlm_calls | 2 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 91.69 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 3 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task3a | 5 | 5 | 2/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task3a | 1 | 1 | 2 | True | True | False | 81.17 |
| 2 | task3a | 1 | 1 | 2 | True | True | True | 102.17 |
| 3 | task3a | 1 | 1 | 2 | True | True | True | 118.64 |
| 4 | task3a | 1 | 1 | 2 | True | True | False | 78.6 |
| 5 | task3a | 1 | 1 | 2 | True | True | False | 77.85 |
