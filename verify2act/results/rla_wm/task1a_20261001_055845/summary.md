# Verify2Act session task1a_20261001_055845

- variant (wm_mode): `rla_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 1.0 |
| real_success_overall | 1.0 |
| verified_rate | 0.5 |
| accepted_without_reflect | 0.5 |
| critic_precision | 1.0 |
| false_accepts | 0 |
| avg_timesteps | 1 |
| avg_replans | 1 |
| avg_vlm_calls | 2 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 24 |
| mean_episode_time_s | 142.62 |
| total_unverified_executions | 5 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 0 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1a | 10 | 5 | 10/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1a | 1 | 0 | 1 | True | True | True | 179.85 |
| 2 | task1a | 1 | 0 | 1 | True | True | True | 89.27 |
| 3 | task1a | 1 | 2 | 3 | False | True | True | 199.73 |
| 4 | task1a | 1 | 2 | 3 | False | True | True | 101.03 |
| 5 | task1a | 1 | 2 | 3 | False | True | True | 174.88 |
| 6 | task1a | 1 | 0 | 1 | True | True | True | 145.96 |
| 7 | task1a | 1 | 0 | 1 | True | True | True | 95.49 |
| 8 | task1a | 1 | 0 | 1 | True | True | True | 113.83 |
| 9 | task1a | 1 | 2 | 3 | False | True | True | 220.34 |
| 10 | task1a | 1 | 2 | 3 | False | True | True | 105.87 |
