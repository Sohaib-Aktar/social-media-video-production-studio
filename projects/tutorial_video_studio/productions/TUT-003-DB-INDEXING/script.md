# TUTORIAL NARRATION SCRIPT
## How Database Indexing Works: B-Tree vs Hash

**Production ID:** `TUT-003-DB-INDEXING`  
**Series:** DATABASE INTERNALS & PERFORMANCE  
**Target Audience:** Backend Developers, Database Architects, Software Engineers  
**Estimated Narration Duration:** 95.41 seconds (~1m 35s)  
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
When you execute a query on an unindexed table, the database must perform a full table scan. It sequentially reads every single page from disk into memory, checking each row one by one. On large tables with millions of records, this causes disk I/O saturation and unbearable latency.

To eliminate full table scans, relational databases use B-Tree indexes. A B-Tree is a self-balancing search tree consisting of a root node, intermediate branch nodes, and leaf pages. The leaf pages store sorted index keys and pointers pointing directly to the exact disk location of the row.

When searching for an indexed record, the engine performs binary search at the root, follows the branch pointers, and lands on the exact leaf page in just three or four disk reads. This turns an O(N) sequential scan into lightning-fast O(log N) logarithmic lookup.

While Hash indexes offer instant O(1) point lookups for exact equality, they cannot support range queries or ordering. B-Trees keep data sorted, making them the universal choice for range queries like BETWEEN, inequalities, and ORDER BY clauses.

However, indexes are not free. Every INSERT, UPDATE, or DELETE requires updating the tree and may trigger costly page splits. Index columns frequently used in WHERE clauses and foreign keys, but avoid indexing high-churn or low-cardinality columns.

```

---

### Scene-by-Scene Narration (For Multi-File Generation):

#### [scene_01] Why Unindexed Queries Cripple Databases (21.4s)
**Narration (EN):**
> When you execute a query on an unindexed table, the database must perform a full table scan. It sequentially reads every single page from disk into memory, checking each row one by one. On large tables with millions of records, this causes disk I/O saturation and unbearable latency.

**Narration (BN):**
> একটি ইনডেক্সবিহীন টেবিলে কোয়েরি চালালে ডাটাবেজকে ফুল টেবিল স্ক্যান করতে হয়। এটি ডিস্ক থেকে প্রতিটি পেজ মেমরিতে পড়ে একটি একটি করে রো চেক করে, যা সিস্টেমে চরম ডিস্ক আই-ও এবং লেটেন্সি তৈরি করে।

#### [scene_02] Anatomy of a Balanced Search Tree (20.97s)
**Narration (EN):**
> To eliminate full table scans, relational databases use B-Tree indexes. A B-Tree is a self-balancing search tree consisting of a root node, intermediate branch nodes, and leaf pages. The leaf pages store sorted index keys and pointers pointing directly to the exact disk location of the row.

**Narration (BN):**
> ফুল টেবিল স্ক্যান এড়াতে রিলেশনাল ডাটাবেজ বি-ট্রি ইনডেক্স ব্যবহার করে। বি-ট্রি একটি সেলফ-ব্যালেন্সিং সার্চ ট্রি যাতে রুট নোড, ব্রাঞ্চ নোড এবং লিফ পেজ থাকে। লিফ পেজে সাজানো কি এবং ডিস্ক লোকেশন পয়েন্টার থাকে।

#### [scene_03] O(log N) Traversal Path to Disk Pages (19.68s)
**Narration (EN):**
> When searching for an indexed record, the engine performs binary search at the root, follows the branch pointers, and lands on the exact leaf page in just three or four disk reads. This turns an O(N) sequential scan into lightning-fast O(log N) logarithmic lookup.

**Narration (BN):**
> ইনডেক্স করা রেকর্ডে সার্চ করার সময় ইঞ্জিন রুটে বাইনারি সার্চ করে ব্রাঞ্চ পয়েন্টার ধরে মাত্র তিন-চারটি রিডে নির্দিষ্ট লিফ পেজে পৌঁছায়। ফলে O(N) স্ক্যান রূপান্তরিত হয় অতি দ্রুত O(log N) লুকেআপে।

#### [scene_04] Range Scans vs Instant Point Lookups (16.68s)
**Narration (EN):**
> While Hash indexes offer instant O(1) point lookups for exact equality, they cannot support range queries or ordering. B-Trees keep data sorted, making them the universal choice for range queries like BETWEEN, inequalities, and ORDER BY clauses.

**Narration (BN):**
> হ্যাশ ইনডেক্স হুবহু মিলের জন্য O(1) পয়েন্ট লুকেআপ দিলেও রেঞ্জ কোয়েরি সমর্থন করতে পারে না। কিন্তু বি-ট্রি ডাটা সাজিয়ে রাখে, তাই BETWEEN ও ORDER BY এর মতো রেঞ্জ কোয়েরিতে এটি আদর্শ।

#### [scene_05] Indexing Best Practices & Write Overhead (16.68s)
**Narration (EN):**
> However, indexes are not free. Every INSERT, UPDATE, or DELETE requires updating the tree and may trigger costly page splits. Index columns frequently used in WHERE clauses and foreign keys, but avoid indexing high-churn or low-cardinality columns.

**Narration (BN):**
> তবে ইনডেক্স বিনামূল্যে পাওয়া যায় না। প্রতিটি INSERT বা UPDATE-এ ট্রি আপডেট ও পেজ স্প্লিট হতে পারে। তাই ঘন ঘন ব্যবহৃত WHERE ক্লজ ও ফরেন কি-তে ইনডেক্স করুন, অপ্রয়োজনীয় কলাম পরিহার করুন।

