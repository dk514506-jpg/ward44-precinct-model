import React, { useState, useEffect, useCallback, useMemo, useRef } from 'react';
import MapView from './MapView';
import {
  loadTokens,
  getTokens,
  contestColor,
  contestGeometryEra,
  formatMetric,
  isTopCodedIncome,
  unitBandTokenKey,
} from './tokens';
import type { ContestSpec, PublicLedgerAppState, PublicLedgerTokens, ExploreTuple } from './types';

declare global {
  interface Window {
    __PUBLIC_LEDGER?: {
      precinctsRendered: number;
      activeContestId: string;
      activeContextLensId: string | null;
      tokenVersion: string;
    };
    __PUBLIC_LEDGER_MAP?: any;
  }
}

const GROUP_LABELS: Record<string, string> = {
  '2026_primary': '2026 Primary',
  '2024_general': '2024 General',
  '2023_municipal': '2023 Municipal',
  'legacy_2019': 'Legacy 2019',
  'swing': 'Swing',
  'acs_context': 'ACS Context',
};

const LEGEND_SOURCE_LABELS: Record<string, string> = {
  'tables/w44_acs_precincts.csv': 'ACS 5-Year Precinct Estimates',
  'tables/w44_precinct_master.csv': 'Chicago Board of Election Commissioners',
  'tables/w44_schoolboard_4a_precincts.csv':
    'Chicago Board of Election Commissioners (4A)',
  'tables/swing_bch_to_surcharge.csv':
    'Derived Swing (2024 BCH → 2026 Surcharge)',
};

function legendSourceLabel(sourceTable: string): string {
  return LEGEND_SOURCE_LABELS[sourceTable] ?? sourceTable;
}

interface ChapterSpec {
  id: 1 | 2 | 3 | 4;
  eyebrow: string;
  title: string;
  contestId: string;
  lens: string | null;
  parcelSubMode: 'class_bucket' | 'unit_band';
  zoomMode: 'ward' | 'parcel_xray';
  evidence: Array<{ label: string; value: string }>;
  citedPrecincts: number[];
  argument: string;
}

const CHAPTERS: ChapterSpec[] = [
  {
    id: 1,
    eyebrow: 'Chapter 1',
    title: 'The Frame',
    contestId: 'acs_renter_share',
    lens: null,
    parcelSubMode: 'class_bucket',
    zoomMode: 'ward',
    evidence: [
      { label: 'Precinct 44002 median income', value: '$250,001 (ACS top-coded)' },
      { label: 'Precinct 44005 renter share', value: '83.49%' },
    ],
    citedPrecincts: [44002, 44005],
    argument:
      'Ward 44 is not one housing market. It is a lakefront of top-coded incomes pressed against a renter-majority corridor. Any single average dissolves that split.',
  },
  {
    id: 2,
    eyebrow: 'Chapter 2',
    title: 'Land & Tax Parcels Over Precincts',
    contestId: 'acs_median_income',
    lens: 'parcel_fabric',
    parcelSubMode: 'unit_band',
    zoomMode: 'parcel_xray',
    evidence: [
      { label: 'Precinct 44001 / 44017 income', value: '$74,003' },
      { label: 'Precinct 44002 income', value: '$250,001' },
      { label: 'UNKNOWN unit band', value: '2,736 parcels (52.3%)' },
    ],
    citedPrecincts: [44001, 44002, 44017],
    argument:
      'Half of the parcel fabric carries no reliable unit count. The 2,736 UNKNOWN parcels are drawn hatched, not guessed. The map leaves the gap visible.',
  },
  {
    id: 3,
    eyebrow: 'Chapter 3',
    title: 'Permits & ACS Churn',
    contestId: 'acs_renter_share',
    lens: 'permits',
    parcelSubMode: 'class_bucket',
    zoomMode: 'ward',
    evidence: [
      { label: 'Permits emitted 2010–2026', value: '15,690' },
      { label: 'Peak → latest year', value: '1,167 (2016) → 617 (2026)' },
      { label: '44007 / 44003 renter share', value: '88.12% vs 37.55%' },
    ],
    citedPrecincts: [44007, 44003],
    argument:
      'Permit volume peaked in 2016 and has fallen by nearly half. Churn is not uniform; it concentrates where tenancy is highest.',
  },
  {
    id: 4,
    eyebrow: 'Chapter 4',
    title: '2019–2026 Electoral & Swing Arc',
    contestId: 'swing_bch_to_surcharge',
    lens: null,
    parcelSubMode: 'class_bucket',
    zoomMode: 'ward',
    evidence: [
      { label: '44004 swing toward surcharge', value: '+39.05 pp' },
      { label: '44004 schoolboard 4A margin', value: '0.43 pp (near-tie)' },
      { label: '44008 2026 turnout', value: '165.76% (registration anomaly)' },
    ],
    citedPrecincts: [44004, 44008],
    argument:
      'Between the 2019 legacy results and the 2026 primary, the ward moved. The swing is real, and the recut boundary of 2025 makes two precincts approximate.',
  },
];

export default function App() {
  const [tokens, setTokens] = useState<PublicLedgerTokens | null>(null);
  const [contests, setContests] = useState<ContestSpec[]>([]);
  const [precinctsRaw, setPrecinctsRaw] = useState<any>(null);
  const [outOfWardMask, setOutOfWardMask] = useState<any>(null);
  const [water, setWater] = useState<any>(null);
  const [wardBoundary, setWardBoundary] = useState<any>(null);
  const [permits, setPermits] = useState<any>(null);
  const [transit, setTransit] = useState<any>(null);
  const [provenance, setProvenance] = useState<any>(null);
  const [ready, setReady] = useState(false);

  const [state, setState] = useState<PublicLedgerAppState>({
    activeContestId: 'schoolboard_4a',
    activeContextLensId: null,
    parcelSubMode: 'class_bucket',
    compareContestId: null,
    scrubberYear: 2026,
    scrubberWindow: '1y',
    showExpressPermits: false,
    hoveredPrecinctId: null,
    lockedPrecinctId: null,
    zoomMode: 'ward',
    railMode: 'story',
    railCollapsed: false,
    activeChapterId: 1,
    savedExploreTuple: null,
    splitPosition: 0.5,
    splitMode: 'curtain',
  });

  const onStateChange = useCallback(
    (
      patch:
        | Partial<PublicLedgerAppState>
        | ((prev: PublicLedgerAppState) => Partial<PublicLedgerAppState>)
    ) => {
      setState((prev) => ({
        ...prev,
        ...(typeof patch === 'function' ? patch(prev) : patch),
      }));
    },
    []
  );

  useEffect(() => {
    (async () => {
      const tok = await loadTokens();
      setTokens(tok);
      const [contestsRes, precinctsRes, permitsRes, transitRes, provRes, geoRes] =
        await Promise.all([
          fetch('./data/contests.json').then((r) => r.json()),
          fetch('./data/precincts.geojson').then((r) => r.json()),
          fetch('./data/permits-2010-2026.geojson').then((r) => r.json()),
          fetch('./data/transit.geojson').then((r) => r.json()),
          fetch('./data/provenance-manifest.json').then((r) => r.json()),
          import('./generated-geo.json'),
        ]);
      setContests(contestsRes.contests);
      setPrecinctsRaw(precinctsRes);
      setPermits(permitsRes);
      setTransit(transitRes);
      setProvenance(provRes);
      setOutOfWardMask((geoRes as any).outOfWardMask);
      setWater((geoRes as any).water);
      setWardBoundary((geoRes as any).wardBoundary);
      setReady(true);
    })();
  }, []);

  useEffect(() => {
    if (!ready || !tokens) return;
    window.__PUBLIC_LEDGER = {
      precinctsRendered: precinctsRaw?.features?.length ?? 0,
      activeContestId: state.activeContestId,
      activeContextLensId: state.activeContextLensId,
      tokenVersion: tokens.version,
    };
  }, [ready, tokens, state.activeContestId, state.activeContextLensId, precinctsRaw]);

  // Escape unlock
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape' && state.lockedPrecinctId !== null) {
        onStateChange({ lockedPrecinctId: null });
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [state.lockedPrecinctId, onStateChange]);

  const activeContest = useMemo(
    () => contests.find((c) => c.id === state.activeContestId),
    [contests, state.activeContestId]
  );
  const compareContest = useMemo(
    () => contests.find((c) => c.id === state.compareContestId),
    [contests, state.compareContestId]
  );

  if (!ready || !tokens || !activeContest) {
    return (
      <div className="loading-screen">
        <div className="loading-skeleton" />
        <p>Loading The Public Ledger…</p>
      </div>
    );
  }

  const applyChapter = (ch: ChapterSpec) => {
    onStateChange({
      railMode: 'story',
      activeChapterId: ch.id,
      activeContestId: ch.contestId,
      activeContextLensId: ch.lens,
      parcelSubMode: ch.parcelSubMode,
      zoomMode: ch.zoomMode,
    });
  };

  const enterExplore = () => {
    onStateChange({
      railMode: 'explore',
      savedExploreTuple: {
        activeContestId: state.activeContestId,
        zoomMode: state.zoomMode,
      },
    });
  };

  const exitExplore = () => {
    const ch = CHAPTERS.find((c) => c.id === state.activeChapterId) ?? CHAPTERS[0];
    onStateChange({
      railMode: 'story',
      activeContestId: ch.contestId,
      activeContextLensId: ch.lens,
      parcelSubMode: ch.parcelSubMode,
      zoomMode: ch.zoomMode,
      savedExploreTuple: null,
    });
  };

  const chapter = CHAPTERS.find((c) => c.id === state.activeChapterId) ?? CHAPTERS[0];
  const crossRecut = !!(compareContest &&
    contestGeometryEra(activeContest) !== contestGeometryEra(compareContest));

  return (
    <div className="app-root">
      <a className="skip-link" href="#map-region">Skip to map</a>
      {activeContest.status.includes('UNOFFICIAL_2026') && (
        <UnofficialRibbon tokens={tokens} />
      )}
      <header className="app-header">
        <div className="header-left">
          <h1 className="header-title">The Public Ledger</h1>
          <span className="header-subtitle">Ward 44 · Chicago</span>
        </div>
        <ContestSwitcher
          contests={contests}
          activeId={state.activeContestId}
          onSelect={(id) => onStateChange({ activeContestId: id, compareContestId: null })}
        />
        <div className="header-announcer" aria-live="polite">
          {activeContest.label}
        </div>
      </header>

      <div className="main-content">
        <aside className={`story-rail ${state.railCollapsed ? 'collapsed' : ''}`}>
          <div className="rail-header">
            <div className="rail-tabs" role="tablist" aria-label="Rail mode">
              <button
                role="tab"
                aria-selected={state.railMode === 'story'}
                className={`rail-tab ${state.railMode === 'story' ? 'active' : ''}`}
                onClick={() => onStateChange({ railMode: 'story' })}
              >
                Story
              </button>
              <button
                role="tab"
                aria-selected={state.railMode === 'explore'}
                className={`rail-tab ${state.railMode === 'explore' ? 'active' : ''}`}
                onClick={enterExplore}
              >
                Explore
              </button>
            </div>
            <button
              className="rail-collapse"
              aria-label={state.railCollapsed ? 'Expand rail' : 'Collapse rail'}
              aria-expanded={!state.railCollapsed}
              onClick={() => onStateChange({ railCollapsed: !state.railCollapsed })}
            >
              {state.railCollapsed ? '›' : '‹'}
            </button>
          </div>

          {!state.railCollapsed && state.railMode === 'story' && (
            <div className="rail-body">
              <div className="chapter-nav">
                {CHAPTERS.map((c) => (
                  <button
                    key={c.id}
                    className={`chapter-dot ${c.id === state.activeChapterId ? 'active' : ''}`}
                    aria-label={c.title}
                    onClick={() => applyChapter(c)}
                  >
                    {c.id}
                  </button>
                ))}
              </div>
              <div className="chapter-card">
                <div className="chapter-eyebrow">{chapter.eyebrow}</div>
                <h2 className="chapter-title">{chapter.title}</h2>
                <div className="evidence-card">
                  <div className="evidence-eyebrow">Layer A / B — Evidence</div>
                  {chapter.evidence.map((ev) => (
                    <div key={ev.label} className="evidence-row">
                      <span className="evidence-label">{ev.label}</span>
                      <span className="evidence-value tabular-nums">{ev.value}</span>
                    </div>
                  ))}
                  <div className="evidence-chips">
                    {chapter.citedPrecincts.map((wp) => (
                      <button
                        key={wp}
                        className="precinct-chip"
                        onClick={() => onStateChange({ lockedPrecinctId: wp })}
                      >
                        {String(wp).slice(2)}
                      </button>
                    ))}
                  </div>
                  <ProvenanceFooter contest={activeContest} provenance={provenance} />
                </div>
                <div className="argument-card">
                  <div className="argument-eyebrow">ARGUMENT — NOT A DATA SERIES</div>
                  <p className="argument-body">{chapter.argument}</p>
                </div>
                <div className="chapter-actions">
                  <button className="rail-action" onClick={() => {
                    const idx = CHAPTERS.findIndex((c) => c.id === chapter.id);
                    applyChapter(CHAPTERS[(idx + 1) % CHAPTERS.length]);
                  }}>
                    Next chapter →
                  </button>
                </div>
              </div>
            </div>
          )}

          {!state.railCollapsed && state.railMode === 'explore' && (
            <div className="rail-body">
              <div className="explore-card">
                <div className="chapter-eyebrow">Explore Mode</div>
                <p className="explore-note">
                  Free navigation across all 12 contests and lenses.
                </p>
                <SplitCompareControl
                  state={state}
                  onStateChange={onStateChange}
                  contests={contests}
                />
                <button className="rail-action" onClick={exitExplore}>
                  ← Return to story
                </button>
              </div>
            </div>
          )}
        </aside>

        <div className="content-column">
          <div className="map-area" id="map-region" role="region" aria-label="Ward 44 map">
            <MapView
              precinctsRaw={precinctsRaw}
              outOfWardMask={outOfWardMask}
              water={water}
              wardBoundary={wardBoundary}
              permits={permits}
              transit={transit}
              contests={contests}
              state={state}
              onStateChange={onStateChange}
              onMapReady={(m) => { window.__PUBLIC_LEDGER_MAP = m; }}
            />
            <MapAnnotations contest={activeContest} locked={state.lockedPrecinctId !== null} />
            {state.lockedPrecinctId === null && state.railMode === 'explore' && (
              <ContextLensPanel
                state={state}
                onStateChange={onStateChange}
                tokens={tokens}
              />
            )}
            {state.lockedPrecinctId !== null && (
              <PrecinctDossier
                precinctId={state.lockedPrecinctId}
                contest={activeContest}
                compareContest={compareContest}
                precinctsRaw={precinctsRaw}
                onStateChange={onStateChange}
                tokens={tokens}
              />
            )}
            {state.compareContestId && compareContest && (
              <SplitCompareCurtain
                state={state}
                onStateChange={onStateChange}
                crossRecut={crossRecut}
              />
            )}
          </div>

          <Legend
            contest={activeContest}
            compareContest={compareContest}
            provenance={provenance}
            tokens={tokens}
            state={state}
            onStateChange={onStateChange}
            contests={contests}
          />
        </div>
      </div>
    </div>
  );
}

function UnofficialRibbon({ tokens }: { tokens: PublicLedgerTokens }) {
  return (
    <div
      className="unofficial-ribbon"
      style={{
        background: tokens.status.unofficialFill,
        color: tokens.status.unofficialInk,
        borderBottom: `2px solid ${tokens.status.unofficialBorder}`,
      }}
    >
      <span className="ribbon-badge">UNOFFICIAL 2026</span>
      <span className="ribbon-detail">
        Results are unofficial and subject to certification by the Chicago Board of
        Election Commissioners.
      </span>
    </div>
  );
}

function ContestSwitcher({
  contests,
  activeId,
  onSelect,
}: {
  contests: ContestSpec[];
  activeId: string;
  onSelect: (id: string) => void;
}) {
  const groups = useMemo(() => {
    const g: Record<string, ContestSpec[]> = {};
    for (const c of contests) {
      if (!g[c.group]) g[c.group] = [];
      g[c.group].push(c);
    }
    return g;
  }, [contests]);

  return (
    <nav className="contest-switcher" aria-label="Contests">
      {Object.entries(groups).map(([group, items]) => (
        <div key={group} className="contest-group">
          <span className="contest-group-label">{GROUP_LABELS[group] ?? group}</span>
          <div className="contest-group-items">
            {items.map((c) => (
              <button
                key={c.id}
                className={`contest-btn ${c.id === activeId ? 'active' : ''}`}
                aria-pressed={c.id === activeId}
                onClick={() => onSelect(c.id)}
                title={c.label}
              >
                {c.shortLabel}
              </button>
            ))}
          </div>
        </div>
      ))}
    </nav>
  );
}

function MapAnnotations({ contest, locked }: { contest: ContestSpec; locked: boolean }) {
  const callouts = contest.editorialCallouts ?? [];
  if (locked) return <div className="map-annotations" />;
  return (
    <div className="map-annotations">
      {callouts.map((co) => (
        <div key={co.id} className="map-callout">
          <div className="callout-headline">{co.headline}</div>
          <div className="callout-detail">{co.detail}</div>
          <div className="callout-citation">{co.sourceCitation}</div>
        </div>
      ))}
    </div>
  );
}

function ContextLensPanel({
  state,
  onStateChange,
  tokens,
}: {
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  tokens: PublicLedgerTokens;
}) {
  const lensId = state.activeContextLensId;
  return (
    <div className="context-lens-panel">
      <div className="lens-toggle-group" role="group" aria-label="Context lens">
        <button
          className={`lens-btn ${lensId === null ? 'active' : ''}`}
          aria-pressed={lensId === null}
          onClick={() => onStateChange({ activeContextLensId: null, zoomMode: 'ward' })}
        >
          None
        </button>
        <button
          className={`lens-btn ${lensId === 'permits' ? 'active' : ''}`}
          aria-pressed={lensId === 'permits'}
          onClick={() => onStateChange({ activeContextLensId: lensId === 'permits' ? null : 'permits', zoomMode: 'ward' })}
        >
          Temporal Permits
        </button>
        <button
          className={`lens-btn ${lensId === 'parcel_fabric' ? 'active' : ''}`}
          aria-pressed={lensId === 'parcel_fabric'}
          onClick={() =>
            onStateChange({
              activeContextLensId: lensId === 'parcel_fabric' ? null : 'parcel_fabric',
              zoomMode: lensId === 'parcel_fabric' ? 'ward' : 'parcel_xray',
            })
          }
        >
          Parcel Fabric
        </button>
      </div>
      {lensId === 'permits' && (
        <PermitScrubber state={state} onStateChange={onStateChange} tokens={tokens} />
      )}
      {lensId === 'parcel_fabric' && (
        <ParcelSubMode state={state} onStateChange={onStateChange} tokens={tokens} />
      )}
    </div>
  );
}

function PermitScrubber({
  state,
  onStateChange,
  tokens,
}: {
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  tokens: PublicLedgerTokens;
}) {
  return (
    <div className="permit-scrubber">
      <div className="scrubber-row">
        <label htmlFor="permit-year">Year</label>
        <input
          id="permit-year"
          type="range"
          min={2010}
          max={2026}
          value={state.scrubberYear}
          onChange={(e) => onStateChange({ scrubberYear: +e.target.value })}
        />
        <span className="scrubber-value tabular-nums">{state.scrubberYear}</span>
      </div>
      <div className="scrubber-row">
        <label>Window</label>
        {(['1y', '3y', 'cumulative'] as const).map((w) => (
          <button
            key={w}
            className={`window-btn ${state.scrubberWindow === w ? 'active' : ''}`}
            aria-pressed={state.scrubberWindow === w}
            onClick={() => onStateChange({ scrubberWindow: w })}
          >
            {w === '1y' ? '1 Year' : w === '3y' ? '3 Years' : 'Cumulative'}
          </button>
        ))}
      </div>
      <div className="scrubber-row">
        <label>Express</label>
        <button
          className={`window-btn ${state.showExpressPermits ? 'active' : ''}`}
          aria-pressed={state.showExpressPermits}
          onClick={() => onStateChange({ showExpressPermits: !state.showExpressPermits })}
        >
          {state.showExpressPermits ? 'Shown' : 'Hidden'}
        </button>
      </div>
      <div className="lens-legend">
        {Object.entries(tokens.contextLenses.permits).map(([k, v]) => (
          <span key={k} className="lens-legend-item">
            <span className="swatch" style={{ background: v }} />
            {k.replace(/_/g, ' ')}
          </span>
        ))}
      </div>
    </div>
  );
}

const ACTIVE_UNIT_BANDS: Array<{ key: string; label: string; count: number }> = [
  { key: 'single_family', label: 'Single family', count: 1070 },
  { key: 'three_flat', label: 'Three-flat', count: 749 },
  { key: 'duplex', label: 'Duplex', count: 613 },
  { key: 'band_4_6', label: '4–6 units', count: 62 },
];
const RESERVED_UNIT_BANDS = ['band_7_12', 'band_13_30', 'band_31_50', 'band_51plus'];

function ParcelSubMode({
  state,
  onStateChange,
  tokens,
}: {
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  tokens: PublicLedgerTokens;
}) {
  return (
    <div className="parcel-submode">
      <div className="scrubber-row">
        <label>Mode</label>
        {(['class_bucket', 'unit_band'] as const).map((m) => (
          <button
            key={m}
            className={`window-btn ${state.parcelSubMode === m ? 'active' : ''}`}
            aria-pressed={state.parcelSubMode === m}
            onClick={() => onStateChange({ parcelSubMode: m })}
          >
            {m === 'class_bucket' ? 'Class' : 'Unit Band'}
          </button>
        ))}
      </div>
      <div className="lens-legend">
        {state.parcelSubMode === 'class_bucket'
          ? Object.entries(tokens.contextLenses.parcelClasses).map(([k, v]) => (
              <span key={k} className="lens-legend-item">
                <span className="swatch" style={{ background: v }} />
                {k.replace(/_/g, ' ')}
              </span>
            ))
          : (
            <>
              {ACTIVE_UNIT_BANDS.map((b) => (
                <span key={b.key} className="lens-legend-item">
                  <span className="swatch" style={{ background: tokens.contextLenses.unitBands[b.key] }} />
                  {b.label} <span className="tabular-nums">({b.count.toLocaleString('en-US')})</span>
                  {b.key === 'band_4_6' && <span className="small-n-note">small n</span>}
                </span>
              ))}
              <span className="lens-legend-item">
                <span className="swatch swatch-hatch" />
                UNKNOWN (2,736 · 52.3%)
              </span>
              <details className="reserved-bands">
                <summary>Reserved unit bands (0 rows)</summary>
                {RESERVED_UNIT_BANDS.map((k) => (
                  <span key={k} className="lens-legend-item muted">
                    <span className="swatch" style={{ background: tokens.contextLenses.unitBands[k] }} />
                    {k.replace(/_/g, ' ').replace('band ', '')} · 0
                  </span>
                ))}
              </details>
            </>
          )}
      </div>
      <div className="lens-note">
        Reserved bands (7-12, 13-30, 31-50, 51+) carry 0 rows in v1.
        {state.parcelSubMode === 'unit_band' && ' UNKNOWN parcels use 45° hatch.'}
      </div>
    </div>
  );
}

function ProvenanceFooter({
  contest,
  provenance,
}: {
  contest: ContestSpec;
  provenance: any;
}) {
  const meta = provenance?.field_epistemic_map?.[contest.column];
  if (!meta) return null;
  const statuses = (meta.epistemic_status ?? []).join(' · ');
  return (
    <div className="provenance-footer">
      <span>Source: {meta.source_table}</span>
      <span>Vintage: {meta.vintage}</span>
      <span>Status: {statuses}</span>
      {contest.sourceColumn && <span>Source column: {contest.sourceColumn}</span>}
    </div>
  );
}

function PrecinctDossier({
  precinctId,
  contest,
  compareContest,
  precinctsRaw,
  onStateChange,
  tokens,
}: {
  precinctId: number;
  contest: ContestSpec;
  compareContest?: ContestSpec;
  precinctsRaw: any;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  tokens: PublicLedgerTokens;
}) {
  const feat = precinctsRaw.features.find(
    (f: any) => f.properties.ward_precinct === precinctId
  );
  if (!feat) return null;
  const props = feat.properties;

  const readValue = (c: ContestSpec): number | null => {
    const v = props[c.column];
    return v === undefined || v === null ? null : Number(v);
  };
  const value = readValue(contest);
  const leader = contest.leaderColumn ? props[contest.leaderColumn] : null;
  const color = contestColor(contest, value, leader);
  const caveat = (contest.caveatPrecincts ?? []).find(
    (c) => c.wardPrecinct === precinctId
  );
  const excluded = (contest.excludedPrecincts ?? []).some(
    (e) => e.wardPrecinct === precinctId
  );

  const compareValue = compareContest ? readValue(compareContest) : null;
  const delta =
    compareContest && value !== null && compareValue !== null ? value - compareValue : null;

  return (
    <div className="precinct-dossier">
      <div className="dossier-header">
        <h3>Precinct {String(precinctId).slice(2)}</h3>
        <button className="dossier-close" aria-label="Close dossier" onClick={() => onStateChange({ lockedPrecinctId: null })}>
          ×
        </button>
      </div>
      <div className="dossier-body">
        <div className="dossier-color-bar" style={{ background: color }} />
        <div className="dossier-metric">
          <span className="dossier-label">{contest.shortLabel}</span>
          <span className="dossier-value tabular-nums">{formatMetric(value, contest.unitSuffix)}</span>
        </div>
        {isTopCodedIncome(contest, value) && (
          <div className="dossier-note">ACS top-coded at $250,001</div>
        )}
        {compareContest && (
          <>
            <div className="dossier-metric">
              <span className="dossier-label">B · {compareContest.shortLabel}</span>
              <span className="dossier-value tabular-nums">{formatMetric(compareValue, compareContest.unitSuffix)}</span>
            </div>
            <div className="dossier-metric">
              <span className="dossier-label">Δ (A − B)</span>
              <span className="dossier-value tabular-nums">{formatMetric(delta, contest.unitSuffix)}</span>
            </div>
          </>
        )}
        {leader && (
          <div className="dossier-metric">
            <span className="dossier-label">Leader</span>
            <span className="dossier-value">{leader}</span>
          </div>
        )}
        <div className="dossier-metric">
          <span className="dossier-label">Faction</span>
          <span className="dossier-value">{props.faction_label ?? '—'}</span>
        </div>
        {caveat && (
          <div className="dossier-caveat">
            <span className="caveat-flag">{caveat.flag}</span> {caveat.note}
          </div>
        )}
        {excluded && (
          <div className="dossier-caveat">
            <span className="caveat-flag">EXCLUDED</span> Outside subdistrict 4A
          </div>
        )}
        <div className="dossier-meta">
          <div>2026 ballots: {props.ballots_2026 ?? '—'}</div>
          <div>2026 registered: {props.reg_2026 ?? '—'}</div>
          <div>Turnout: {props.turnout_2026?.toFixed(1) ?? '—'}%</div>
        </div>
      </div>
    </div>
  );
}

function SplitCompareCurtain({
  state,
  onStateChange,
  crossRecut,
}: {
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  crossRecut: boolean;
}) {
  const draggingRef = useRef(false);

  const onCurtainInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    const p = Math.min(0.95, Math.max(0.05, +e.target.value / 100));
    onStateChange({ splitPosition: p });
  };

  return (
    <div className="split-curtain-overlay">
      <label className="split-curtain-handle" style={{ left: `${state.splitPosition * 100}%` }}>
        <span className="sr-only">Split-Compare curtain</span>
        <input
          type="range"
          role="slider"
          aria-label="Split-Compare curtain position"
          aria-valuemin={5}
          aria-valuemax={95}
          aria-valuenow={Math.round(state.splitPosition * 100)}
          min={5}
          max={95}
          value={Math.round(state.splitPosition * 100)}
          onChange={onCurtainInput}
        />
        <span className="curtain-line" />
      </label>
      {crossRecut && (
        <div className="cross-recut-caption" role="note">
          Cross-recut pair (M1↔M2: 44004/44008 boundary changed 2025)
        </div>
      )}
    </div>
  );
}

function Legend({
  contest,
  compareContest,
  provenance,
  tokens,
  state,
  onStateChange,
  contests,
}: {
  contest: ContestSpec;
  compareContest?: ContestSpec;
  provenance?: any;
  tokens: PublicLedgerTokens;
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  contests: ContestSpec[];
}) {
  const sourceLabel = legendSourceLabel(contest.sourceTable);
  const vintage = provenance?.field_epistemic_map?.[contest.column]?.vintage;
  return (
    <div className="legend-bar">
      <div className="legend-left">
        <div className="legend-title">{contest.label}</div>
        <RampLegend contest={contest} tokens={tokens} />
      </div>
      <div className="legend-center">
        <RugStrip contest={contest} tokens={tokens} />
        {compareContest && <RugStrip contest={compareContest} tokens={tokens} dim />}
      </div>
      <div className="legend-right">
        <div className="legend-source">{`${sourceLabel}${vintage ? ` · ${vintage}` : ''}`}</div>
        <div className="legend-status">
          {contest.status.map((s) => (
            <span key={s} className={`status-badge status-${s.toLowerCase()}`}>
              {s.replace(/_/g, ' ')}
            </span>
          ))}
        </div>
        {state.railMode === 'story' && (
          <SplitCompareControl state={state} onStateChange={onStateChange} contests={contests} />
        )}
      </div>
    </div>
  );
}

function RampLegend({ contest, tokens }: { contest: ContestSpec; tokens: PublicLedgerTokens }) {
  const steps = useMemo(() => {
    switch (contest.rampId) {
      case 'P1_diverging': {
        const ramp = tokens.politicalRamps.P1_diverging;
        const brk = contest.breaks;
        const hinge = contest.hinge ?? ramp.hinge;
        const sideASteps = ramp.sideA.map((c, i) => ({
          color: c,
          label: i === 0 ? `< ${brk[0]}` : `${brk[i - 1]}–${brk[i]}`,
        }));
        const aboveHinge = brk.filter((b) => b > hinge);
        const sideBSteps = ramp.sideB.map((c, i) => ({
          color: c,
          label: i >= aboveHinge.length
            ? `≥ ${aboveHinge[aboveHinge.length - 1]}`
            : `${i === 0 ? hinge : aboveHinge[i - 1]}–${aboveHinge[i]}`,
        }));
        return sideASteps.concat(sideBSteps);
      }
      case 'P2_plurality': {
        const ramp = tokens.politicalRamps.P2_plurality;
        const tiers = ramp.marginTiersPp;
        const hueKeys = Object.values(contest.leaderHueMap ?? {});
        return hueKeys.flatMap((hk) =>
          ramp.candidates[hk].map((c, i) => ({
            color: c,
            label: i === 0 ? `< ${tiers[0]}pp` : i < tiers.length ? `${tiers[i - 1]}–${tiers[i]}pp` : `≥ ${tiers[tiers.length - 1]}pp`,
          }))
        );
      }
      case 'P3_sequential':
      case 'P4_swing_pos': {
        const ramp = contest.rampId === 'P3_sequential'
          ? tokens.politicalRamps.P3_sequential
          : tokens.politicalRamps.P4_swing_pos;
        const [lo, hi] = contest.domainWindow;
        return ramp.stops.map((c, i) => ({
          color: c,
          label: formatMetric(
            lo + ((hi - lo) * i) / (ramp.stops.length - 1),
            contest.unitSuffix
          ),
        }));
      }
      default:
        return [];
    }
  }, [contest, tokens]);

  return (
    <div className="ramp-legend">
      {steps.map((s, i) => (
        <div key={i} className="ramp-step">
          <div className="ramp-swatch" style={{ background: s.color }} />
          <div className="ramp-label">{s.label}</div>
        </div>
      ))}
    </div>
  );
}

function RugStrip({
  contest,
  tokens,
  dim,
}: {
  contest: ContestSpec;
  tokens: PublicLedgerTokens;
  dim?: boolean;
}) {
  const { rug, domainWindow, breaks, hinge } = contest;
  const [lo, hi] = domainWindow;
  const range = hi - lo;
  return (
    <div className={`rug-strip ${dim ? 'dim' : ''}`}>
      <svg viewBox="0 0 300 30" preserveAspectRatio="none" className="rug-svg">
        {rug.map((r) => {
          const x = ((r.value - lo) / range) * 280 + 10;
          const color = contestColor(contest, r.value, null);
          return (
            <line
              key={r.wardPrecinct}
              x1={x}
              x2={x}
              y1={5}
              y2={25}
              stroke={color}
              strokeWidth={2.5}
              opacity={0.85}
            />
          );
        })}
        {breaks.map((b) => {
          const x = ((b - lo) / range) * 280 + 10;
          return (
            <line
              key={b}
              x1={x}
              x2={x}
              y1={0}
              y2={30}
              stroke={tokens.surfaces.inkSecondary}
              strokeWidth={0.5}
              strokeDasharray="2 2"
              opacity={0.5}
            />
          );
        })}
        {hinge !== undefined && (
          <line
            x1={((hinge - lo) / range) * 280 + 10}
            x2={((hinge - lo) / range) * 280 + 10}
            y1={0}
            y2={30}
            stroke={tokens.surfaces.inkPrimary}
            strokeWidth={1}
          />
        )}
      </svg>
      <div className="rug-axis">
        <span>{formatMetric(lo, contest.unitSuffix)}</span>
        <span>{formatMetric(hi, contest.unitSuffix)}</span>
      </div>
    </div>
  );
}

function SplitCompareControl({
  state,
  onStateChange,
  contests,
}: {
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  contests: ContestSpec[];
}) {
  const active = state.compareContestId !== null;
  return (
    <div className="split-compare-control">
      <button
        className={`window-btn ${active ? 'active' : ''}`}
        aria-pressed={active}
        onClick={() =>
          onStateChange({
            compareContestId: active ? null : (contests.find((c) => c.id !== state.activeContestId)?.id ?? null),
          })
        }
      >
        Split-Compare
      </button>
      {active && (
        <select
          className="compare-select"
          aria-label="Compare contest"
          value={state.compareContestId ?? ''}
          onChange={(e) => onStateChange({ compareContestId: e.target.value || null })}
        >
          {contests
            .filter((c) => c.id !== state.activeContestId)
            .map((c) => (
              <option key={c.id} value={c.id}>
                {c.shortLabel}
              </option>
            ))}
        </select>
      )}
    </div>
  );
}
