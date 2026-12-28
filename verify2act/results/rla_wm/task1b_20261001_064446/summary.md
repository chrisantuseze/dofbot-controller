# Verify2Act session task1b_20261001_064446

- variant (wm_mode): `rla_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 10 |
| real_success_rate | 0.5 |
| real_success_overall | 0.5 |
| verified_rate | 0.7 |
| accepted_without_reflect | 0.6 |
| critic_precision | 0.5 |
| false_accepts | 5 |
| avg_timesteps | 1 |
| avg_replans | 0.7 |
| avg_vlm_calls | 1.7 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 19 |
| mean_episode_time_s | 162.96 |
| total_unverified_executions | 3 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 8 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task1b | 10 | 7 | 5/10 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task1b | 1 | 1 | 2 | True | True | False | 210.31 |
| 2 | task1b | 1 | 0 | 1 | True | True | True | 111.55 |
| 3 | task1b | 1 | 2 | 3 | False | True | False | 191.5 |
| 4 | task1b | 1 | 2 | 3 | False | True | True | 101.31 |
| 5 | task1b | 1 | 2 | 3 | False | True | True | 246.72 |
| 6 | task1b | 1 | 0 | 1 | True | True | False | 118.42 |
| 7 | task1b | 1 | 0 | 1 | True | True | True | 101.08 |
| 8 | task1b | 1 | 0 | 1 | True | True | False | 122.75 |
| 9 | task1b | 1 | 0 | 1 | True | True | False | 319.96 |
| 10 | task1b | 1 | 0 | 1 | True | True | True | 106.02 |
