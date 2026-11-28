# STORYBOARD SPECIFICATION — How JWT Authentication Works Under the Hood

**Production ID:** `TUT-002-JWT-AUTH`  
**Total Scenes:** 6  
**Estimated Duration:** 121.25s  

---

## SCENE_01: Why Stateful Sessions Fail at Scale
- **Chapter:** The Problem with Sessions
- **Target Duration:** 19.25 seconds
- **Description:** Explains how traditional session IDs force every server to query a shared database or Redis cache on every single request.
- **Visual Directions:** Show multiple client devices sending requests into 3 server racks connected to a single bottleneck database cylinder with warning pulse.
- **Diagram Component:** `ClientServerFlow`
- **Component Props:** `{"activeRoute": "db_bottleneck", "status": "warning"}`

## SCENE_02: The Three Pieces of a JSON Web Token
- **Chapter:** Anatomy of a JWT
- **Target Duration:** 18.0 seconds
- **Description:** Breaks down a JWT into Header, Payload, and Signature with color-coded 3D card layout.
- **Visual Directions:** Display an animated 3D JWT token card separating into three distinct color-coded sections: Red for Header, Purple for Payload, and Green for Signature.
- **Diagram Component:** `JwtTokenFlow`
- **Component Props:** `{"mode": "breakdown", "highlight": "all"}`

## SCENE_03: Header & Payload Structure
- **Chapter:** Anatomy of a JWT
- **Target Duration:** 20.0 seconds
- **Description:** Details the JSON contents of the Header and claims inside the Payload.
- **Visual Directions:** Zoom into the Header showing alg HS256 and type JWT, then into the Payload showing user claims like user_id, role admin, and expiry timestamp.
- **Diagram Component:** `JwtTokenFlow`
- **Component Props:** `{"mode": "decoded_json", "highlight": "payload"}`

## SCENE_04: Cryptographic Signing & Login Issuance
- **Chapter:** Token Issuance & Login Flow
- **Target Duration:** 22.0 seconds
- **Description:** Demonstrates how the server uses a secret key to sign the token on login.
- **Visual Directions:** Client sends POST /login with credentials. Auth Server verifies user, combines Header and Payload with its private Secret Key, computes HMAC-SHA256, and returns the signed token.
- **Diagram Component:** `ApiExchangeFlow`
- **Component Props:** `{"step": "login_issuance", "highlightKey": true}`

## SCENE_05: Stateless Local Verification Without Database
- **Chapter:** Stateless Verification & API Requests
- **Target Duration:** 22.0 seconds
- **Description:** Shows client sending Bearer token and server verifying it instantly in memory.
- **Visual Directions:** Client sends GET /api/data with Authorization Bearer header. Server extracts token, re-hashes Header and Payload with its Secret Key. Signatures match! Data returned with 0 DB queries.
- **Diagram Component:** `ApiExchangeFlow`
- **Component Props:** `{"step": "stateless_verification", "dbLookupRequired": false}`

## SCENE_06: Security Architecture & Best Practices
- **Chapter:** Security Best Practices
- **Target Duration:** 20.0 seconds
- **Description:** Key security rules: short expiry, refresh token rotation, and HTTPS.
- **Visual Directions:** Display security checklist card: Never store sensitive passwords in payload, use short-lived access tokens, refresh token rotation, and always enforce HTTPS.
- **Diagram Component:** `JwtTokenFlow`
- **Component Props:** `{"mode": "security_checklist", "highlight": "security"}`

