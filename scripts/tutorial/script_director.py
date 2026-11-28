"""
script_director.py — AI Script & Storyboard Director for Tutorial Video Studio
Project: AI-Powered Tutorial Video Production Studio
Studio: Social Media Video Production Studio

Accepts technical topics, reference documents, target audience, duration, and visual style.
Generates structured tutorial scripts, storyboards, and declarative scene manifests.
"""

import os
import sys
import json
import argparse
from typing import Dict, Any, List, Optional
from datetime import datetime

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUTORIAL_PROJECT_ROOT = os.path.join(WORKSPACE_ROOT, "projects", "tutorial_video_studio")
PRODUCTIONS_DIR = os.path.join(TUTORIAL_PROJECT_ROOT, "productions")


# Standard Speaking Rate: 140 words per minute (2.33 words/sec)
WORDS_PER_SECOND = 2.33


def calculate_estimated_duration(text: str) -> float:
    """Estimates speech duration in seconds based on clean word count."""
    words = [w for w in text.split() if w.strip()]
    if not words:
        return 0.0
    # Add a base pause of 0.8s for sentence boundary
    return round(len(words) / WORDS_PER_SECOND + 0.8, 2)


def generate_jwt_script(duration_seconds: int = 120, language: str = "en") -> Dict[str, Any]:
    """
    Generates a production-grade, technically accurate tutorial script
    explaining JSON Web Token (JWT) Authentication.
    """
    title = "How JWT Authentication Works Under the Hood"
    series = "SYSTEM DESIGN & BACKEND ARCHITECTURE"
    target_audience = "Software Engineers, Backend Developers, Full-Stack Architects"

    chapters = [
        {
            "id": "chap_01",
            "title": "The Problem with Sessions",
            "summary": "Stateful sessions vs stateless scaling challenges in distributed systems."
        },
        {
            "id": "chap_02",
            "title": "Anatomy of a JWT",
            "summary": "Deep dive into Header, Payload, and Cryptographic Signature."
        },
        {
            "id": "chap_03",
            "title": "Token Issuance & Login Flow",
            "summary": "User authentication, server signing with HMAC-SHA256, and client storage."
        },
        {
            "id": "chap_04",
            "title": "Stateless Verification & API Requests",
            "summary": "How backend servers verify signatures locally without querying the database."
        },
        {
            "id": "chap_05",
            "title": "Security Best Practices",
            "summary": "Expiry timestamps, token storage, and defense against token tampering."
        }
    ]

    scenes = [
        {
            "scene_id": "scene_01",
            "chapter_id": "chap_01",
            "chapter_title": "The Problem with Sessions",
            "title": "Why Stateful Sessions Fail at Scale",
            "description": "Explains how traditional session IDs force every server to query a shared database or Redis cache on every single request.",
            "visual_instruction": "Show multiple client devices sending requests into 3 server racks connected to a single bottleneck database cylinder with warning pulse.",
            "diagram_component": "ClientServerFlow",
            "diagram_props": {
                "activeRoute": "db_bottleneck",
                "status": "warning"
            },
            "narration": "In traditional web architecture, authenticating users requires stateful sessions. Every time a user sends a request, your application servers must query a centralized database or shared Redis cache to verify the session ID. As traffic grows, this database becomes a massive scaling bottleneck.",
            "narration_bn": "ঐতিহ্যবাহী ওয়েব আর্কিটেকচারে ব্যবহারকারী যাচাই করার জন্য সেশন ডেটা ডাটাবেজে সংরক্ষণ করতে হয়। প্রতিটি রিকোয়েস্টে সার্ভারকে ডাটাবেজ কোয়েরি করতে হয়, যা সিস্টেমে বড় ধরনের ট্র্যাফিক বাধার সৃষ্টি করে।",
            "min_duration": 18.0
        },
        {
            "scene_id": "scene_02",
            "chapter_id": "chap_02",
            "chapter_title": "Anatomy of a JWT",
            "title": "The Three Pieces of a JSON Web Token",
            "description": "Breaks down a JWT into Header, Payload, and Signature with color-coded 3D card layout.",
            "visual_instruction": "Display an animated 3D JWT token card separating into three distinct color-coded sections: Red for Header, Purple for Payload, and Green for Signature.",
            "diagram_component": "JwtTokenFlow",
            "diagram_props": {
                "mode": "breakdown",
                "highlight": "all"
            },
            "narration": "JSON Web Tokens solve this problem by making authentication completely stateless. A JWT is a single string composed of three distinct parts separated by dots: the Header, the Payload, and the Cryptographic Signature.",
            "narration_bn": "JSON Web Token বা JWT এই সমস্যার সমাধান করে প্রমাণীকরণকে সম্পূর্ণ স্টেটলেস করে তোলে। একটি JWT তিনটি অংশ নিয়ে গঠিত: হেডার, পে-লোড এবং ক্রিপ্টোগ্রাফিক সিগনেচার।",
            "min_duration": 18.0
        },
        {
            "scene_id": "scene_03",
            "chapter_id": "chap_02",
            "chapter_title": "Anatomy of a JWT",
            "title": "Header & Payload Structure",
            "description": "Details the JSON contents of the Header and claims inside the Payload.",
            "visual_instruction": "Zoom into the Header showing alg HS256 and type JWT, then into the Payload showing user claims like user_id, role admin, and expiry timestamp.",
            "diagram_component": "JwtTokenFlow",
            "diagram_props": {
                "mode": "decoded_json",
                "highlight": "payload"
            },
            "narration": "The Header specifies the hashing algorithm, like HMAC-SHA256. The Payload contains identity claims such as the user ID, role, and expiration timestamp. Both sections are simply Base64Url encoded, meaning anyone can decode and read them.",
            "narration_bn": "হেডারে হ্যাশিং অ্যালগরিদম উল্লেখ থাকে যেমন HMAC-SHA256। পে-লোডে থাকে ইউজারের পরিচয়, রোল এবং মেয়াদের তথ্য। উভয় অংশই বেস-সিক্সটি-ফোর এনকোডেড, অর্থাৎ যে কেউ এগুলো পড়তে পারে।",
            "min_duration": 20.0
        },
        {
            "scene_id": "scene_04",
            "chapter_id": "chap_03",
            "chapter_title": "Token Issuance & Login Flow",
            "title": "Cryptographic Signing & Login Issuance",
            "description": "Demonstrates how the server uses a secret key to sign the token on login.",
            "visual_instruction": "Client sends POST /login with credentials. Auth Server verifies user, combines Header and Payload with its private Secret Key, computes HMAC-SHA256, and returns the signed token.",
            "diagram_component": "ApiExchangeFlow",
            "diagram_props": {
                "step": "login_issuance",
                "highlightKey": True
            },
            "narration": "To guarantee that the data cannot be forged, the server creates a Cryptographic Signature. It takes the encoded header, the encoded payload, and hashes them together using a secret key known only to the backend. The resulting token is returned to the client.",
            "narration_bn": "ডেটা যাতে কেউ পরিবর্তন করতে না পারে সেজন্য সার্ভার একটি ক্রিপ্টোগ্রাফিক সিগনেচার তৈরি করে। ব্যাকএন্ডের সিক্রেট কী দিয়ে হেডার ও পে-লোড হ্যাশ করে ক্লায়েন্টকে টোকেন প্রদান করা হয়।",
            "min_duration": 22.0
        },
        {
            "scene_id": "scene_05",
            "chapter_id": "chap_04",
            "chapter_title": "Stateless Verification & API Requests",
            "title": "Stateless Local Verification Without Database",
            "description": "Shows client sending Bearer token and server verifying it instantly in memory.",
            "visual_instruction": "Client sends GET /api/data with Authorization Bearer header. Server extracts token, re-hashes Header and Payload with its Secret Key. Signatures match! Data returned with 0 DB queries.",
            "diagram_component": "ApiExchangeFlow",
            "diagram_props": {
                "step": "stateless_verification",
                "dbLookupRequired": False
            },
            "narration": "On subsequent requests, the client sends the token in the Authorization header. Now comes the magic: the server does not query the database. It simply re-computes the signature using its secret key. If the signature matches, the token is verified instantly in memory.",
            "narration_bn": "পরবর্তী রিকোয়েস্টে ক্লায়েন্ট অথরাইজেশন হেডারে টোকেন পাঠায়। সার্ভার কোনো ডাটাবেজ কোয়েরি ছাড়াই শুধু সিক্রেট কী দিয়ে সিগনেচার যাচাই করে মেমরিতে দ্রুত রিকোয়েস্ট অনুমোদন করে।",
            "min_duration": 22.0
        },
        {
            "scene_id": "scene_06",
            "chapter_id": "chap_05",
            "chapter_title": "Security Best Practices",
            "title": "Security Architecture & Best Practices",
            "description": "Key security rules: short expiry, refresh token rotation, and HTTPS.",
            "visual_instruction": "Display security checklist card: Never store sensitive passwords in payload, use short-lived access tokens, refresh token rotation, and always enforce HTTPS.",
            "diagram_component": "JwtTokenFlow",
            "diagram_props": {
                "mode": "security_checklist",
                "highlight": "security"
            },
            "narration": "Because JWTs are self-contained and stateless, remember these golden rules: never store sensitive data like passwords inside the payload, always enforce short expiration times, use refresh token rotation, and transmit tokens strictly over HTTPS.",
            "narration_bn": "যেহেতু JWT সম্পূর্ণ সেলফ-কন্টেইন্ড, তাই কিছু নিরাপত্তা নিয়ম মানা জরুরি: পে-লোডে কখনোই পাসওয়ার্ড রাখবেন না, সংক্ষিপ্ত মেয়াদ ব্যবহার করুন এবং সর্বদা HTTPS নিশ্চিত করুন।",
            "min_duration": 20.0
        }
    ]

    # Calculate scene durations based on speech word counts
    total_est = 0.0
    for sc in scenes:
        est = calculate_estimated_duration(sc["narration"])
        # Ensure it meets or exceeds min_duration
        final_d = max(est, sc.get("min_duration", 15.0))
        sc["estimated_duration_seconds"] = final_d
        total_est += final_d

    script_data = {
        "production_id": "TUT-002-JWT-AUTH",
        "title": title,
        "series": series,
        "target_audience": target_audience,
        "target_duration_seconds": duration_seconds,
        "estimated_total_duration_seconds": round(total_est, 2),
        "status": "APPROVED",
        "created_at": datetime.now().isoformat(),
        "language": language,
        "chapters": chapters,
        "scenes": scenes
    }

    return script_data


def export_script_files(script_data: Dict[str, Any], output_dir: str):
    """Exports script.json, script.md (with ElevenLabs copy-paste blocks), and storyboard.md."""
    os.makedirs(output_dir, exist_ok=True)

    # 1. Export script.json
    json_path = os.path.join(output_dir, "script.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(script_data, f, indent=2)

    # 2. Export script.md (Ready for ElevenLabs generation)
    md_path = os.path.join(output_dir, "script.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# TUTORIAL NARRATION SCRIPT\n")
        f.write(f"## {script_data['title']}\n\n")
        f.write(f"**Production ID:** `{script_data['production_id']}`  \n")
        f.write(f"**Series:** {script_data['series']}  \n")
        f.write(f"**Target Audience:** {script_data['target_audience']}  \n")
        f.write(f"**Estimated Narration Duration:** {script_data['estimated_total_duration_seconds']} seconds (~{int(script_data['estimated_total_duration_seconds'] // 60)}m {int(script_data['estimated_total_duration_seconds'] % 60)}s)  \n")
        f.write(f"**Status:** {script_data['status']}  \n\n")
        f.write("---\n\n")

        f.write("### Instructions for ElevenLabs Generation\n")
        f.write("1. Copy the text block below directly into ElevenLabs Text-to-Speech.\n")
        f.write("2. Select a clean, authoritative technical narrator voice (e.g., Adam, Marcus, or Rachel).\n")
        f.write("3. Generate speech and download as **MP3** or **WAV**.\n")
        f.write(f"4. Save the downloaded audio file into this production's audio directory as `narration_raw.mp3` or `narration_raw.wav`.\n\n")
        f.write("---\n\n")

        f.write("### Master Narration (Copy Entire Block for Single-File Generation):\n\n")
        f.write("```text\n")
        for sc in script_data["scenes"]:
            f.write(f"{sc['narration']}\n\n")
        f.write("```\n\n")
        f.write("---\n\n")

        f.write("### Scene-by-Scene Narration (For Multi-File Generation):\n\n")
        for sc in script_data["scenes"]:
            f.write(f"#### [{sc['scene_id']}] {sc['title']} ({sc['estimated_duration_seconds']}s)\n")
            f.write(f"**Narration (EN):**\n")
            f.write(f"> {sc['narration']}\n\n")
            if "narration_bn" in sc:
                f.write(f"**Narration (BN):**\n")
                f.write(f"> {sc['narration_bn']}\n\n")

    # 3. Export storyboard.md
    sb_path = os.path.join(output_dir, "storyboard.md")
    with open(sb_path, "w", encoding="utf-8") as f:
        f.write(f"# STORYBOARD SPECIFICATION — {script_data['title']}\n\n")
        f.write(f"**Production ID:** `{script_data['production_id']}`  \n")
        f.write(f"**Total Scenes:** {len(script_data['scenes'])}  \n")
        f.write(f"**Estimated Duration:** {script_data['estimated_total_duration_seconds']}s  \n\n")
        f.write("---\n\n")
        for sc in script_data["scenes"]:
            f.write(f"## {sc['scene_id'].upper()}: {sc['title']}\n")
            f.write(f"- **Chapter:** {sc['chapter_title']}\n")
            f.write(f"- **Target Duration:** {sc['estimated_duration_seconds']} seconds\n")
            f.write(f"- **Description:** {sc['description']}\n")
            f.write(f"- **Visual Directions:** {sc['visual_instruction']}\n")
            f.write(f"- **Diagram Component:** `{sc['diagram_component']}`\n")
            f.write(f"- **Component Props:** `{json.dumps(sc['diagram_props'])}`\n\n")

    print(f"[OK] Generated script and storyboard files in: {output_dir}")
    return json_path, md_path, sb_path


def generate_db_indexing_script(duration_seconds: int = 60, language: str = "en") -> Dict[str, Any]:
    """
    Generates a production-grade, technically accurate tutorial script
    explaining Database Indexing (B-Tree vs Hash).
    """
    title = "How Database Indexing Works: B-Tree vs Hash"
    series = "DATABASE INTERNALS & PERFORMANCE"
    target_audience = "Backend Developers, Database Architects, Software Engineers"

    chapters = [
        {
            "id": "chap_01",
            "title": "Full Table Scan Bottleneck",
            "summary": "Why unindexed database queries degrade performance as data grows."
        },
        {
            "id": "chap_02",
            "title": "B-Tree Index Architecture",
            "summary": "Anatomy of a B-Tree: Root node, branch pages, and leaf record pointers."
        },
        {
            "id": "chap_03",
            "title": "Traversing the B-Tree",
            "summary": "Logarithmic O(log N) lookup path versus linear O(N) page reads."
        },
        {
            "id": "chap_04",
            "title": "B-Tree vs Hash Index",
            "summary": "Comparing point query performance with range scans and ordering."
        },
        {
            "id": "chap_05",
            "title": "Write Overhead & Best Practices",
            "summary": "Index write penalty on INSERT/UPDATE and indexing strategies."
        }
    ]

    scenes = [
        {
            "scene_id": "scene_01",
            "chapter_id": "chap_01",
            "chapter_title": "Full Table Scan Bottleneck",
            "title": "Why Unindexed Queries Cripple Databases",
            "description": "Explains how searching an unindexed table forces sequential page reads from disk into memory.",
            "visual_instruction": "Display an IsometricTable representing the users table, with an active scanner sequentially checking rows 1 by 1 across disk blocks with disk I/O warning indicator.",
            "diagram_component": "IsometricTable",
            "diagram_props": {
                "mode": "scan",
                "activeRowIndex": 2
            },
            "narration": "When you execute a query on an unindexed table, the database must perform a full table scan. It sequentially reads every single page from disk into memory, checking each row one by one. On large tables with millions of records, this causes disk I/O saturation and unbearable latency.",
            "narration_bn": "একটি ইনডেক্সবিহীন টেবিলে কোয়েরি চালালে ডাটাবেজকে ফুল টেবিল স্ক্যান করতে হয়। এটি ডিস্ক থেকে প্রতিটি পেজ মেমরিতে পড়ে একটি একটি করে রো চেক করে, যা সিস্টেমে চরম ডিস্ক আই-ও এবং লেটেন্সি তৈরি করে।",
            "min_duration": 12.0
        },
        {
            "scene_id": "scene_02",
            "chapter_id": "chap_02",
            "chapter_title": "B-Tree Index Architecture",
            "title": "Anatomy of a Balanced Search Tree",
            "description": "Shows the hierarchical structure of a B-Tree: Root node, branch pages, and sorted leaf pointers.",
            "visual_instruction": "Render an animated 3D DiskPageGrid showing balanced B-Tree tiers: Root block at top, branch nodes in middle, and leaf pages pointing to data rows.",
            "diagram_component": "DiskPageGrid",
            "diagram_props": {
                "gridSize": 4,
                "activePageIndex": 5,
                "mode": "btree_levels"
            },
            "narration": "To eliminate full table scans, relational databases use B-Tree indexes. A B-Tree is a self-balancing search tree consisting of a root node, intermediate branch nodes, and leaf pages. The leaf pages store sorted index keys and pointers pointing directly to the exact disk location of the row.",
            "narration_bn": "ফুল টেবিল স্ক্যান এড়াতে রিলেশনাল ডাটাবেজ বি-ট্রি ইনডেক্স ব্যবহার করে। বি-ট্রি একটি সেলফ-ব্যালেন্সিং সার্চ ট্রি যাতে রুট নোড, ব্রাঞ্চ নোড এবং লিফ পেজ থাকে। লিফ পেজে সাজানো কি এবং ডিস্ক লোকেশন পয়েন্টার থাকে।",
            "min_duration": 13.0
        },
        {
            "scene_id": "scene_03",
            "chapter_id": "chap_03",
            "chapter_title": "Traversing the B-Tree",
            "title": "O(log N) Traversal Path to Disk Pages",
            "description": "Demonstrates binary search traversal through nodes reaching the exact page in 3-4 I/O reads.",
            "visual_instruction": "Animated data packet descends from root node through matching branch node directly hitting the target leaf page on DiskPageGrid.",
            "diagram_component": "DiskPageGrid",
            "diagram_props": {
                "gridSize": 4,
                "activePageIndex": 10,
                "mode": "direct_hit"
            },
            "narration": "When searching for an indexed record, the engine performs binary search at the root, follows the branch pointers, and lands on the exact leaf page in just three or four disk reads. This turns an O(N) sequential scan into lightning-fast O(log N) logarithmic lookup.",
            "narration_bn": "ইনডেক্স করা রেকর্ডে সার্চ করার সময় ইঞ্জিন রুটে বাইনারি সার্চ করে ব্রাঞ্চ পয়েন্টার ধরে মাত্র তিন-চারটি রিডে নির্দিষ্ট লিফ পেজে পৌঁছায়। ফলে O(N) স্ক্যান রূপান্তরিত হয় অতি দ্রুত O(log N) লুকেআপে।",
            "min_duration": 12.0
        },
        {
            "scene_id": "scene_04",
            "chapter_id": "chap_04",
            "chapter_title": "B-Tree vs Hash Index",
            "title": "Range Scans vs Instant Point Lookups",
            "description": "Compares Hash Index O(1) equality lookup limitations with B-Tree sorted range capabilities.",
            "visual_instruction": "Split visual comparing Hash Index key bucket mapping with B-Tree ordered range interval highlighting BETWEEN queries.",
            "diagram_component": "IsometricTable",
            "diagram_props": {
                "mode": "comparison",
                "activeRowIndex": 1
            },
            "narration": "While Hash indexes offer instant O(1) point lookups for exact equality, they cannot support range queries or ordering. B-Trees keep data sorted, making them the universal choice for range queries like BETWEEN, inequalities, and ORDER BY clauses.",
            "narration_bn": "হ্যাশ ইনডেক্স হুবহু মিলের জন্য O(1) পয়েন্ট লুকেআপ দিলেও রেঞ্জ কোয়েরি সমর্থন করতে পারে না। কিন্তু বি-ট্রি ডাটা সাজিয়ে রাখে, তাই BETWEEN ও ORDER BY এর মতো রেঞ্জ কোয়েরিতে এটি আদর্শ।",
            "min_duration": 12.0
        },
        {
            "scene_id": "scene_05",
            "chapter_id": "chap_05",
            "chapter_title": "Write Overhead & Best Practices",
            "title": "Indexing Best Practices & Write Overhead",
            "description": "Covers write penalties during page splits and rules for indexing high-cardinality search columns.",
            "visual_instruction": "DatabaseCylinder pulses orange showing write penalty overhead during INSERTs, paired with best practice guidelines.",
            "diagram_component": "DatabaseCylinder",
            "diagram_props": {
                "status": "write",
                "diskCount": 3
            },
            "narration": "However, indexes are not free. Every INSERT, UPDATE, or DELETE requires updating the tree and may trigger costly page splits. Index columns frequently used in WHERE clauses and foreign keys, but avoid indexing high-churn or low-cardinality columns.",
            "narration_bn": "তবে ইনডেক্স বিনামূল্যে পাওয়া যায় না। প্রতিটি INSERT বা UPDATE-এ ট্রি আপডেট ও পেজ স্প্লিট হতে পারে। তাই ঘন ঘন ব্যবহৃত WHERE ক্লজ ও ফরেন কি-তে ইনডেক্স করুন, অপ্রয়োজনীয় কলাম পরিহার করুন।",
            "min_duration": 11.0
        }
    ]

    total_est = 0.0
    for sc in scenes:
        est = calculate_estimated_duration(sc["narration"])
        final_d = max(est, sc.get("min_duration", 10.0))
        sc["estimated_duration_seconds"] = final_d
        total_est += final_d

    return {
        "production_id": "TUT-003-DB-INDEXING",
        "title": title,
        "series": series,
        "target_audience": target_audience,
        "target_duration_seconds": duration_seconds,
        "estimated_total_duration_seconds": round(total_est, 2),
        "status": "APPROVED",
        "created_at": datetime.now().isoformat(),
        "language": language,
        "chapters": chapters,
        "scenes": scenes
    }


def generate_caching_strategies_script(duration_seconds: int = 60, language: str = "en") -> Dict[str, Any]:
    """
    Generates a production-grade, technically accurate tutorial script
    explaining Distributed Caching Strategies (Cache-Aside vs Write-Through).
    """
    title = "Distributed Caching Strategies: Cache-Aside vs Write-Through"
    series = "DISTRIBUTED SYSTEMS & PERFORMANCE"
    target_audience = "Cloud Architects, Backend Engineers, Distributed Systems Designers"

    chapters = [
        {
            "id": "chap_01",
            "title": "Database Overload Problem",
            "summary": "Why repeated read queries saturate database connections and disk I/O."
        },
        {
            "id": "chap_02",
            "title": "Cache-Aside Pattern",
            "summary": "Application-managed lazy caching with cache hits and misses."
        },
        {
            "id": "chap_03",
            "title": "Write-Through & Write-Back",
            "summary": "Synchronous versus asynchronous write cache synchronization."
        },
        {
            "id": "chap_04",
            "title": "Cache Invalidation & TTL",
            "summary": "Preventing stale data with TTL expiration and LRU memory eviction."
        },
        {
            "id": "chap_05",
            "title": "Production Caching Architecture",
            "summary": "In-memory caching tiers delivering sub-millisecond responses at scale."
        }
    ]

    scenes = [
        {
            "scene_id": "scene_01",
            "chapter_id": "chap_01",
            "chapter_title": "Database Overload Problem",
            "title": "The Database Overload Problem",
            "description": "Shows read-heavy traffic saturating the primary relational database.",
            "visual_instruction": "ClientServerFlow shows incoming client traffic flooding the primary DatabaseCylinder triggering red warning alerts.",
            "diagram_component": "DatabaseCylinder",
            "diagram_props": {
                "status": "failed",
                "diskCount": 3
            },
            "narration": "In high-traffic systems, repeated read queries for the same data can easily overwhelm relational databases. Disk I/O bottlenecks and connection limits degrade response times and threaten complete system downtime.",
            "narration_bn": "উচ্চ ট্র্যাফিকের সিস্টেমে বারবার একই ডেটা কোয়েরি করলে ডাটাবেজ স্যাচুরেট হয়ে যায়। ডিস্ক আই-ও সমস্যা এবং কানেকশন লিমিট পুরো সিস্টেমকে ধীর করে ডাউনটাইমের ঝুঁকি তৈরি করে।",
            "min_duration": 11.0
        },
        {
            "scene_id": "scene_02",
            "chapter_id": "chap_02",
            "chapter_title": "Cache-Aside Pattern",
            "title": "Cache-Aside (Lazy Loading) Architecture",
            "description": "App checks cache first: on hit returns instantly; on miss queries DB and writes to cache.",
            "visual_instruction": "Render CacheBox in center: Client queries CacheBox, green checkmark glow on hit, or red miss path querying DatabaseCylinder.",
            "diagram_component": "CacheBox",
            "diagram_props": {
                "status": "hit",
                "width": 120
            },
            "narration": "The most popular strategy is Cache-Aside. The application first checks an in-memory cache like Redis. On a cache hit, data returns in sub-milliseconds. On a cache miss, the application reads from the database, writes the data to the cache, and returns it to the user.",
            "narration_bn": "সবচেয়ে জনপ্রিয় কৌশল হলো ক্যাশ-অ্যাসাইড। অ্যাপ্লিকেশন প্রথমে রেডিসের মতো ইন-মেমরি ক্যাশ চেক করে। ক্যাশ হিট হলে মিলি-সেকেন্ডে উত্তর ফেরে; মিস হলে ডাটাবেজ থেকে পড়ে ক্যাশে সংরক্ষণ করে।",
            "min_duration": 14.0
        },
        {
            "scene_id": "scene_03",
            "chapter_id": "chap_03",
            "chapter_title": "Write-Through & Write-Back",
            "title": "Write-Through vs Write-Back Strategies",
            "description": "Explains synchronous dual write versus asynchronous delayed write-back to persistent storage.",
            "visual_instruction": "ClientServerFlow renders write stream passing through CacheBox to DatabaseCylinder with synchronized pulse lines.",
            "diagram_component": "ClientServerFlow",
            "diagram_props": {
                "mode": "write",
                "activeRoute": "write_through"
            },
            "narration": "For write operations, Write-Through updates both the cache and the database synchronously, ensuring immediate consistency. In contrast, Write-Back writes only to the cache first and asynchronously syncs to the database in batches, maximizing write performance.",
            "narration_bn": "রাইট অপারেশনে রাইট-থ্রু কৌশল একই সাথে ক্যাশ ও ডাটাবেজে ডাটা লেখে তাৎক্ষণিক ধারাবাহিকতা নিশ্চিত করে। আর রাইট-ব্যাক প্রথমে কেবল ক্যাশে লিখে পরে ব্যাচ আকারে ডাটাবেজে পাঠায়।",
            "min_duration": 14.0
        },
        {
            "scene_id": "scene_04",
            "chapter_id": "chap_04",
            "chapter_title": "Cache Invalidation & TTL",
            "title": "Cache Invalidation & TTL Eviction",
            "description": "Shows handling stale data with Time-To-Live timeouts and LRU eviction policies.",
            "visual_instruction": "CacheBox displays ticking TTL timer bar and LRU queue evicting expired cache blocks.",
            "diagram_component": "CacheBox",
            "diagram_props": {
                "status": "miss",
                "width": 120
            },
            "narration": "Cache invalidation remains one of the hardest problems in computer science. Always configure Time-To-Live expiration headers and Least-Recently-Used eviction policies to guarantee stale data is cleaned up and memory never exhausts.",
            "narration_bn": "ক্যাশ ইনভ্যালিডেশন কম্পিউটার সায়েন্সের সবচেয়ে জটিল বিষয়গুলোর একটি। বাসি ডাটা দূর করতে এবং মেমরি পূর্ণ হওয়া রোধ করতে সর্বদা TTL এক্সপায়ারেশন এবং LRU পলিসি কনফিগার করুন।",
            "min_duration": 12.0
        },
        {
            "scene_id": "scene_05",
            "chapter_id": "chap_05",
            "chapter_title": "Production Caching Architecture",
            "title": "Production Distributed Caching Summary",
            "description": "Summarizes the speedup and durability achieved by shielding databases with a distributed cache.",
            "visual_instruction": "ClientServerFlow renders complete architecture: App clients -> Redis Cluster -> Database with lightning badges and zero DB bottleneck.",
            "diagram_component": "ClientServerFlow",
            "diagram_props": {
                "mode": "cached_read",
                "activeRoute": "redis_cluster"
            },
            "narration": "By pairing an in-memory caching tier with robust invalidation strategies, your backend can effortlessly handle millions of requests per second while keeping database load near zero. Design smart, cache wisely, and keep latency low.",
            "narration_bn": "ইন-মেমরি ক্যাশিং টিয়ারের সাথে নির্ভরযোগ্য ইনভ্যালিডেশন যুক্ত করে আপনার ব্যাকএন্ড ডাটাবেজের ওপর চাপ না ফেলে প্রতি সেকেন্ডে লাখ লাখ রিকোয়েস্ট সামলাতে পারে।",
            "min_duration": 11.0
        }
    ]

    total_est = 0.0
    for sc in scenes:
        est = calculate_estimated_duration(sc["narration"])
        final_d = max(est, sc.get("min_duration", 10.0))
        sc["estimated_duration_seconds"] = final_d
        total_est += final_d

    return {
        "production_id": "TUT-004-CACHE-STRATEGIES",
        "title": title,
        "series": series,
        "target_audience": target_audience,
        "target_duration_seconds": duration_seconds,
        "estimated_total_duration_seconds": round(total_est, 2),
        "status": "APPROVED",
        "created_at": datetime.now().isoformat(),
        "language": language,
        "chapters": chapters,
        "scenes": scenes
    }


def main():
    parser = argparse.ArgumentParser(description="AI Script & Storyboard Director")
    parser.add_argument("--topic", default="How JWT Authentication Works", help="Tutorial topic")
    parser.add_argument("--prod-id", default=None, help="Production ID (e.g. TUT-002-JWT-AUTH, TUT-003-DB-INDEXING, TUT-004-CACHE-STRATEGIES)")
    parser.add_argument("--duration", type=int, default=60, help="Target duration in seconds")
    parser.add_argument("--output-dir", default=None, help="Output directory for production")
    parser.add_argument("--lang", default="en", help="Language code (en, bn)")

    args = parser.parse_args()

    prod_id = args.prod_id
    if not prod_id:
        if "index" in args.topic.lower() or "b-tree" in args.topic.lower():
            prod_id = "TUT-003-DB-INDEXING"
        elif "cache" in args.topic.lower():
            prod_id = "TUT-004-CACHE-STRATEGIES"
        else:
            prod_id = "TUT-002-JWT-AUTH"

    target_dir = args.output_dir or os.path.join(PRODUCTIONS_DIR, prod_id)

    if prod_id == "TUT-003-DB-INDEXING":
        script_data = generate_db_indexing_script(duration_seconds=args.duration, language=args.lang)
    elif prod_id == "TUT-004-CACHE-STRATEGIES":
        script_data = generate_caching_strategies_script(duration_seconds=args.duration, language=args.lang)
    else:
        script_data = generate_jwt_script(duration_seconds=args.duration or 120, language=args.lang)

    export_script_files(script_data, target_dir)


if __name__ == "__main__":
    main()
