// Auto-generated from contracts/eigna-realtime.asyncapi.json.
// Do not edit by hand. Regenerate with `node scripts/generate-ts-contracts.mjs`.

export const ASYNCAPI_CHANNELS = [
  "organization.events",
  "organization.events.device_relay_ready",
  "organization.events.gpu_machine_refused",
  "organization.events.gpu_machine_start",
  "organization.events.gpu_machine_stop",
  "organization.events.gpu_machine_switch",
  "organization.events.inference_progress",
  "organization.events.model_load",
  "organization.events.queue",
  "organization.events.token",
  "organization.events.training_run",
  "session.control.error",
  "session.control.heartbeat",
  "session.control.subscribe",
  "session.control.subscribe_ack",
] as const;

export type AsyncApiChannel = (typeof ASYNCAPI_CHANNELS)[number];

export interface AsyncApiChannelSpec {
  readonly address: string;
  readonly direction: "publish" | "subscribe";
  readonly eventType: string;
  readonly protoMessage: string;
  readonly messages: readonly string[];
}

export const ASYNCAPI_CHANNEL_SPECS: Record<AsyncApiChannel, AsyncApiChannelSpec> = {
  "organization.events": { address: "/v1/ws", direction: "subscribe", eventType: "event.envelope", protoMessage: "eigna.v1.EventEnvelope", messages: ["EventEnvelope"] },
  "organization.events.device_relay_ready": { address: "/v1/ws", direction: "subscribe", eventType: "device.relay.ready", protoMessage: "eigna.v1.DeviceRelayReadyEvent", messages: ["DeviceRelayReadyEvent"] },
  "organization.events.gpu_machine_refused": { address: "/v1/ws", direction: "subscribe", eventType: "gpu.machine.refused", protoMessage: "eigna.v1.GpuMachineRefusedEvent", messages: ["GpuMachineRefusedEvent"] },
  "organization.events.gpu_machine_start": { address: "/v1/ws", direction: "subscribe", eventType: "gpu.machine.start", protoMessage: "eigna.v1.GpuMachineStartEvent", messages: ["GpuMachineStartEvent"] },
  "organization.events.gpu_machine_stop": { address: "/v1/ws", direction: "subscribe", eventType: "gpu.machine.stop", protoMessage: "eigna.v1.GpuMachineStopEvent", messages: ["GpuMachineStopEvent"] },
  "organization.events.gpu_machine_switch": { address: "/v1/ws", direction: "subscribe", eventType: "gpu.machine.switch", protoMessage: "eigna.v1.GpuMachineSwitchEvent", messages: ["GpuMachineSwitchEvent"] },
  "organization.events.inference_progress": { address: "/v1/ws", direction: "subscribe", eventType: "inference.progress", protoMessage: "eigna.v1.InferenceProgressEvent", messages: ["InferenceProgressEvent"] },
  "organization.events.model_load": { address: "/v1/ws", direction: "subscribe", eventType: "model.load", protoMessage: "eigna.v1.ModelLoadEvent", messages: ["ModelLoadEvent"] },
  "organization.events.queue": { address: "/v1/ws", direction: "subscribe", eventType: "queue", protoMessage: "eigna.v1.QueueEvent", messages: ["QueueEvent"] },
  "organization.events.token": { address: "/v1/ws", direction: "subscribe", eventType: "token", protoMessage: "eigna.v1.TokenEvent", messages: ["TokenEvent"] },
  "organization.events.training_run": { address: "/v1/ws", direction: "subscribe", eventType: "training.run", protoMessage: "eigna.v1.TrainingRunEvent", messages: ["TrainingRunEvent"] },
  "session.control.error": { address: "/v1/ws", direction: "subscribe", eventType: "session.error", protoMessage: "eigna.v1.RealtimeError", messages: ["RealtimeError"] },
  "session.control.heartbeat": { address: "/v1/ws", direction: "subscribe", eventType: "session.heartbeat", protoMessage: "eigna.v1.RealtimeHeartbeat", messages: ["RealtimeHeartbeat"] },
  "session.control.subscribe": { address: "/v1/ws", direction: "publish", eventType: "session.subscribe", protoMessage: "eigna.v1.RealtimeSubscribeRequest", messages: ["RealtimeSubscribeRequest"] },
  "session.control.subscribe_ack": { address: "/v1/ws", direction: "subscribe", eventType: "session.subscribed", protoMessage: "eigna.v1.RealtimeSubscribeAck", messages: ["RealtimeSubscribeAck"] },
};

export interface RealtimeChannelSubscribeOptions {
  lastSequence?: number;
  onMessage?: (frame: unknown) => void;
}

export interface ChannelSubscriber {
  subscribeChannel(
    channel: AsyncApiChannel,
    options?: RealtimeChannelSubscribeOptions,
  ): () => void;
}

export class EignaRealtimeChannels {
  private readonly subscriber: ChannelSubscriber;

  constructor(subscriber: ChannelSubscriber) {
    this.subscriber = subscriber;
  }

  organizationEvents(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events", options);
  }

  organizationEventsDeviceRelayReady(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.device_relay_ready", options);
  }

  organizationEventsGpuMachineRefused(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.gpu_machine_refused", options);
  }

  organizationEventsGpuMachineStart(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.gpu_machine_start", options);
  }

  organizationEventsGpuMachineStop(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.gpu_machine_stop", options);
  }

  organizationEventsGpuMachineSwitch(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.gpu_machine_switch", options);
  }

  organizationEventsInferenceProgress(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.inference_progress", options);
  }

  organizationEventsModelLoad(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.model_load", options);
  }

  organizationEventsQueue(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.queue", options);
  }

  organizationEventsToken(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.token", options);
  }

  organizationEventsTrainingRun(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("organization.events.training_run", options);
  }

  sessionControlError(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("session.control.error", options);
  }

  sessionControlHeartbeat(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("session.control.heartbeat", options);
  }

  sessionControlSubscribe(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("session.control.subscribe", options);
  }

  sessionControlSubscribeAck(options: RealtimeChannelSubscribeOptions = {}): () => void {
    return this.subscriber.subscribeChannel("session.control.subscribe_ack", options);
  }

}
