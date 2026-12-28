# Verify2Act session task2b_20261001_043912

- variant (wm_mode): `v2a_wm`

- backend: `127.0.0.1+plan_server`  exec_mode: full_plan  max_replans: 2  theta_c/theta_p: 0.5/0.5  dry_run: False

| metric | value |
|---|---|
| episodes | 5 |
| real_success_rate | 0.8 |
| real_success_overall | 0.8 |
| verified_rate | 1.0 |
| accepted_without_reflect | 0.8 |
| critic_precision | 0.8 |
| false_accepts | 1 |
| avg_timesteps | 1 |
| avg_replans | 0.2 |
| avg_vlm_calls | 1.2 |
| total_requeries | 0 |
| total_temporal_rejections | 0 |
| total_goal_rejections | 1 |
| mean_episode_time_s | 78.07 |
| total_unverified_executions | 0 |
| total_skill_failures | 0 |
| aborted_episodes | 0 |
| failed_horizons | 1 |

| task | episodes | verified | real success / labeled |
|---|---|---|---|
| task2b | 5 | 5 | 4/5 |

| # | task | steps | replans | vlm calls | verified | executed | real | time (s) |
|---|---|---|---|---|---|---|---|---|
| 1 | task2b | 1 | 0 | 1 | True | True | False | 96.33 |
| 2 | task2b | 1 | 0 | 1 | True | True | True | 73.23 |
| 3 | task2b | 1 | 0 | 1 | True | True | True | 58.86 |
| 4 | task2b | 1 | 1 | 2 | True | True | True | 57.02 |
| 5 | task2b | 1 | 0 | 1 | True | True | True | 104.93 |
