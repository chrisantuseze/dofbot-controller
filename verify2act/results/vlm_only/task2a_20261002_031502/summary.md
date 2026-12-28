# Verify2Act session task2a_20261002_031502

- variant (wm_mode): `vlm_only`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.6 |
| real_success_overall | 0.6 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.6 |
| false_accepts | 2 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 53.53 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 2 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task2a | 5 | 5 | 3/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task2a | 1 | 0 | 1 | True | True | False | 78.78 |
| 2 | task2a | 1 | 0 | 1 | True | True | False | 56.14 |
| 3 | task2a | 1 | 0 | 1 | True | True | True | 45.79 |
| 4 | task2a | 1 | 0 | 1 | True | True | True | 42.32 |
| 5 | task2a | 1 | 0 | 1 | True | True | True | 44.62 |
