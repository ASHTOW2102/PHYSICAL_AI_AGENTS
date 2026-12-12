# PHYSICAL_AI_AGENTS

A growing collection of practical, self-contained AI agents for humanoid robot motion and manipulation safety, each a standalone `audit()` check with its own tests.

## Agents

| Agent | What it flags | Tested |
| --- | --- | --- |
| [JointTorqueLimitAudit](JointTorqueLimitAudit/) | Flags joints commanded or measured above their rated torque limit | Yes |
| [GripperForceOvershootAudit](GripperForceOvershootAudit/) | Flags grasp force commands that overshoot what's needed to hold an object | Yes |
| [GaitStabilityMarginAudit](GaitStabilityMarginAudit/) | Flags gait cycles where the ZMP leaves the support polygon margin | Yes |
| [BalanceRecoveryTimeoutAudit](BalanceRecoveryTimeoutAudit/) | Flags balance recovery that takes longer than the safe window | Yes |
| [ActuatorThermalThrottleAudit](ActuatorThermalThrottleAudit/) | Flags actuators running hot enough to trigger thermal throttling | Yes |
| [JointEncoderDriftAudit](JointEncoderDriftAudit/) | Flags joint encoders drifted from calibrated zero beyond tolerance | Yes |
| [CollisionAvoidanceMarginAudit](CollisionAvoidanceMarginAudit/) | Flags trajectories whose obstacle clearance is below the safety margin | Yes |
| [EmergencyStopLatencyAudit](EmergencyStopLatencyAudit/) | Flags e-stop circuits whose latency exceeds the certified response time | Yes |
| [PayloadCenterOfMassShiftAudit](PayloadCenterOfMassShiftAudit/) | Flags payloads that shift center of mass beyond safe stability limits | Yes |
| [ForceTorqueSensorSaturationAudit](ForceTorqueSensorSaturationAudit/) | Flags wrist F/T sensors reporting values near saturation during contact | Yes |
| [JointVelocityLimitAudit](JointVelocityLimitAudit/) | Flags commanded joint velocities exceeding the safe operating limit | Yes |
| [GraspSlipDetectionAudit](GraspSlipDetectionAudit/) | Flags grasp controllers lacking or too slow at slip detection | Yes |
| [BatteryUnderVoltageBrownoutAudit](BatteryUnderVoltageBrownoutAudit/) | Flags battery voltage operating close to brownout thresholds | Yes |
| [KinematicSingularityProximityAudit](KinematicSingularityProximityAudit/) | Flags manipulator configurations close to kinematic singularities | Yes |
| [IMUDriftCompensationAudit](IMUDriftCompensationAudit/) | Flags IMU orientation drift not corrected by sensor fusion | Yes |
| [FootContactPressureImbalanceAudit](FootContactPressureImbalanceAudit/) | Flags severely imbalanced contact pressure across support feet | Yes |
| [TrajectoryJerkLimitAudit](TrajectoryJerkLimitAudit/) | Flags trajectory jerk spikes above the mechanically safe limit | Yes |
| [WorkspaceBoundaryViolationAudit](WorkspaceBoundaryViolationAudit/) | Flags end-effector motion outside the validated safe workspace | Yes |
| [MotorCurrentLimitAudit](MotorCurrentLimitAudit/) | Flags motor current sustained above the continuous rating | Yes |
| [TeleoperationLatencyCompensationAudit](TeleoperationLatencyCompensationAudit/) | Flags teleoperation latency exceeding the safe reaction margin uncompensated | Yes |

| [WheelSlipRatioAudit](WheelSlipRatioAudit/) | Flags wheeled robots whose measured wheel slip ratio exceeds the safe traction threshold | Yes |

| [LidarScanLatencyAudit](LidarScanLatencyAudit/) | Flags LIDAR scan pipelines whose end-to-end latency exceeds the real-time safety budget | Yes |

| [CameraFrameDropRateAudit](CameraFrameDropRateAudit/) | Flags vision pipelines dropping frames at a rate that degrades perception reliability | Yes |

| [HydraulicPressureOverloadAudit](HydraulicPressureOverloadAudit/) | Flags hydraulic actuator circuits running above their rated pressure limit | Yes |

| [ServoDutyCycleOverrunAudit](ServoDutyCycleOverrunAudit/) | Flags servo motors sustaining a duty cycle above the manufacturer's rated continuous limit | Yes |

| [ChassisVibrationAudit](ChassisVibrationAudit/) | Flags chassis-mounted sensors measuring vibration beyond the level considered safe for onboard electronics | Yes |

| [PathDeviationAudit](PathDeviationAudit/) | Flags navigation controllers whose lateral deviation from the planned path exceeds the safety margin | Yes |

| [ArmReachOverextensionAudit](ArmReachOverextensionAudit/) | Flags manipulator commands that extend the arm beyond its mechanically rated reach | Yes |

| [GripperCycleWearAudit](GripperCycleWearAudit/) | Flags grippers that have exceeded their rated actuation cycle count without inspection | Yes |

| [ThermalCameraHotspotAudit](ThermalCameraHotspotAudit/) | Flags thermal imaging readings on the robot body exceeding the safe hotspot temperature | Yes |

| [RobotNetworkPacketLossAudit](RobotNetworkPacketLossAudit/) | Flags robot control network links whose packet loss exceeds the threshold safe for real-time control | Yes |

| [RegenBrakingCurrentAudit](RegenBrakingCurrentAudit/) | Flags regenerative braking circuits returning current above the battery's safe charge-acceptance limit | Yes |

| [ConveyorBeltOverspeedAudit](ConveyorBeltOverspeedAudit/) | Flags conveyor systems running faster than the rated safe belt speed | Yes |

| [ArmCollisionForceAudit](ArmCollisionForceAudit/) | Flags manipulator collisions where the measured contact force exceeds the human-safe interaction limit | Yes |

| [SensorFusionLatencyAudit](SensorFusionLatencyAudit/) | Flags multi-sensor fusion pipelines whose output latency exceeds the control loop's real-time budget | Yes |

| [BatteryCycleDegradationAudit](BatteryCycleDegradationAudit/) | Flags battery packs that have exceeded their manufacturer-rated charge cycle count | Yes |

| [MotorBackEMFAudit](MotorBackEMFAudit/) | Flags motors generating back-EMF above the level the drive electronics are rated to absorb | Yes |

| [HeadTrackingLatencyAudit](HeadTrackingLatencyAudit/) | Flags head or gaze tracking subsystems whose latency exceeds the threshold needed for stable visual servoing | Yes |

| [ExoskeletonAssistTorqueAudit](ExoskeletonAssistTorqueAudit/) | Flags exoskeleton assist actuators commanding torque above the wearer-safe limit | Yes |

| [SuctionGripperVacuumLossAudit](SuctionGripperVacuumLossAudit/) | Flags vacuum gripper circuits losing more suction pressure than the safe hold margin allows | Yes |

| [WireHarnessFlexFatigueAudit](WireHarnessFlexFatigueAudit/) | Flags robot wire harnesses that have exceeded their rated flex-fatigue cycle count | Yes |

| [DepthSensorNoiseFloorAudit](DepthSensorNoiseFloorAudit/) | Flags depth sensors whose measurement noise floor exceeds the level safe for precision manipulation | Yes |

| [RobotArmOvertravelAudit](RobotArmOvertravelAudit/) | Flags manipulator joints commanded past their mechanical travel limit, risking hard-stop damage | Yes |

| [CoolingFanRPMDropAudit](CoolingFanRPMDropAudit/) | Flags cooling fans whose RPM has dropped enough to risk thermal runaway in enclosed electronics | Yes |

| [ProximitySensorBlindSpotAudit](ProximitySensorBlindSpotAudit/) | Flags proximity sensor arrays whose combined blind spot exceeds the safe coverage gap | Yes |

| [StepperMissedStepAudit](StepperMissedStepAudit/) | Flags stepper motor drives accumulating missed steps beyond the threshold that causes positional drift | Yes |

| [PneumaticLeakRateAudit](PneumaticLeakRateAudit/) | Flags pneumatic actuator circuits leaking pressure faster than the safe operating rate | Yes |

| [RobotPayloadSwayAudit](RobotPayloadSwayAudit/) | Flags carried payloads swaying with an amplitude that threatens manipulator or mobile base stability | Yes |

| [UltrasonicEchoDelayAudit](UltrasonicEchoDelayAudit/) | Flags ultrasonic ranging sensors whose echo delay exceeds the threshold for reliable obstacle detection | Yes |

| [GyroscopeBiasDriftAudit](GyroscopeBiasDriftAudit/) | Flags gyroscopes whose bias drift rate exceeds the level that orientation estimation can safely tolerate | Yes |

| [MagnetometerInterferenceAudit](MagnetometerInterferenceAudit/) | Flags magnetometers reading magnetic interference above the level that corrupts heading estimates | Yes |

| [RobotArmStictionAudit](RobotArmStictionAudit/) | Flags manipulator joints whose static friction (stiction) exceeds the level that degrades fine force control | Yes |

| [BeltTensionLossAudit](BeltTensionLossAudit/) | Flags drive belts that have lost more tension than the safe operating margin allows | Yes |

| [ForceControlOvershootAudit](ForceControlOvershootAudit/) | Flags force-controlled manipulation tasks whose commanded force overshoots the setpoint beyond a safe margin | Yes |

| [RobotOdometryDriftAudit](RobotOdometryDriftAudit/) | Flags wheel or leg odometry whose accumulated drift exceeds the threshold requiring relocalization | Yes |

| [WirelessChargingMisalignmentAudit](WirelessChargingMisalignmentAudit/) | Flags wireless charging docking attempts misaligned enough to drop charging efficiency below safe limits | Yes |

| [ActuatorBacklashAudit](ActuatorBacklashAudit/) | Flags geared actuators whose measured backlash exceeds the tolerance needed for precise positioning | Yes |

| [RobotFallDetectionLatencyAudit](RobotFallDetectionLatencyAudit/) | Flags fall-detection routines whose response latency exceeds the window needed to trigger protective action | Yes |

| [GripperFingerWearAudit](GripperFingerWearAudit/) | Flags gripper finger surfaces worn beyond the percentage considered safe for reliable grasp friction | Yes |

| [ControlLoopJitterAudit](ControlLoopJitterAudit/) | Flags real-time control loops whose timing jitter exceeds the margin needed for stable closed-loop control | Yes |

| [RobotArmResonanceProximityAudit](RobotArmResonanceProximityAudit/) | Flags manipulator trajectories commanding frequencies too close to a structural resonance mode | Yes |

| [VisualOdometryFeatureLossAudit](VisualOdometryFeatureLossAudit/) | Flags visual odometry pipelines losing tracked features at a rate that risks localization failure | Yes |

| [RobotArmCableSnagForceAudit](RobotArmCableSnagForceAudit/) | Flags onboard cable routing experiencing snag forces during motion that exceed the safe tension limit | Yes |

| [ThermalPasteAgingAudit](ThermalPasteAgingAudit/) | Flags onboard compute modules whose thermal interface resistance has increased enough to risk overheating | Yes |

| [EncoderResolutionMismatchAudit](EncoderResolutionMismatchAudit/) | Flags joint encoders whose effective resolution error exceeds the tolerance required by the control loop | Yes |

| [RobotGripperMisalignmentAudit](RobotGripperMisalignmentAudit/) | Flags gripper approach poses misaligned with the target object beyond the safe grasp tolerance | Yes |

| [ActuatorStartupSurgeAudit](ActuatorStartupSurgeAudit/) | Flags actuator startup current surges exceeding the limit the power supply or fuse is rated for | Yes |

| [RobotArmPayloadOscillationAudit](RobotArmPayloadOscillationAudit/) | Flags end-effector payload oscillation after a move whose amplitude exceeds the settling tolerance | Yes |

| [SafetyLightCurtainResponseAudit](SafetyLightCurtainResponseAudit/) | Flags safety light curtains whose measured response time exceeds the certified maximum | Yes |

| [RobotJointLubricantDegradationAudit](RobotJointLubricantDegradationAudit/) | Flags joint lubricant whose viscosity has degraded enough to risk increased wear and friction | Yes |

| [MultiRobotCollisionZoneOverlapAudit](MultiRobotCollisionZoneOverlapAudit/) | Flags shared workspace zones where multiple robots' planned motion volumes overlap beyond the safe margin | Yes |

| [RobotArmStaticFrictionAudit](RobotArmStaticFrictionAudit/) | Flags manipulator joints whose static friction torque exceeds the level that impairs low-force tasks | Yes |

| [RobotWirelessEstopDropoutAudit](RobotWirelessEstopDropoutAudit/) | Flags wireless emergency-stop links experiencing signal dropouts beyond the count considered safe | Yes |

| [RobotChargingDockAlignmentErrorAudit](RobotChargingDockAlignmentErrorAudit/) | Flags autonomous charging dock approaches whose alignment error exceeds the tolerance for a safe connection | Yes |

| [RobotArmJointPlayAudit](RobotArmJointPlayAudit/) | Flags manipulator joints whose mechanical play exceeds the tolerance needed for repeatable positioning | Yes |

## Getting started

Each agent lives in its own folder with an `agent.py` exposing an `audit()` function, a `README.md`, and a `tests/` directory. Clone the repo, `cd` into any agent's folder, and run:

```bash
python -m unittest discover -s tests
```
