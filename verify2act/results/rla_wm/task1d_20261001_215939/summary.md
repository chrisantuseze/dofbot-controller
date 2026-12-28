# Verify2Act session task1d_20261001_215939

- variant (wm_mode): `rla_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.3 |
| real_success_overall | 0.3 |
| verified_rate | 0.1 |
| accepted_without_reflect | 0.1 |
| critic_precision | 0.3 |
| false_accepts | 7 |
| avg_timesteps | 1 |
| avg_replans | 1.8 |
| avg_vlm_calls | 2.8 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 46 |
| mean_episode_time_s | 168.61 |
| total_unverified_executions | 9 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 9 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1d | 10 | 1 | 3/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1d | 1 | 2 | 3 | False | True | True | 131.8 |
| 2 | task1d | 1 | 2 | 3 | False | True | False | 184.82 |
| 3 | task1d | 1 | 2 | 3 | False | True | False | 255.59 |
| 4 | task1d | 1 | 0 | 1 | True | True | False | 158.79 |
| 5 | task1d | 1 | 2 | 3 | False | True | False | 256.5 |
| 6 | task1d | 1 | 2 | 3 | False | True | False | 141.23 |
| 7 | task1d | 1 | 2 | 3 | False | True | True | 134.19 |
| 8 | task1d | 1 | 2 | 3 | False | True | False | 153.73 |
| 9 | task1d | 1 | 2 | 3 | False | True | False | 132.46 |
| 10 | task1d | 1 | 2 | 3 | False | True | True | 136.99 |
