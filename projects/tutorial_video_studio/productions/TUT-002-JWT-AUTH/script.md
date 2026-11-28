# TUTORIAL NARRATION SCRIPT
## How JWT Authentication Works Under the Hood

**Production ID:** `TUT-002-JWT-AUTH`  
**Series:** SYSTEM DESIGN & BACKEND ARCHITECTURE  
**Target Audience:** Software Engineers, Backend Developers, Full-Stack Architects  
**Estimated Narration Duration:** 121.25 seconds (~2m 1s)  
**Status:** APPROVED  

---

### Instructions for ElevenLabs Generation
1. Copy the text block below directly into ElevenLabs Text-to-Speech.
2. Select a clean, authoritative technical narrator voice (e.g., Adam, Marcus, or Rachel).
3. Generate speech and download as **MP3** or **WAV**.
4. Save the downloaded audio file into this production's audio directory as `narration_raw.mp3` or `narration_raw.wav`.

---

### Master Narration (Copy Entire Block for Single-File Generation):

```text
In traditional web architecture, authenticating users requires stateful sessions. Every time a user sends a request, your application servers must query a centralized database or shared Redis cache to verify the session ID. As traffic grows, this database becomes a massive scaling bottleneck.

JSON Web Tokens solve this problem by making authentication completely stateless. A JWT is a single string composed of three distinct parts separated by dots: the Header, the Payload, and the Cryptographic Signature.

The Header specifies the hashing algorithm, like HMAC-SHA256. The Payload contains identity claims such as the user ID, role, and expiration timestamp. Both sections are simply Base64Url encoded, meaning anyone can decode and read them.

To guarantee that the data cannot be forged, the server creates a Cryptographic Signature. It takes the encoded header, the encoded payload, and hashes them together using a secret key known only to the backend. The resulting token is returned to the client.

On subsequent requests, the client sends the token in the Authorization header. Now comes the magic: the server does not query the database. It simply re-computes the signature using its secret key. If the signature matches, the token is verified instantly in memory.

Because JWTs are self-contained and stateless, remember these golden rules: never store sensitive data like passwords inside the payload, always enforce short expiration times, use refresh token rotation, and transmit tokens strictly over HTTPS.

```

---

### Scene-by-Scene Narration (For Multi-File Generation):

#### [scene_01] Why Stateful Sessions Fail at Scale (19.25s)
**Narration (EN):**
> In traditional web architecture, authenticating users requires stateful sessions. Every time a user sends a request, your application servers must query a centralized database or shared Redis cache to verify the session ID. As traffic grows, this database becomes a massive scaling bottleneck.

**Narration (BN):**
> ঐতিহ্যবাহী ওয়েব আর্কিটেকচারে ব্যবহারকারী যাচাই করার জন্য সেশন ডেটা ডাটাবেজে সংরক্ষণ করতে হয়। প্রতিটি রিকোয়েস্টে সার্ভারকে ডাটাবেজ কোয়েরি করতে হয়, যা সিস্টেমে বড় ধরনের ট্র্যাফিক বাধার সৃষ্টি করে।

#### [scene_02] The Three Pieces of a JSON Web Token (18.0s)
**Narration (EN):**
> JSON Web Tokens solve this problem by making authentication completely stateless. A JWT is a single string composed of three distinct parts separated by dots: the Header, the Payload, and the Cryptographic Signature.

**Narration (BN):**
> JSON Web Token বা JWT এই সমস্যার সমাধান করে প্রমাণীকরণকে সম্পূর্ণ স্টেটলেস করে তোলে। একটি JWT তিনটি অংশ নিয়ে গঠিত: হেডার, পে-লোড এবং ক্রিপ্টোগ্রাফিক সিগনেচার।

#### [scene_03] Header & Payload Structure (20.0s)
**Narration (EN):**
> The Header specifies the hashing algorithm, like HMAC-SHA256. The Payload contains identity claims such as the user ID, role, and expiration timestamp. Both sections are simply Base64Url encoded, meaning anyone can decode and read them.

**Narration (BN):**
> হেডারে হ্যাশিং অ্যালগরিদম উল্লেখ থাকে যেমন HMAC-SHA256। পে-লোডে থাকে ইউজারের পরিচয়, রোল এবং মেয়াদের তথ্য। উভয় অংশই বেস-সিক্সটি-ফোর এনকোডেড, অর্থাৎ যে কেউ এগুলো পড়তে পারে।

#### [scene_04] Cryptographic Signing & Login Issuance (22.0s)
**Narration (EN):**
> To guarantee that the data cannot be forged, the server creates a Cryptographic Signature. It takes the encoded header, the encoded payload, and hashes them together using a secret key known only to the backend. The resulting token is returned to the client.

**Narration (BN):**
> ডেটা যাতে কেউ পরিবর্তন করতে না পারে সেজন্য সার্ভার একটি ক্রিপ্টোগ্রাফিক সিগনেচার তৈরি করে। ব্যাকএন্ডের সিক্রেট কী দিয়ে হেডার ও পে-লোড হ্যাশ করে ক্লায়েন্টকে টোকেন প্রদান করা হয়।

#### [scene_05] Stateless Local Verification Without Database (22.0s)
**Narration (EN):**
> On subsequent requests, the client sends the token in the Authorization header. Now comes the magic: the server does not query the database. It simply re-computes the signature using its secret key. If the signature matches, the token is verified instantly in memory.

**Narration (BN):**
> পরবর্তী রিকোয়েস্টে ক্লায়েন্ট অথরাইজেশন হেডারে টোকেন পাঠায়। সার্ভার কোনো ডাটাবেজ কোয়েরি ছাড়াই শুধু সিক্রেট কী দিয়ে সিগনেচার যাচাই করে মেমরিতে দ্রুত রিকোয়েস্ট অনুমোদন করে।

#### [scene_06] Security Architecture & Best Practices (20.0s)
**Narration (EN):**
> Because JWTs are self-contained and stateless, remember these golden rules: never store sensitive data like passwords inside the payload, always enforce short expiration times, use refresh token rotation, and transmit tokens strictly over HTTPS.

**Narration (BN):**
> যেহেতু JWT সম্পূর্ণ সেলফ-কন্টেইন্ড, তাই কিছু নিরাপত্তা নিয়ম মানা জরুরি: পে-লোডে কখনোই পাসওয়ার্ড রাখবেন না, সংক্ষিপ্ত মেয়াদ ব্যবহার করুন এবং সর্বদা HTTPS নিশ্চিত করুন।

