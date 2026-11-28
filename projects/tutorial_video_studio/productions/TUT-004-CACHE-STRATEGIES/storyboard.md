# STORYBOARD SPECIFICATION — Distributed Caching Strategies: Cache-Aside vs Write-Through

**Production ID:** `TUT-004-CACHE-STRATEGIES`  
**Total Scenes:** 5  
**Estimated Duration:** 78.67s  

---

## SCENE_01: The Database Overload Problem
- **Chapter:** Database Overload Problem
- **Target Duration:** 13.25 seconds
- **Description:** Shows read-heavy traffic saturating the primary relational database.
- **Visual Directions:** ClientServerFlow shows incoming client traffic flooding the primary DatabaseCylinder triggering red warning alerts.
- **Diagram Component:** `DatabaseCylinder`
- **Component Props:** `{"status": "failed", "diskCount": 3}`

## SCENE_02: Cache-Aside (Lazy Loading) Architecture
- **Chapter:** Cache-Aside Pattern
- **Target Duration:** 20.11 seconds
- **Description:** App checks cache first: on hit returns instantly; on miss queries DB and writes to cache.
- **Visual Directions:** Render CacheBox in center: Client queries CacheBox, green checkmark glow on hit, or red miss path querying DatabaseCylinder.
- **Diagram Component:** `CacheBox`
- **Component Props:** `{"status": "hit", "width": 120}`

## SCENE_03: Write-Through vs Write-Back Strategies
- **Chapter:** Write-Through & Write-Back
- **Target Duration:** 15.82 seconds
- **Description:** Explains synchronous dual write versus asynchronous delayed write-back to persistent storage.
- **Visual Directions:** ClientServerFlow renders write stream passing through CacheBox to DatabaseCylinder with synchronized pulse lines.
- **Diagram Component:** `ClientServerFlow`
- **Component Props:** `{"mode": "write", "activeRoute": "write_through"}`

## SCENE_04: Cache Invalidation & TTL Eviction
- **Chapter:** Cache Invalidation & TTL
- **Target Duration:** 14.1 seconds
- **Description:** Shows handling stale data with Time-To-Live timeouts and LRU eviction policies.
- **Visual Directions:** CacheBox displays ticking TTL timer bar and LRU queue evicting expired cache blocks.
- **Diagram Component:** `CacheBox`
- **Component Props:** `{"status": "miss", "width": 120}`

## SCENE_05: Production Distributed Caching Summary
- **Chapter:** Production Caching Architecture
- **Target Duration:** 15.39 seconds
- **Description:** Summarizes the speedup and durability achieved by shielding databases with a distributed cache.
- **Visual Directions:** ClientServerFlow renders complete architecture: App clients -> Redis Cluster -> Database with lightning badges and zero DB bottleneck.
- **Diagram Component:** `ClientServerFlow`
- **Component Props:** `{"mode": "cached_read", "activeRoute": "redis_cluster"}`

