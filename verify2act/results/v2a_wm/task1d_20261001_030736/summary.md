# Verify2Act session task1d_20261001_030736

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
| mean_episode_time_s | 131.28 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 7 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1d | 10 | 10 | 6/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1d | 1 | 0 | 1 | True | True | False | 132.99 |
| 2 | task1d | 1 | 0 | 1 | True | True | True | 131.18 |
| 3 | task1d | 1 | 0 | 1 | True | True | False | 185.75 |
| 4 | task1d | 1 | 0 | 1 | True | True | False | 137.95 |
| 5 | task1d | 1 | 0 | 1 | True | True | False | 132.49 |
| 6 | task1d | 1 | 0 | 1 | True | True | True | 117.34 |
| 7 | task1d | 1 | 0 | 1 | True | True | True | 133.72 |
| 8 | task1d | 1 | 0 | 1 | True | True | True | 117.03 |
| 9 | task1d | 1 | 0 | 1 | True | True | True | 110.8 |
| 10 | task1d | 1 | 0 | 1 | True | True | True | 113.55 |
