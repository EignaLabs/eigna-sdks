#![forbid(unsafe_code)]

//! Official Rust SDK for Eigna (`eigna-sdk`).
//!
//! Provides REST client routing to `https://api.eigna.ai`, Bearer and
//! `X-Eigna-PQ-Auth` post-quantum proof-of-possession headers, automatic
//! `Idempotency-Key` UUID headers on mutating requests, bounded exponential
//! backoff retries, a `tokio-tungstenite` realtime client on
//! `wss://api.eigna.ai/v1/ws`, and generated Protobuf v3 schemas (`proto`)
//! compiled from `contracts/proto/eigna/v1/*.proto` via `buffa`.

use futures_util::{SinkExt, StreamExt};
use reqwest::{Client, Method, StatusCode};
use serde::{de::DeserializeOwned, Serialize};
use serde_json::Value;
use std::collections::BTreeMap;
use std::time::Duration;
use thiserror::Error;
use tokio::net::TcpStream;
use tokio_tungstenite::{
    connect_async,
    tungstenite::{client::IntoClientRequest, http::HeaderValue, Message},
    MaybeTlsStream, WebSocketStream,
};
use uuid::Uuid;

pub const DEFAULT_BASE_URL: &str = "https://api.eigna.ai";
pub const DEFAULT_WS_URL: &str = "wss://api.eigna.ai/v1/ws";

/// Auto-generated Protobuf v3 wire types compiled from
/// `contracts/proto/eigna/v1/*.proto` via `buffa-build` (with owned messages,
/// zero-copy views, and canonical proto3 JSON).
#[allow(clippy::all, dead_code, unused_imports)]
pub mod proto {
    include!(concat!(env!("OUT_DIR"), "/eigna.v1.mod.rs"));
}

/// Auto-generated OpenAPI 3.1 REST operation index and typed client bindings
/// compiled from `contracts/eigna-public-rest.openapi.json`.
#[allow(clippy::all, dead_code)]
pub mod operations {
    include!(concat!(env!("OUT_DIR"), "/openapi_operations.rs"));
}

/// Auto-generated AsyncAPI 3.0 WebSocket channel index and typed subscribe
/// helpers compiled from `contracts/eigna-realtime.asyncapi.json`.
#[allow(clippy::all, dead_code)]
pub mod channels {
    include!(concat!(env!("OUT_DIR"), "/asyncapi_channels.rs"));
}

pub use channels::{AsyncApiChannel, EignaRealtimeChannels, ASYNCAPI_CHANNELS};
pub use operations::{
    find_openapi_operation, EignaOperations, EignaOperationsClient, OpenApiOperation,
    OPENAPI_OPERATIONS,
};

#[derive(Debug, Default, Clone)]
pub struct OperationCallParams {
    pub path_params: BTreeMap<String, String>,
    pub query: Vec<(String, String)>,
    pub body: Option<Value>,
    pub idempotency_key: Option<String>,
}

/// Percent-encodes a URL path segment or query component according to RFC 3986
/// unreserved characters (`ALPHA / DIGIT / "-" / "." / "_" / "~"`).
pub fn percent_encode_component(input: &str) -> String {
    use std::fmt::Write as _;

    let mut out = String::with_capacity(input.len());
    for &b in input.as_bytes() {
        match b {
            b'A'..=b'Z' | b'a'..=b'z' | b'0'..=b'9' | b'-' | b'_' | b'.' | b'~' => {
                out.push(b as char);
            }
            _ => {
                let _ = write!(out, "%{b:02X}");
            }
        }
    }
    out
}

fn encode_path_segment(name: &str, value: &str) -> Result<String, EignaError> {
    if value.is_empty() || value == "." || value == ".." {
        return Err(EignaError::InvalidParameter(format!(
            "invalid path parameter {name}: must not be empty or dot-segment"
        )));
    }
    Ok(percent_encode_component(value))
}

pub fn resolve_operation_path(
    template: &str,
    path_params: &BTreeMap<String, String>,
) -> Result<String, EignaError> {
    let mut out = String::with_capacity(template.len() + 16);
    let mut rest = template;
    while let Some(start) = rest.find('{') {
        out.push_str(&rest[..start]);
        let after = &rest[start + 1..];
        let Some(end) = after.find('}') else {
            return Err(EignaError::InvalidParameter(format!(
                "unclosed path template parameter in {template}"
            )));
        };
        let key = &after[..end];
        let val = path_params.get(key).ok_or_else(|| {
            EignaError::InvalidParameter(format!("missing required path parameter: {key}"))
        })?;
        out.push_str(&encode_path_segment(key, val)?);
        rest = &after[end + 1..];
    }
    out.push_str(rest);
    Ok(out)
}

#[derive(Debug, Clone)]
pub struct EignaClientConfig {
    pub base_url: String,
    pub ws_url: String,
    pub bearer_token: Option<String>,
    pub pq_auth_header: Option<String>,
    pub max_retries: u32,
    pub retry_base_delay: Duration,
}

impl Default for EignaClientConfig {
    fn default() -> Self {
        Self {
            base_url: DEFAULT_BASE_URL.to_string(),
            ws_url: DEFAULT_WS_URL.to_string(),
            bearer_token: None,
            pq_auth_header: None,
            max_retries: 3,
            retry_base_delay: Duration::from_millis(250),
        }
    }
}

#[derive(Debug, Error)]
pub enum EignaError {
    #[error("HTTP transport error: {0}")]
    Transport(#[from] reqwest::Error),

    #[error("API error ({status}) [{code}]: {message}")]
    Api {
        status: u16,
        code: String,
        message: String,
        body: Option<Value>,
    },

    #[error("Failed to decode response JSON: {0}")]
    Decode(#[from] serde_json::Error),

    #[error("WebSocket error: {0}")]
    WebSocket(#[from] tokio_tungstenite::tungstenite::Error),

    #[error("Invalid parameter: {0}")]
    InvalidParameter(String),
}

pub struct EignaClient {
    http: Client,
    base_url: String,
    ws_url: String,
    bearer_token: Option<String>,
    pq_auth_header: Option<String>,
    max_retries: u32,
    retry_base_delay: Duration,
}

impl EignaClient {
    pub fn new(config: EignaClientConfig) -> Self {
        Self {
            http: Client::new(),
            base_url: config.base_url.trim_end_matches('/').to_string(),
            ws_url: config.ws_url,
            bearer_token: config.bearer_token,
            pq_auth_header: config.pq_auth_header,
            max_retries: config.max_retries,
            retry_base_delay: config.retry_base_delay,
        }
    }

    pub fn base_url(&self) -> &str {
        &self.base_url
    }

    pub fn ws_url(&self) -> &str {
        &self.ws_url
    }

    pub fn operations(&self) -> EignaOperations<'_> {
        EignaOperations::new(self)
    }

    pub async fn request<B, R>(
        &self,
        method: Method,
        path: &str,
        body: Option<&B>,
        idempotency_key: Option<String>,
    ) -> Result<R, EignaError>
    where
        B: Serialize + ?Sized,
        R: DeserializeOwned,
    {
        let normalized_path = if path.starts_with('/') {
            path.to_string()
        } else {
            format!("/{path}")
        };
        let url = format!("{}{}", self.base_url, normalized_path);
        let key = if is_mutating(&method) {
            Some(idempotency_key.unwrap_or_else(|| Uuid::new_v4().to_string()))
        } else {
            None
        };

        for attempt in 0..=self.max_retries {
            let mut req = self
                .http
                .request(method.clone(), &url)
                .header("Accept", "application/json");

            if let Some(ref token) = self.bearer_token {
                req = req.bearer_auth(token);
            }
            if let Some(ref pq_auth) = self.pq_auth_header {
                req = req.header("X-Eigna-PQ-Auth", pq_auth);
            }
            if let Some(ref idem) = key {
                req = req.header("Idempotency-Key", idem);
            }
            if let Some(payload) = body {
                req = req.json(payload);
            }

            match req.send().await {
                Ok(resp) => {
                    let status = resp.status();
                    let text = resp.text().await?;
                    if status.is_success() {
                        let parsed = serde_json::from_str::<R>(&text)?;
                        return Ok(parsed);
                    }

                    let parsed_body = serde_json::from_str::<Value>(&text).ok();
                    let code = parsed_body
                        .as_ref()
                        .and_then(|v| v.get("code").or_else(|| v.pointer("/error/code")))
                        .and_then(|v| v.as_str())
                        .map(String::from)
                        .unwrap_or_else(|| format!("http_{}", status.as_u16()));
                    let message = parsed_body
                        .as_ref()
                        .and_then(|v| v.get("message").or_else(|| v.pointer("/error/message")))
                        .and_then(|v| v.as_str())
                        .map(String::from)
                        .unwrap_or_else(|| {
                            status.canonical_reason().unwrap_or("API error").to_string()
                        });

                    if !is_retryable(status) || attempt == self.max_retries {
                        return Err(EignaError::Api {
                            status: status.as_u16(),
                            code,
                            message,
                            body: parsed_body,
                        });
                    }
                }
                Err(err) => {
                    if attempt == self.max_retries {
                        return Err(EignaError::Transport(err));
                    }
                }
            }

            let backoff = self.retry_base_delay.saturating_mul(1u32 << attempt);
            tokio::time::sleep(backoff).await;
        }

        unreachable!("retry loop always returns on final attempt")
    }

    pub async fn call_operation(
        &self,
        operation_id: &str,
        params: OperationCallParams,
    ) -> Result<Value, EignaError> {
        let op = find_openapi_operation(operation_id).ok_or_else(|| {
            EignaError::InvalidParameter(format!("unknown operationId: {operation_id}"))
        })?;
        let mut path = resolve_operation_path(op.path, &params.path_params)?;
        if !params.query.is_empty() {
            let query_str = params
                .query
                .iter()
                .map(|(k, v)| {
                    format!(
                        "{}={}",
                        percent_encode_component(k),
                        percent_encode_component(v)
                    )
                })
                .collect::<Vec<_>>()
                .join("&");
            path.push('?');
            path.push_str(&query_str);
        }
        let method = Method::from_bytes(op.method.as_bytes()).map_err(|e| {
            EignaError::InvalidParameter(format!("invalid HTTP method {}: {e}", op.method))
        })?;
        self.request(method, &path, params.body.as_ref(), params.idempotency_key)
            .await
    }

    pub async fn connect_realtime(&self) -> Result<EignaRealtimeClient, EignaError> {
        EignaRealtimeClient::connect(
            &self.ws_url,
            self.bearer_token.as_deref(),
            self.pq_auth_header.as_deref(),
        )
        .await
    }
}

#[derive(Debug, Clone, Serialize)]
pub struct RealtimeSubscribeFrame {
    #[serde(rename = "type")]
    pub frame_type: &'static str,
    pub channels: Vec<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub last_sequence: Option<u64>,
}

impl RealtimeSubscribeFrame {
    pub fn new(channels: Vec<String>, last_sequence: Option<u64>) -> Self {
        Self {
            frame_type: "session.subscribe",
            channels,
            last_sequence,
        }
    }
}

pub struct EignaRealtimeClient {
    ws: WebSocketStream<MaybeTlsStream<TcpStream>>,
}

impl EignaRealtimeClient {
    pub async fn connect(
        url: &str,
        bearer_token: Option<&str>,
        pq_auth_header: Option<&str>,
    ) -> Result<Self, EignaError> {
        let mut req = url.into_client_request()?;
        if let Some(token) = bearer_token {
            let value = HeaderValue::from_str(&format!("Bearer {token}")).map_err(|e| {
                EignaError::InvalidParameter(format!("invalid bearer token header: {e}"))
            })?;
            req.headers_mut().insert("Authorization", value);
        }
        if let Some(pq_auth) = pq_auth_header {
            let value = HeaderValue::from_str(pq_auth).map_err(|e| {
                EignaError::InvalidParameter(format!("invalid X-Eigna-PQ-Auth header: {e}"))
            })?;
            req.headers_mut().insert("X-Eigna-PQ-Auth", value);
        }
        let (ws, _) = connect_async(req).await?;
        Ok(Self { ws })
    }

    pub async fn subscribe(&mut self, frame: &RealtimeSubscribeFrame) -> Result<(), EignaError> {
        let payload = serde_json::to_string(frame)?;
        self.ws.send(Message::Text(payload.into())).await?;
        Ok(())
    }

    pub async fn subscribe_channel(
        &mut self,
        channel: AsyncApiChannel,
        last_sequence: Option<u64>,
    ) -> Result<(), EignaError> {
        let frame = RealtimeSubscribeFrame::new(vec![channel.as_str().to_string()], last_sequence);
        self.subscribe(&frame).await
    }

    pub fn channels(&mut self) -> EignaRealtimeChannels<'_> {
        EignaRealtimeChannels::new(self)
    }

    pub async fn next_json_frame(&mut self) -> Option<Result<Value, EignaError>> {
        while let Some(msg) = self.ws.next().await {
            match msg {
                Ok(Message::Text(txt)) => {
                    return Some(serde_json::from_str::<Value>(&txt).map_err(EignaError::from));
                }
                Ok(Message::Close(_)) => return None,
                Ok(_) => continue,
                Err(e) => return Some(Err(EignaError::from(e))),
            }
        }
        None
    }

    pub async fn close(mut self) -> Result<(), EignaError> {
        self.ws.close(None).await?;
        Ok(())
    }
}

fn is_mutating(method: &Method) -> bool {
    matches!(
        *method,
        Method::POST | Method::PUT | Method::PATCH | Method::DELETE
    )
}

fn is_retryable(status: StatusCode) -> bool {
    matches!(status.as_u16(), 408 | 429 | 500 | 502 | 503 | 504)
}

#[cfg(test)]
mod tests {
    use super::*;
    use tokio::io::{AsyncReadExt, AsyncWriteExt};
    use tokio::net::TcpListener;

    #[test]
    fn default_config_targets_eigna_api_and_ws() {
        let client = EignaClient::new(EignaClientConfig::default());
        assert_eq!(client.base_url(), "https://api.eigna.ai");
        assert_eq!(client.ws_url(), "wss://api.eigna.ai/v1/ws");
    }

    #[test]
    fn path_encoding_rejects_dot_segments_and_encodes_special_chars() {
        assert_eq!(
            percent_encode_component("dev/1?a=1&b=2#frag"),
            "dev%2F1%3Fa%3D1%26b%3D2%23frag"
        );
        assert!(encode_path_segment("device_id", ".").is_err());
        assert!(encode_path_segment("device_id", "..").is_err());
        assert!(encode_path_segment("device_id", "").is_err());

        let mut dot_params = BTreeMap::new();
        dot_params.insert("device_id".to_string(), "..".to_string());
        assert!(resolve_operation_path("/v1/devices/{device_id}/relay", &dot_params).is_err());
    }

    #[tokio::test]
    async fn rest_client_injects_bearer_pq_auth_idempotency_and_retries_503() {
        let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
        let addr = listener.local_addr().unwrap();

        let server = tokio::spawn(async move {
            let mut idem_keys = Vec::new();
            for attempt in 0..2 {
                let (mut socket, _) = listener.accept().await.unwrap();
                let mut buf = vec![0u8; 4096];
                let n = socket.read(&mut buf).await.unwrap();
                let req = String::from_utf8_lossy(&buf[..n]).to_string();
                let lower = req.to_ascii_lowercase();
                assert!(lower.contains("authorization: bearer eigna_tok_123"));
                assert!(lower.contains("x-eigna-pq-auth: eigna-pq-pop-v1 sig=test"));
                for line in req.lines() {
                    if line.to_ascii_lowercase().starts_with("idempotency-key:") {
                        idem_keys.push(line.split(':').nth(1).unwrap().trim().to_string());
                    }
                }
                let (status_line, body) = if attempt == 0 {
                    (
                        "HTTP/1.1 503 Service Unavailable",
                        r#"{"code":"unavailable","message":"try again"}"#,
                    )
                } else {
                    (
                        "HTTP/1.1 200 OK",
                        r#"{"id":"chatcmpl_1","object":"chat.completion"}"#,
                    )
                };
                let response = format!(
                    "{status_line}\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
                    body.len()
                );
                socket.write_all(response.as_bytes()).await.unwrap();
            }
            idem_keys
        });

        let client = EignaClient::new(EignaClientConfig {
            base_url: format!("http://{addr}"),
            bearer_token: Some("eigna_tok_123".to_string()),
            pq_auth_header: Some("eigna-pq-pop-v1 sig=test".to_string()),
            max_retries: 2,
            retry_base_delay: Duration::from_millis(5),
            ..Default::default()
        });

        let res = client
            .operations()
            .create_chat_completion(OperationCallParams {
                body: Some(serde_json::json!({
                    "model": "eigna://org/org-acme/model/acme-coding",
                    "messages": [{"role": "user", "content": "Hello"}]
                })),
                ..Default::default()
            })
            .await
            .expect("retry should succeed");

        assert_eq!(res["id"], "chatcmpl_1");
        let keys = server.await.unwrap();
        assert_eq!(keys.len(), 2);
        assert_eq!(keys[0], keys[1]);
    }

    #[tokio::test]
    async fn rest_client_does_not_retry_400_errors() {
        let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
        let addr = listener.local_addr().unwrap();

        let server = tokio::spawn(async move {
            let (mut socket, _) = listener.accept().await.unwrap();
            let mut buf = vec![0u8; 4096];
            let _ = socket.read(&mut buf).await.unwrap();
            let body = r#"{"code":"invalid_request","message":"missing model"}"#;
            let response = format!(
                "HTTP/1.1 400 Bad Request\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
                body.len()
            );
            socket.write_all(response.as_bytes()).await.unwrap();
        });

        let client = EignaClient::new(EignaClientConfig {
            base_url: format!("http://{addr}"),
            max_retries: 3,
            retry_base_delay: Duration::from_millis(5),
            ..Default::default()
        });

        let err = client
            .operations()
            .create_chat_completion(OperationCallParams::default())
            .await
            .expect_err("400 must not retry");
        match err {
            EignaError::Api { status, code, .. } => {
                assert_eq!(status, 400);
                assert_eq!(code, "invalid_request");
            }
            other => panic!("unexpected error variant: {other:?}"),
        }
        server.await.unwrap();
    }
}
