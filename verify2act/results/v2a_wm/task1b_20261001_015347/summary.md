# Verify2Act session task1b_20261001_015347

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
| total_goal_rejections | 9 |
| mean_episode_time_s | 145.39 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 2 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1b | 10 | 10 | 9/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1b | 1 | 1 | 2 | True | True | True | 223.02 |
| 2 | task1b | 1 | 0 | 1 | True | True | True | 175.75 |
| 3 | task1b | 1 | 0 | 1 | True | True | False | 198.92 |
| 4 | task1b | 1 | 0 | 1 | True | True | True | 117.63 |
| 5 | task1b | 1 | 0 | 1 | True | True | True | 145.74 |
| 6 | task1b | 1 | 1 | 2 | True | True | True | 95.33 |
| 7 | task1b | 1 | 0 | 1 | True | True | True | 88.53 |
| 8 | task1b | 1 | 1 | 2 | True | True | True | 157.17 |
| 9 | task1b | 1 | 0 | 1 | True | True | True | 98.66 |
| 10 | task1b | 1 | 0 | 1 | True | True | True | 153.19 |
