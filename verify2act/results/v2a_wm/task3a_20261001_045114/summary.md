# Verify2Act session task3a_20261001_045114

- variant (wm_mode): `v2a_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.8 |
| real_success_overall | 0.8 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.8 |
| false_accepts | 2 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 71.94 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 2 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task3a | 10 | 10 | 8/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task3a | 1 | 0 | 1 | True | True | True | 60.55 |
| 2 | task3a | 1 | 0 | 1 | True | True | True | 77.8 |
| 3 | task3a | 1 | 0 | 1 | True | True | True | 58.92 |
| 4 | task3a | 1 | 0 | 1 | True | True | False | 81.48 |
| 5 | task3a | 1 | 0 | 1 | True | True | True | 67.08 |
| 6 | task3a | 1 | 0 | 1 | True | True | False | 87.11 |
| 7 | task3a | 1 | 0 | 1 | True | True | True | 50.63 |
| 8 | task3a | 1 | 0 | 1 | True | True | True | 89.29 |
| 9 | task3a | 1 | 0 | 1 | True | True | True | 66.42 |
| 10 | task3a | 1 | 0 | 1 | True | True | True | 80.16 |
