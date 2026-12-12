| cell | ok | steps | decisions |start|build|policy_init|reset|loop|sim_step|pre|plan|enc|rtt|npu_now|npu_prev|head|net_other|loop_other|tail|total|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t1208 | True | 108 | 14 |1.6|10.5|0.0|8.9|63.9|62.6|0.0|1.3|0.2|1.0|0.2|0.3|0.4|0.1|0.1|0.0|84.9|
| t1297 | True | 97 | 13 |1.6|10.3|0.0|8.3|56.7|55.4|0.0|1.2|0.2|1.0|0.2|0.2|0.5|0.1|0.1|0.0|76.8|
| t463 | True | 99 | 13 |1.3|10.0|0.0|8.9|60.3|59.0|0.0|1.2|0.2|1.0|0.2|0.2|0.4|0.1|0.1|0.0|80.6|
| t464 | True | 109 | 14 |1.6|10.5|0.0|8.8|66.0|64.6|0.0|1.3|0.2|1.0|0.2|0.3|0.4|0.1|0.1|0.0|86.9|
| t531 | True | 87 | 11 |1.6|10.6|0.0|8.7|50.0|48.9|0.0|1.0|0.2|0.8|0.2|0.2|0.4|0.1|0.0|0.0|70.9|
| **mean** | | | |1.5|10.4|0.0|8.7|59.4|58.1|0.0|1.2|0.2|1.0|0.2|0.2|0.4|0.1|0.1|0.0|80.0|

seconds per episode (one episode per process). start=process start to args parsed (python+torch+mujoco import); build=lerobot import+env make; policy_init=P ctor+socket; reset=env.reset; loop=episode loop; sim_step=env.step (physics+render); pre=preprocess of the 2 obs for the plan; plan=P.plan call = enc (client resize/bytes) + rtt (send, Pi compute, reply); rtt = npu_now+npu_prev+head (Pi, as reported) + net_other; loop_other=rest of the loop (python bookkeeping, trace); tail=json write.
