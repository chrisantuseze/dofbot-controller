# Verify2Act session task2b_20261002_032303

- variant (wm_mode): `vlm_only`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.8 |
| real_success_overall | 0.8 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.8 |
| false_accepts | 1 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 63.7 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 1 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task2b | 5 | 5 | 4/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task2b | 1 | 0 | 1 | True | True | True | 47.38 |
| 2 | task2b | 1 | 0 | 1 | True | True | False | 101.12 |
| 3 | task2b | 1 | 0 | 1 | True | True | True | 63.65 |
| 4 | task2b | 1 | 0 | 1 | True | True | True | 61.41 |
| 5 | task2b | 1 | 0 | 1 | True | True | True | 44.94 |
