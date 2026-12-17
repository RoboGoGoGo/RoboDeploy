# Awesome Robot Deployment and Inference

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robodeploy/).

A curated guide to robot inference runtimes, model optimization, serving, control integration, transport, startup and operational recording.

**25 curated projects and resources.** Source review: **2026-12-17**. Read the [project reviews and findings](reviews/2026-12-17.md), with [exact source revisions](reviews/sources.json). See the [research expansion](reviews/2026-12-17-round-2.md) for additional project reviews.

The focus is moving a compatible model into a complete robot system. Generic inference acceleration does not establish support for a particular VLA, controller timing or hardware. Model-specific policy interfaces live in RoboVLA/RoboModels; broad development libraries live in RoboTools.

**Contributions welcome:** [Suggest a resource or correction](CONTRIBUTING.md), open an issue, or submit a pull request. Small fixes are useful contributions.

## Contents

- [Inference runtimes and optimization](#inference-runtimes-and-optimization)
- [Robot control and startup](#robot-control-and-startup)
- [Transport and operational recordings](#transport-and-operational-recordings)
- [Vendor infrastructure with separate terms](#vendor-infrastructure-with-separate-terms)
- [Model serving and conditional backbone runtimes](#model-serving-and-conditional-backbone-runtimes)
- [Embedded robot deployment](#embedded-robot-deployment)
- [Telemetry and diagnosis](#telemetry-and-diagnosis)
- [Vendor inference integration](#vendor-inference-integration)
- [Legacy and deprecated interoperability](#legacy-and-deprecated-interoperability)
- [Choosing a resource](#choosing-a-resource)
- [Related directories](#related-directories)
- [Review and licensing](#review-and-licensing)

## Inference runtimes and optimization

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [NVIDIA Model Optimizer](https://github.com/NVIDIA/Model-Optimizer) | Quantization, distillation and export tools for supported model architectures and downstream inference runtimes. | Optimization library and export recipes; calibration inputs and supported graph structure determine applicability to a robot model. [Apache-2.0 source](https://github.com/NVIDIA/Model-Optimizer/blob/85ded84cf1ee9d1f870750c379aa3cd2de95ff74/LICENSE). |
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
| [ros2_controllers](https://github.com/ros-controls/ros2_controllers) | Reusable controller implementations for ros2_control interfaces. | Controller packages and release-specific configuration; robot hardware plugins, joint mappings and command limits remain separate. [Apache-2.0 source](https://github.com/ros-controls/ros2_controllers/blob/cdb9fd42ff26bf35ac93ad50d55b2f4d3c61aef2/LICENSE). |

## Transport and operational recordings

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Eclipse Cyclone DDS](https://github.com/eclipse-cyclonedds/cyclonedds) | DDS implementation with ROS 2 integration and configurable discovery/data transport. | Middleware and configuration interfaces; inspect the root EPL/EDL licensing notices and selected distribution integration. [EPL-2.0 / EDL-1.0 notices](https://github.com/eclipse-cyclonedds/cyclonedds/blob/1ac6983c44d548d268aa8b8b20b4b7c342d91559/LICENSE). |
| [eProsima Fast DDS](https://github.com/eProsima/Fast-DDS) | DDS middleware implementation used for distributed data exchange in robotics stacks. | Middleware, discovery and quality-of-service configuration; select a version compatible with the surrounding ROS/runtime stack. [Apache-2.0 source](https://github.com/eProsima/Fast-DDS/blob/45c17f70b1a8dde014cf2e6b23dadac7ed1881ae/LICENSE). |
| [MCAP](https://github.com/foxglove/mcap) | Robotics-oriented recording format, libraries and inspection tools. | Logging libraries and CLI; retain schemas, timestamps and calibration alongside recordings. A format alone is not a fleet monitor. [MIT code](https://github.com/foxglove/mcap/blob/c2f2bc40e1cad04b4bf86021c00762c808dfccc6/LICENSE). |
| [rmw_zenoh](https://github.com/ros2/rmw_zenoh) | ROS 2 middleware interface using Zenoh for communication. | ROS-distribution branches, vendor packages and router/session configuration; this is distinct from the underlying Zenoh library. [Apache-2.0 interface source](https://github.com/ros2/rmw_zenoh/blob/040f84f551f8eb4c5c9efb2603fc032b38e5a5bb/LICENSE). |
| [ROSBridge Suite](https://github.com/RobotWebTools/rosbridge_suite) | ROS-to-WebSocket/JSON interfaces and client-facing integration components. | Bridge packages and protocol support; select the correct ROS distribution and configure the exposed interfaces. [BSD-3-Clause source](https://github.com/RobotWebTools/rosbridge_suite/blob/707bbb4e30e3fac51db77a09b3ecdfdc7f104161/LICENSE). |
| [Zenoh](https://github.com/eclipse-zenoh/zenoh) | Data distribution and query infrastructure for distributed applications. | Middleware and integrations; configure discovery, network boundaries, quality of service and application-specific failure handling. [Apache-2.0 or EPL-2.0](https://github.com/eclipse-zenoh/zenoh/blob/ad7fd91dfb795b149d9a58c90f3be6a361c001e9/LICENSE). |

## Vendor infrastructure with separate terms

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Isaac ROS Common](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common) | Build, development and testing utilities shared by Isaac ROS packages. | Infrastructure for a selected Isaac ROS stack; inspect the NVIDIA license, supported device/OS matrix and each package separately. [NVIDIA Isaac ROS software license](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common/blob/57a6485a1322e38791b1cb21c20a9e897fbc50a5/LICENSE). |

## Model serving and conditional backbone runtimes

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Triton Inference Server](https://github.com/triton-inference-server/server) | Multi-backend model serving with batching, model pipelines and configurable inference execution. | Server and backend interfaces; model processors, action decoding and stateful robot semantics require their own serving integration. [BSD-3-Clause server source](https://github.com/triton-inference-server/server/blob/8d6ef62246ba681f580483840dc3549b949ecbcf/LICENSE). |
| [vLLM](https://github.com/vllm-project/vllm) | Serving runtime for supported language and multimodal model architectures. | Model architecture integrations, batching and quantization tools; arbitrary VLA action heads are not implied by VLM support. [Apache-2.0 runtime source](https://github.com/vllm-project/vllm/blob/da458e79719880a2acba4cfbd16151af369adc60/LICENSE). |

## Embedded robot deployment

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [micro-ROS setup](https://github.com/micro-ROS/micro_ros_setup) | Build/configuration entry point for micro-ROS applications, embedded firmware and the micro-ROS agent. | Platform-specific build utilities and support tables; board, RTOS, transport and toolchain support must be selected explicitly. [Apache-2.0 setup source](https://github.com/micro-ROS/micro_ros_setup/blob/f243f3b316a1ae241e2c3220a6324cb670eb6e8f/LICENSE). |

## Telemetry and diagnosis

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Foxglove SDK](https://github.com/foxglove/foxglove-sdk) | Publisher SDK and ROS 2 bridge components for robot telemetry and live visualization. | SDK/protocol tooling and ROS 2 integration; hosted services and client-product terms remain separate from SDK source. [MIT source](https://github.com/foxglove/foxglove-sdk/blob/3582945608fe078c2b209f7f4076d65c43f818e5/LICENSE). |
| [Rerun SDK](https://github.com/rerun-io/rerun) | Time-indexed logging and visualization SDK for robot observations, geometry and experiment state. | SDK, viewer and recording tools; root MIT and Apache notices were both inspected rather than treating a missing LICENSE filename as missing terms. [MIT / Apache-2.0 SDK notices](https://github.com/rerun-io/rerun/blob/6030909218f98a498cae2aeec9588f3b0b5de98e/LICENSE-MIT). |
| [ROS diagnostics](https://github.com/ros/diagnostics) | Diagnostic status reporting, updating and aggregation components for ROS systems. | Package collection and ROS-version branches; status thresholds and update/staleness policies are application configuration. [BSD component notices](https://github.com/ros/diagnostics/blob/8a5f59df353af6b3f4b60cbcd1b97d40a5cd4f1f/LICENSE). |

## Vendor inference integration

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Isaac ROS DNN Inference](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_inference) | ROS 2 inference nodes integrating supported DNNs with TensorRT/Triton on CUDA-capable hardware. | Source nodes and model/configuration interfaces; tensor preprocessing, engine/runtime and device/OS support must match. [Apache-2.0 package source](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_inference/blob/a399d95957af9378203900085662ff390655f29f/LICENSE). |

## Legacy and deprecated interoperability

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Foxglove ROS 1 bridge](https://github.com/foxglove/ros-foxglove-bridge) | Maintenance-mode ROS 1 WebSocket bridge using the Foxglove protocol. | Legacy source and protocol integration; current ROS 2 bridge work has moved to Foxglove SDK. [MIT legacy bridge source](https://github.com/foxglove/ros-foxglove-bridge/blob/42c0ba4fffeec88dc6890dd98ea2590e20bd4370/LICENSE). |
| [Isaac ROS NITROS legacy interfaces](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nitros) | Deprecated transport/interface repository retaining vendor SDK packages and bridge-conversion components. | The reviewed source marks NITROS APIs deprecated and describes migration toward native ROS 2 buffer interfaces; vendor component terms apply. [NVIDIA Isaac ROS software license](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_nitros/blob/94ada8a17231ec3d333664fc1320faa5e4bd1b7b/LICENSE). |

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
