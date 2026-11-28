# STORYBOARD SPECIFICATION — How Database Indexing Works: B-Tree vs Hash

**Production ID:** `TUT-003-DB-INDEXING`  
**Total Scenes:** 5  
**Estimated Duration:** 95.41s  

---

## SCENE_01: Why Unindexed Queries Cripple Databases
- **Chapter:** Full Table Scan Bottleneck
- **Target Duration:** 21.4 seconds
- **Description:** Explains how searching an unindexed table forces sequential page reads from disk into memory.
- **Visual Directions:** Display an IsometricTable representing the users table, with an active scanner sequentially checking rows 1 by 1 across disk blocks with disk I/O warning indicator.
- **Diagram Component:** `IsometricTable`
- **Component Props:** `{"mode": "scan", "activeRowIndex": 2}`

## SCENE_02: Anatomy of a Balanced Search Tree
- **Chapter:** B-Tree Index Architecture
- **Target Duration:** 20.97 seconds
- **Description:** Shows the hierarchical structure of a B-Tree: Root node, branch pages, and sorted leaf pointers.
- **Visual Directions:** Render an animated 3D DiskPageGrid showing balanced B-Tree tiers: Root block at top, branch nodes in middle, and leaf pages pointing to data rows.
- **Diagram Component:** `DiskPageGrid`
- **Component Props:** `{"gridSize": 4, "activePageIndex": 5, "mode": "btree_levels"}`

## SCENE_03: O(log N) Traversal Path to Disk Pages
- **Chapter:** Traversing the B-Tree
- **Target Duration:** 19.68 seconds
- **Description:** Demonstrates binary search traversal through nodes reaching the exact page in 3-4 I/O reads.
- **Visual Directions:** Animated data packet descends from root node through matching branch node directly hitting the target leaf page on DiskPageGrid.
- **Diagram Component:** `DiskPageGrid`
- **Component Props:** `{"gridSize": 4, "activePageIndex": 10, "mode": "direct_hit"}`

## SCENE_04: Range Scans vs Instant Point Lookups
- **Chapter:** B-Tree vs Hash Index
- **Target Duration:** 16.68 seconds
- **Description:** Compares Hash Index O(1) equality lookup limitations with B-Tree sorted range capabilities.
- **Visual Directions:** Split visual comparing Hash Index key bucket mapping with B-Tree ordered range interval highlighting BETWEEN queries.
- **Diagram Component:** `IsometricTable`
- **Component Props:** `{"mode": "comparison", "activeRowIndex": 1}`

## SCENE_05: Indexing Best Practices & Write Overhead
- **Chapter:** Write Overhead & Best Practices
- **Target Duration:** 16.68 seconds
- **Description:** Covers write penalties during page splits and rules for indexing high-cardinality search columns.
- **Visual Directions:** DatabaseCylinder pulses orange showing write penalty overhead during INSERTs, paired with best practice guidelines.
- **Diagram Component:** `DatabaseCylinder`
- **Component Props:** `{"status": "write", "diskCount": 3}`

