# Verify2Act session task1b_20261002_024846

- variant (wm_mode): `vlm_only`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.4 |
| real_success_overall | 0.4 |
| verified_rate | 1.0 |
| accepted_without_reflect | 1.0 |
| critic_precision | 0.4 |
| false_accepts | 3 |
| avg_timesteps | 1 |
| avg_replans | 0 |
| avg_vlm_calls | 1 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 0 |
| mean_episode_time_s | 99.55 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 3 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1b | 5 | 5 | 2/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1b | 1 | 0 | 1 | True | True | False | 103.4 |
| 2 | task1b | 1 | 0 | 1 | True | True | True | 99.47 |
| 3 | task1b | 1 | 0 | 1 | True | True | False | 98.63 |
| 4 | task1b | 1 | 0 | 1 | True | True | True | 71.81 |
| 5 | task1b | 1 | 0 | 1 | True | True | False | 124.46 |
