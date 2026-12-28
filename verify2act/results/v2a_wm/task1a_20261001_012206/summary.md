# Verify2Act session task1a_20261001_012206

- variant (wm_mode): `v2a_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.6 |
| real_success_overall | 0.6 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.6 |
| false_accepts | 4 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 130.06 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 4 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1a | 10 | 10 | 6/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1a | 1 | 0 | 1 | True | True | False | 135.81 |
| 2 | task1a | 1 | 0 | 1 | True | True | False | 108.05 |
| 3 | task1a | 1 | 0 | 1 | True | True | True | 104.46 |
| 4 | task1a | 1 | 0 | 1 | True | True | True | 88.09 |
| 5 | task1a | 1 | 0 | 1 | True | True | True | 89.84 |
| 6 | task1a | 1 | 0 | 1 | True | True | True | 150.21 |
| 7 | task1a | 1 | 0 | 1 | True | True | False | 167.79 |
| 8 | task1a | 1 | 0 | 1 | True | True | False | 208.84 |
| 9 | task1a | 1 | 0 | 1 | True | True | True | 90.64 |
| 10 | task1a | 1 | 0 | 1 | True | True | True | 156.86 |
