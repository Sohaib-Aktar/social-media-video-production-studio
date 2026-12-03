/**
 * Reusable Component Interface Specifications & Manifest Types
 * Project: AI-Powered Tutorial Video Production Studio
 */

export interface ChapterItem {
  id: string;
  title: string;
  startFrame: number;
  durationInFrames: number;
}

export interface SubtitleCue {
  text: string;
  startFrame: number;
  durationInFrames: number;
  emphasis?: string;
}

export interface HeaderProps {
  seriesTag?: string;
  title: string;
  accentKeyword?: string;
  accentColor?: string;
  startFrame?: number;
  durationInFrames?: number;
  layout?: "vertical" | "landscape";
}

export interface ChapterNavProps {
  chapters: ChapterItem[];
  currentFrame: number;
  seriesWatermark?: string;
  layout?: "vertical" | "landscape";
}

export interface DatabaseCylinderProps {
  x: number;
  y: number;
  radiusX?: number;
  radiusY?: number;
  height?: number;
  diskCount?: number;
  label?: string;
  sublabel?: string;
  status?: "normal" | "active" | "write" | "failed" | "replica";
  startFrame?: number;
  pulse?: boolean;
}

export interface ServerRackProps {
  x: number;
  y: number;
  width?: number;
  height?: number;
  slotCount?: number;
  label?: string;
  status?: "idle" | "reading" | "writing" | "failed";
  startFrame?: number;
}

export interface CacheBoxProps {
  x: number;
  y: number;
  width?: number;
  height?: number;
  label?: string;
  status?: "hit" | "miss" | "idle";
  startFrame?: number;
}

export interface TableColumn {
  name: string;
  isPrimary?: boolean;
}

export interface IsometricTableProps {
  x: number;
  y: number;
  title: string;
  columns: TableColumn[];
  rows?: string[][];
  activeRowIndex?: number;
  startFrame?: number;
  badge?: string;
}

export interface DiskPageGridProps {
  x: number;
  y: number;
  gridSize?: number; // e.g. 4 for 4x4
  activePageIndex?: number;
  label?: string;
  metricText?: string;
  startFrame?: number;
  mode?: "random_io" | "sequential_wal";
}

export interface ConnectingLineProps {
  startX: number;
  startY: number;
  endX: number;
  endY: number;
  startFrame?: number;
  drawDuration?: number;
  lineStyle?: "solid" | "dashed";
  color?: string;
  arrow?: boolean;
  curve?: "straight" | "arc" | "orthogonal";
}

export interface TravelingPacketProps {
  startX: number;
  startY: number;
  endX: number;
  endY: number;
  startFrame: number;
  travelDuration?: number;
  color?: string;
  size?: number;
  pulseGlow?: boolean;
  curve?: "straight" | "arc" | "orthogonal";
}
