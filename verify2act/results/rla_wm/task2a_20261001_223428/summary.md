# Verify2Act session task2a_20261001_223428

- variant (wm_mode): `rla_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.8 |
| real_success_overall | 0.8 |
| verified_rate | 0.7 |
| accepted_without_reflect | 0.6 |
| critic_precision | 0.8 |
| false_accepts | 2 |
| avg_timesteps | 1 |
| avg_replans | 0.7 |
| avg_vlm_calls | 1.8 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 16 |
| mean_episode_time_s | 89.79 |
| total_unverified_executions | 3 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 2 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task2a | 10 | 7 | 8/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task2a | 1 | 2 | 3 | False | True | True | 102.12 |
| 2 | task2a | 1 | 0 | 1 | True | True | True | 104.38 |
| 3 | task2a | 1 | 2 | 3 | False | True | True | 147.05 |
| 4 | task2a | 1 | 0 | 2 | True | True | True | 57.77 |
| 5 | task2a | 1 | 0 | 1 | True | True | True | 74.82 |
| 6 | task2a | 1 | 2 | 3 | False | True | True | 90.73 |
| 7 | task2a | 1 | 0 | 1 | True | True | True | 74.85 |
| 8 | task2a | 1 | 0 | 1 | True | True | False | 75.85 |
| 9 | task2a | 1 | 0 | 1 | True | True | True | 92.31 |
| 10 | task2a | 1 | 1 | 2 | True | True | False | 78.02 |
