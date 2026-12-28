# Verify2Act session task1d_20261002_030021

- variant (wm_mode): `vlm_only`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.2 |
| real_success_overall | 0.2 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.2 |
| false_accepts | 4 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 127.96 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 5 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1d | 5 | 5 | 1/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1d | 1 | 0 | 1 | True | True | True | 125.97 |
| 2 | task1d | 1 | 0 | 1 | True | True | False | 125.9 |
| 3 | task1d | 1 | 0 | 1 | True | True | False | 145.26 |
| 4 | task1d | 1 | 0 | 1 | True | True | False | 126.4 |
| 5 | task1d | 1 | 0 | 1 | True | True | False | 116.25 |
