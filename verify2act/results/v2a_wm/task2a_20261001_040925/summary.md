# Verify2Act session task2a_20261001_040925

- variant (wm_mode): `v2a_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.9 |
| real_success_overall | 0.9 |
| verified_rate | 1.0 |
| accepted_without_reflect | 0.7 |
| critic_precision | 0.9 |
| false_accepts | 1 |
| avg_timesteps | 1 |
| avg_replans | 0.3 |
| avg_vlm_calls | 1.3 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 10 |
| mean_episode_time_s | 81.48 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 1 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task2a | 10 | 10 | 9/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task2a | 1 | 0 | 1 | True | True | True | 75.96 |
| 2 | task2a | 1 | 0 | 1 | True | True | False | 143.6 |
| 3 | task2a | 1 | 0 | 1 | True | True | True | 103.41 |
| 4 | task2a | 1 | 1 | 2 | True | True | True | 59.04 |
| 5 | task2a | 1 | 1 | 2 | True | True | True | 50.73 |
| 6 | task2a | 1 | 0 | 1 | True | True | True | 57.92 |
| 7 | task2a | 1 | 0 | 1 | True | True | True | 74.07 |
| 8 | task2a | 1 | 0 | 1 | True | True | True | 68.26 |
| 9 | task2a | 1 | 1 | 2 | True | True | True | 91.68 |
| 10 | task2a | 1 | 0 | 1 | True | True | True | 90.17 |
