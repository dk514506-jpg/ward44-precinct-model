export type MetricTopology =
  | 'diverging_split'
  | 'plurality_margin'
  | 'sequential_share'
  | 'directional_swing';

export type EpistemicStatus =
  | 'OFFICIAL'
  | 'UNOFFICIAL_2026'
  | 'LEGACY_2019'
  | 'ESTIMATE_ACS'
  | 'ESTIMATE_DERIVED';

export type RampId =
  | 'P1_diverging'
  | 'P2_plurality'
  | 'P3_sequential'
  | 'P4_swing_pos';

export interface CalloutSpec {
  id: string;
  wardPrecinct: number;
  anchorLonLat: [number, number];
  offsetPx: [number, number];
  headline: string;
  detail: string;
  sourceCitation: string;
}

export interface ContestSpec {
  id: string;
  label: string;
  shortLabel: string;
  group: string;
  sourceTable: string;
  column: string;
  sourceColumn?: string;
  leaderColumn?: string;
  marginColumn?: string;
  topology: MetricTopology;
  rampId: RampId;
  hinge?: number;
  breaks: number[];
  domainWindow: [number, number];
  unitSuffix: string;
  status: EpistemicStatus[];
  leaderHueMap?: Record<string, string>;
  excludedPrecincts?: Array<{ wardPrecinct: number; reason: string }>;
  caveatPrecincts?: Array<{ wardPrecinct: number; flag: string; note: string }>;
  editorialCallouts: CalloutSpec[];
  rug: Array<{ value: number; wardPrecinct: number }>;
  summary: { max: number; mean: number; median: number; min: number; n: number };
}

export interface ExploreTuple {
  activeContestId: string;
  zoomMode: 'ward' | 'parcel_xray';
}

export interface PublicLedgerAppState {
  activeContestId: string;
  activeContextLensId: string | null;
  parcelSubMode: 'class_bucket' | 'unit_band';
  compareContestId: string | null;
  scrubberYear: number;
  scrubberWindow: '1y' | '3y' | 'cumulative';
  showExpressPermits: boolean;
  hoveredPrecinctId: number | null;
  lockedPrecinctId: number | null;
  zoomMode: 'ward' | 'parcel_xray';
  railMode: 'story' | 'explore';
  railCollapsed: boolean;
  activeChapterId: 1 | 2 | 3 | 4;
  savedExploreTuple: ExploreTuple | null;
  splitPosition: number;
  splitMode: 'curtain' | 'toggle';
}

export type AppScale = 'ward' | 'precinct' | 'lot';
export type AppView = 'map' | 'dossier';

export const POI_CATEGORIES = [
  'cta_station',
  'park',
  'community_center',
  'grocery_store',
  'movie_theater',
  'game_hall',
  'live_music_venue',
] as const;
export type PoiCategory = (typeof POI_CATEGORIES)[number];

export const POI_LABELS: Record<PoiCategory, string> = {
  cta_station: 'CTA Stations',
  park: 'Parks',
  community_center: 'Community Centers & Libraries',
  grocery_store: 'Grocery Stores',
  movie_theater: 'Movie Theaters',
  game_hall: 'Game Halls',
  live_music_venue: 'Live Music Venues',
};

// V3 three-scale FSM state (WP4-2)
export interface V3AppState {
  scale: AppScale;
  view: AppView;
  activeContestId: string;
  lockedPrecinctId: string | null;
  selectedPin10: string | null;
  hoveredPrecinctId: number | null;
  poiVisibility: Record<PoiCategory, boolean>;
  parcelSubMode: 'class_bucket' | 'unit_band';
}

// Subset consumed by MapView
export interface MapViewState {
  scale: AppScale;
  activeContestId: string;
  lockedPrecinctId: string | null;
  selectedPin10: string | null;
  hoveredPrecinctId: number | null;
  poiVisibility: Record<PoiCategory, boolean>;
  parcelSubMode: 'class_bucket' | 'unit_band';
}

export interface TokenSurface {
  canvas: string;
  mapPaper: string;
  panel: string;
  hairline: string;
  inkPrimary: string;
  inkSecondary: string;
  water: string;
  outOfWardMask: string;
  outOfWardMaskOpacity: number;
  park: string;
  streetArterialCasing: string;
  streetLocal: string;
  transitRailPill: string;
}

export interface TokenChrome {
  activeFill: string;
  activeText: string;
  focusAccent: string;
  hoverOuter: string;
  hoverInner: string;
  lockedDimOpacity: number;
  skeleton: string;
  transitionMs: number;
}

export interface TokenStatus {
  unofficialInk: string;
  unofficialFill: string;
  unofficialBorder: string;
  winningMarginEmphasis?: string;
  unknownFill: string;
  unknownHatchStroke: string;
  outside4AFill: string;
}

export interface TokenRamps {
  P1_diverging: {
    topology: string;
    hinge: number;
    hingeTick: string;
    sideA: string[];
    sideB: string[];
  };
  P2_plurality: {
    topology: string;
    marginTiersPp: number[];
    candidates: Record<string, string[]>;
  };
  P3_sequential: { topology: string; stops: string[] };
  P4_swing_pos: { topology: string; stops: string[] };
}

export interface TokenContextLenses {
  permits: Record<string, string>;
  parcelClasses: Record<string, string>;
  unitBands: Record<string, string>;
  violations: Record<string, string>;
  _notes?: Record<string, string>;
}

export interface PublicLedgerTokens {
  version: string;
  surfaces: TokenSurface;
  chrome: TokenChrome;
  status: TokenStatus;
  politicalRamps: TokenRamps;
  contextLenses: TokenContextLenses;
  lineWeights: Record<string, number>;
  typography: Record<string, string[]>;
}
