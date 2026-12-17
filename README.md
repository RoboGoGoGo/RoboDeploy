# Awesome Robot Deployment and Inference

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robodeploy/).

A curated guide to robot inference runtimes, model optimization, serving, control integration, transport, startup and operational recording.

**10 curated projects and resources.** Source review: **2026-12-17**. Read the [project reviews and findings](reviews/2026-12-17.md), with [exact source revisions](reviews/sources.json).

The focus is moving a compatible model into a complete robot system. Generic inference acceleration does not establish support for a particular VLA, controller timing or hardware. Model-specific policy interfaces live in RoboVLA/RoboModels; broad development libraries live in RoboTools.

**Contributions welcome:** [Suggest a resource or correction](CONTRIBUTING.md), open an issue, or submit a pull request. Small fixes are useful contributions.

## Contents

- [Inference runtimes and optimization](#inference-runtimes-and-optimization)
- [Robot control and startup](#robot-control-and-startup)
- [Transport and operational recordings](#transport-and-operational-recordings)
- [Vendor infrastructure with separate terms](#vendor-infrastructure-with-separate-terms)
- [Choosing a resource](#choosing-a-resource)
- [Related directories](#related-directories)
- [Review and licensing](#review-and-licensing)

## Inference runtimes and optimization

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) | Model inference runtime with hardware-specific execution providers. | Runtime and tools; verify export correctness, operator coverage, preprocessing and numerical agreement for the actual model. [MIT code](https://github.com/microsoft/onnxruntime/blob/034f51a68ad5d740e93f96c186a615e3b36f6d81/LICENSE). |
| [OpenVINO](https://github.com/openvinotoolkit/openvino) | Model conversion, optimization and inference toolkit with device-specific backends. | Runtime and examples; supported architectures and device plugins determine whether a robot policy can execute. [Apache-2.0 code](https://github.com/openvinotoolkit/openvino/blob/d6bc92ccd1b6bf68278d1b5861f61a505ad41dd9/LICENSE). |
| [Optimum](https://github.com/huggingface/optimum) | Transformers-oriented model optimization and hardware integration tools. | Exporter and optimization integrations; accelerator-specific packages are separate and not every VLA architecture is supported. [Apache-2.0 code](https://github.com/huggingface/optimum/blob/483a0ee26954918d1dfbc83fdf6f026bf197255e/LICENSE). |
| [TensorRT LLM](https://github.com/NVIDIA/TensorRT-LLM) | Optimized inference components for supported language and visual-generation model architectures. | Conditional backbone/runtime component, not a universal VLA server. Root notices assign NVIDIA terms to specified kernels and Apache-2.0 elsewhere. [Mixed component licenses](https://github.com/NVIDIA/TensorRT-LLM/blob/9dd6fd38251e29c73c767bb3764d61d1163fbba9/LICENSE). |
| [TensorRT OSS](https://github.com/NVIDIA/TensorRT) | Open-source TensorRT plugins, parser components and sample applications. | Repository components are a subset of the full TensorRT distribution; binary runtime, CUDA and device support have separate requirements. [Apache-2.0 OSS components](https://github.com/NVIDIA/TensorRT/blob/4d8a7256ca5efd65fbfa7a7677c4add0daa69697/LICENSE). |

## Robot control and startup

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [robot_upstart](https://github.com/clearpathrobotics/robot_upstart) | Installs Linux startup jobs for groups of ROS launch files. | ROS 2 startup tooling; select the matching distribution/branch and configure logs and service lifecycle. [BSD-3-Clause code](https://github.com/clearpathrobotics/robot_upstart/blob/cf0a17d4e9c2249f202bf4d92e50b375629f57f2/LICENSE). |
| [ros2_control](https://github.com/ros-controls/ros2_control) | Controller management and hardware interfaces for ROS 2 robots. | Framework code; robot hardware plugins, update rates, controller semantics and platform configuration require separate validation. [Apache-2.0 code](https://github.com/ros-controls/ros2_control/blob/16836afcf096458e03aff67381bf6170856bd72d/LICENSE). |

## Transport and operational recordings

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [MCAP](https://github.com/foxglove/mcap) | Robotics-oriented recording format, libraries and inspection tools. | Logging libraries and CLI; retain schemas, timestamps and calibration alongside recordings. A format alone is not a fleet monitor. [MIT code](https://github.com/foxglove/mcap/blob/c2f2bc40e1cad04b4bf86021c00762c808dfccc6/LICENSE). |
| [Zenoh](https://github.com/eclipse-zenoh/zenoh) | Data distribution and query infrastructure for distributed applications. | Middleware and integrations; configure discovery, network boundaries, quality of service and application-specific failure handling. [Apache-2.0 or EPL-2.0](https://github.com/eclipse-zenoh/zenoh/blob/ad7fd91dfb795b149d9a58c90f3be6a361c001e9/LICENSE). |

## Vendor infrastructure with separate terms

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Isaac ROS Common](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common) | Build, development and testing utilities shared by Isaac ROS packages. | Infrastructure for a selected Isaac ROS stack; inspect the NVIDIA license, supported device/OS matrix and each package separately. [NVIDIA Isaac ROS software license](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common/blob/57a6485a1322e38791b1cb21c20a9e897fbc50a5/LICENSE). |

## Choosing a resource

1. Pin the policy, processor, export settings, runtime, device and robot interface. Check action equivalence on recorded inputs before connecting the controller.
2. Measure end-to-end observation age, inference latency, jitter, action-horizon timing and controller update behavior under realistic load.
3. Define stale-input behavior, service restart and checkpoint recovery. Retain logs, versions and rollout outcomes; middleware or a fast model alone does not validate a deployed robot.

## Related directories

[RoboModels](https://github.com/RoboGoGoGo/RoboModels) is the broad model index.
[RoboVLA](https://github.com/RoboGoGoGo/RoboVLA), [RoboWMA](https://github.com/RoboGoGoGo/RoboWMA), [RoboHands](https://github.com/RoboGoGoGo/RoboHands), [RoboSim2Real](https://github.com/RoboGoGoGo/RoboSim2Real), [RoboSensors](https://github.com/RoboGoGoGo/RoboSensors) and [RoboDeploy](https://github.com/RoboGoGoGo/RoboDeploy) provide focused catalogs.
See [RoboData](https://github.com/RoboGoGoGo/RoboData) for datasets, [RoboBench](https://github.com/RoboGoGoGo/RoboBench) for evaluation suites, [RoboSim](https://github.com/RoboGoGoGo/RoboSim) for simulators, [RoboHardware](https://github.com/RoboGoGoGo/RoboHardware) for complete robot platforms, [RoboTeleop](https://github.com/RoboGoGoGo/RoboTeleop) for collection systems and [RoboTools](https://github.com/RoboGoGoGo/RoboTools) for general software.

## Review and licensing

Review dates record inspection of official project documentation and available license notices. Inclusion does not establish that we have installed, reproduced, benchmarked or integrated a project. Publisher-reported results retain their original evaluation conditions. No ranking or universal robot compatibility is implied.

Code, pretrained weights, datasets, hardware designs and dependencies may have different terms. A linked code license does not license every artifact. Publicly readable files with no stated license are not treated as permission to reuse them; contributions should label unresolved terms explicitly.

Original directory text is licensed under [CC BY 4.0](LICENSE). Original validation code is licensed under [Apache 2.0](LICENSE-APACHE). Listed resources retain their own licenses. See [LICENSING.md](LICENSING.md). Attribute RoboGoGoGo and contributors, link the source and license, and identify modifications when reusing directory text.

To contribute, follow [CONTRIBUTING.md](CONTRIBUTING.md). Validate locally with `python3 scripts/check.py` and `git diff --check`.
