# Verify2Act session task3a_20261001_233659

- variant (wm_mode): `rla_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.5 |
| real_success_overall | 0.5 |
| verified_rate | 0.9 |
| accepted_without_reflect | 0.9 |
| critic_precision | 0.5 |
| false_accepts | 5 |
| avg_timesteps | 1 |
| avg_replans | 0.2 |
| avg_vlm_calls | 1.3 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 5 |
| mean_episode_time_s | 87.31 |
| total_unverified_executions | 1 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 6 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task3a | 10 | 9 | 5/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task3a | 1 | 0 | 1 | True | True | False | 145.48 |
| 2 | task3a | 1 | 2 | 3 | False | True | True | 66.72 |
| 3 | task3a | 1 | 0 | 1 | True | True | True | 86.25 |
| 4 | task3a | 1 | 0 | 1 | True | True | False | 107.31 |
| 5 | task3a | 1 | 0 | 1 | True | True | False | 73.63 |
| 6 | task3a | 1 | 0 | 1 | True | True | False | 71.14 |
| 7 | task3a | 1 | 0 | 1 | True | True | True | 54.37 |
| 8 | task3a | 1 | 0 | 1 | True | True | True | 79.67 |
| 9 | task3a | 1 | 0 | 1 | True | True | False | 77.73 |
| 10 | task3a | 1 | 0 | 2 | True | True | True | 110.82 |
