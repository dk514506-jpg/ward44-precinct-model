import React, { useState, useEffect, useCallback, useMemo } from 'react';
import MapView from './MapView';
import {
  loadTokens,
  getTokens,
  contestColor,
  buildRugLookup,
  parcelColor,
  unitBandTokenKey,
} from './tokens';
import type { ContestSpec, PublicLedgerAppState, PublicLedgerTokens } from './types';

type AppState = PublicLedgerAppState & { splitCompare: boolean };

declare global {
  interface Window {
    __PUBLIC_LEDGER?: {
      precinctsRendered: number;
      activeContestId: string;
      activeContextLensId: string | null;
      tokenVersion: string;
    };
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

export default function App() {
  const [tokens, setTokens] = useState<PublicLedgerTokens | null>(null);
  const [contests, setContests] = useState<ContestSpec[]>([]);
  const [precinctsRaw, setPrecinctsRaw] = useState<any>(null);
  const [wardBoundary, setWardBoundary] = useState<any>(null);
  const [permits, setPermits] = useState<any>(null);
  const [transit, setTransit] = useState<any>(null);
  const [ready, setReady] = useState(false);

  const [state, setState] = useState<AppState>({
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
    splitCompare: false,
  });

  const onStateChange = useCallback((patch: Partial<AppState>) => {
    setState((prev) => ({ ...prev, ...patch }));
  }, []);

  useEffect(() => {
    (async () => {
      const tok = await loadTokens();
      setTokens(tok);
      const [contestsRes, precinctsRes, permitsRes, transitRes, geoRes] =
        await Promise.all([
          fetch('./data/contests.json').then((r) => r.json()),
          fetch('./data/precincts.geojson').then((r) => r.json()),
          fetch('./data/permits-2010-2026.geojson').then((r) => r.json()),
          fetch('./data/transit.geojson').then((r) => r.json()),
          import('./generated-geo.json'),
        ]);
      setContests(contestsRes.contests);
      setPrecinctsRaw(precinctsRes);
      setPermits(permitsRes);
      setTransit(transitRes);
      setWardBoundary((geoRes as any).wardBoundary);
      setReady(true);
    })();
  }, []);

  // Expose window.__PUBLIC_LEDGER
  useEffect(() => {
    if (!ready || !tokens) return;
    window.__PUBLIC_LEDGER = {
      precinctsRendered: precinctsRaw?.features?.length ?? 0,
      activeContestId: state.activeContestId,
      activeContextLensId: state.activeContextLensId,
      tokenVersion: tokens.version,
    };
  }, [ready, tokens, state.activeContestId, state.activeContextLensId, precinctsRaw]);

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

  return (
    <div className="app-root">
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
          onSelect={(id) => onStateChange({ activeContestId: id })}
        />
      </header>

      <div className="main-content">
        <div className="map-area">
          <MapView
            precinctsRaw={precinctsRaw}
            wardBoundary={wardBoundary}
            permits={permits}
            transit={transit}
            contests={contests}
            state={state as PublicLedgerAppState}
            onStateChange={onStateChange as (s: Partial<PublicLedgerAppState>) => void}
            onMapReady={() => {}}
          />
          <MapAnnotations contest={activeContest} precinctsRaw={precinctsRaw} />
          <ContextLensPanel
            state={state}
            onStateChange={onStateChange}
            tokens={tokens}
          />
          {state.lockedPrecinctId !== null && (
            <PrecinctDossier
              precinctId={state.lockedPrecinctId}
              contest={activeContest}
              compareContest={compareContest}
              precinctsRaw={precinctsRaw}
              state={state}
              onStateChange={onStateChange}
              contests={contests}
              tokens={tokens}
            />
          )}
        </div>
        <Legend
          contest={activeContest}
          compareContest={state.splitCompare ? compareContest : undefined}
          tokens={tokens}
          state={state}
          onStateChange={onStateChange}
          contests={contests}
        />
      </div>
    </div>
  );
}

// ── Unofficial Ribbon ──────────────────────────────────────────────────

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

// ── Contest Switcher ───────────────────────────────────────────────────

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
    <nav className="contest-switcher">
      {Object.entries(groups).map(([group, items]) => (
        <div key={group} className="contest-group">
          <span className="contest-group-label">{GROUP_LABELS[group] ?? group}</span>
          <div className="contest-group-items">
            {items.map((c) => (
              <button
                key={c.id}
                className={`contest-btn ${c.id === activeId ? 'active' : ''}`}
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

// ── Map Annotations (callouts) ─────────────────────────────────────────

function MapAnnotations({
  contest,
  precinctsRaw,
}: {
  contest: ContestSpec;
  precinctsRaw: any;
}) {
  const callouts = contest.editorialCallouts ?? [];
  return (
    <div className="map-annotations">
      {callouts.map((co) => (
        <div
          key={co.id}
          className="map-callout"
          style={{
            left: `calc(50% + ${co.offsetPx[0]}px)`,
            top: `calc(40% + ${co.offsetPx[1]}px)`,
          }}
        >
          <div className="callout-headline">{co.headline}</div>
          <div className="callout-detail">{co.detail}</div>
        </div>
      ))}
      <div className="map-callout map-callout-ward">
        <div className="callout-headline">Ward 44</div>
        <div className="callout-detail">21 precincts · East Lakeview</div>
      </div>
    </div>
  );
}

// ── Context Lens Panel ─────────────────────────────────────────────────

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
      <div className="lens-toggle-group">
        <button
          className={`lens-btn ${lensId === null ? 'active' : ''}`}
          onClick={() => onStateChange({ activeContextLensId: null })}
        >
          None
        </button>
        <button
          className={`lens-btn ${lensId === 'permits' ? 'active' : ''}`}
          onClick={() => onStateChange({ activeContextLensId: lensId === 'permits' ? null : 'permits' })}
        >
          Temporal Permits
        </button>
        <button
          className={`lens-btn ${lensId === 'parcel_fabric' ? 'active' : ''}`}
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
        <label>Year</label>
        <input
          type="range"
          min={2010}
          max={2026}
          value={state.scrubberYear}
          onChange={(e) => onStateChange({ scrubberYear: +e.target.value })}
        />
        <span className="scrubber-value">{state.scrubberYear}</span>
      </div>
      <div className="scrubber-row">
        <label>Window</label>
        {(['1y', '3y', 'cumulative'] as const).map((w) => (
          <button
            key={w}
            className={`window-btn ${state.scrubberWindow === w ? 'active' : ''}`}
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
          : Object.entries(tokens.contextLenses.unitBands).map(([k, v]) => (
              <span key={k} className="lens-legend-item">
                <span className="swatch" style={{ background: v }} />
                {k.replace(/_/g, ' ')}
              </span>
            ))}
      </div>
      <div className="lens-note">
        Reserved bands (7-12, 13-30, 31-50, 51+) carry 0 rows in v1.
        {state.parcelSubMode === 'unit_band' && ' UNKNOWN parcels use 45° hatch.'}
      </div>
    </div>
  );
}

// ── Precinct Dossier ───────────────────────────────────────────────────

function PrecinctDossier({
  precinctId,
  contest,
  compareContest,
  precinctsRaw,
  state,
  onStateChange,
  contests,
  tokens,
}: {
  precinctId: number;
  contest: ContestSpec;
  compareContest?: ContestSpec;
  precinctsRaw: any;
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  contests: ContestSpec[];
  tokens: PublicLedgerTokens;
}) {
  const feat = precinctsRaw.features.find(
    (f: any) => f.properties.ward_precinct === precinctId
  );
  if (!feat) return null;
  const props = feat.properties;
  const lookup = buildRugLookup(contest);
  const value = lookup.get(precinctId) ?? null;
  const leader = contest.leaderColumn ? props[contest.leaderColumn] : null;
  const color = contestColor(contest, value, leader);
  const caveat = (contest.caveatPrecincts ?? []).find(
    (c) => c.wardPrecinct === precinctId
  );
  const excluded = (contest.excludedPrecincts ?? []).some(
    (e) => e.wardPrecinct === precinctId
  );

  return (
    <div className="precinct-dossier">
      <div className="dossier-header">
        <h3>Precinct {String(precinctId).slice(2)}</h3>
        <button className="dossier-close" onClick={() => onStateChange({ lockedPrecinctId: null })}>
          ×
        </button>
      </div>
      <div className="dossier-body">
        <div className="dossier-color-bar" style={{ background: color }} />
        <div className="dossier-metric">
          <span className="dossier-label">{contest.shortLabel}</span>
          <span className="dossier-value">
            {value !== null
              ? `${value.toFixed(contest.unitSuffix === '$' ? 0 : 2)}${contest.unitSuffix}`
              : '—'}
          </span>
        </div>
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

// ── Legend + Rug Strip ─────────────────────────────────────────────────

function Legend({
  contest,
  compareContest,
  tokens,
  state,
  onStateChange,
  contests,
}: {
  contest: ContestSpec;
  compareContest?: ContestSpec;
  tokens: PublicLedgerTokens;
  state: AppState;
  onStateChange: (s: Partial<AppState>) => void;
  contests: ContestSpec[];
}) {
  return (
    <div className="legend-bar">
      <div className="legend-left">
        <div className="legend-title">{contest.label}</div>
        <RampLegend contest={contest} tokens={tokens} />
      </div>
      <div className="legend-center">
        <RugStrip contest={contest} tokens={tokens} />
        {compareContest && (
          <RugStrip contest={compareContest} tokens={tokens} dim />
        )}
      </div>
      <div className="legend-right">
        <div className="legend-source">{contest.sourceTable}</div>
        <div className="legend-status">
          {contest.status.map((s) => (
            <span key={s} className={`status-badge status-${s.toLowerCase()}`}>
              {s.replace(/_/g, ' ')}
            </span>
          ))}
        </div>
        <SplitCompareControl
          state={state}
          onStateChange={onStateChange}
          contests={contests}
        />
      </div>
    </div>
  );
}

function RampLegend({
  contest,
  tokens,
}: {
  contest: ContestSpec;
  tokens: PublicLedgerTokens;
}) {
  const steps = useMemo(() => {
    switch (contest.rampId) {
      case 'P1_diverging': {
        const ramp = tokens.politicalRamps.P1_diverging;
        const brk = contest.breaks;
        const sideASteps = ramp.sideA.map((c, i) => ({
          color: c,
          label: i === 0 ? `< ${brk[0]}` : `${brk[i - 1]}–${brk[i]}`,
        }));
        const aboveHinge = brk.filter((b) => b > (contest.hinge ?? 50));
        const sideBSteps = ramp.sideB.map((c, i) => ({
          color: c,
          label: i >= aboveHinge.length ? `≥ ${aboveHinge[aboveHinge.length - 1]}` : `${contest.hinge ?? 50}–${aboveHinge[i]}`,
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
          label: `${(lo + ((hi - lo) * i) / (ramp.stops.length - 1)).toFixed(0)}`,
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
        <span>{lo.toFixed(0)}</span>
        <span>{hi.toFixed(0)}</span>
      </div>
    </div>
  );
}

function SplitCompareControl({
  state,
  onStateChange,
  contests,
}: {
  state: AppState;
  onStateChange: (s: Partial<AppState>) => void;
  contests: ContestSpec[];
}) {
  return (
    <div className="split-compare-control">
      <button
        className={`window-btn ${state.splitCompare ? 'active' : ''}`}
        onClick={() => onStateChange({ splitCompare: !state.splitCompare })}
      >
        Split-Compare
      </button>
      {state.splitCompare && (
        <select
          className="compare-select"
          value={state.compareContestId ?? ''}
          onChange={(e) => onStateChange({ compareContestId: e.target.value || null })}
        >
          <option value="">Select contest…</option>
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
