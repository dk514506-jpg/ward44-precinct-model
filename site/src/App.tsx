import React, { useState, useEffect, useCallback, useMemo } from 'react';
import MapView from './MapView';
import StreetLifePanel, { type StreetLifeDoc } from './StreetLifePanel';
import LotToolbox, { type LotShardDoc, type LotParcel } from './LotToolbox';
import DossierPage from './DossierPage';
import { loadTokens, getTokens } from './tokens';
import {
  POI_CATEGORIES,
  POI_LABELS,
  type ContestSpec,
  type PoiCategory,
  type V3AppState,
} from './types';

declare global {
  interface Window {
    __PUBLIC_LEDGER?: {
      precinctsRendered: number;
      activeContestId: string;
      scale: string;
      lockedPrecinctId: string | null;
      tokenVersion: string;
    };
    __PUBLIC_LEDGER_MAP?: any;
  }
}

const CORE_MAPS: Array<{ id: string; label: string }> = [
  { id: 'schoolboard_4a', label: '4A Margin' },
  { id: 'swing_bch_to_surcharge', label: 'BCH Swing' },
  { id: 'runoff_2023', label: 'Runoff 2023' },
  { id: 'acs_renter_share', label: 'Renter Share' },
];

const CORE_IDS = new Set(CORE_MAPS.map((c) => c.id));

function initialPoiVisibility(): Record<PoiCategory, boolean> {
  const v = {} as Record<PoiCategory, boolean>;
  for (const c of POI_CATEGORIES) v[c] = true;
  return v;
}

export default function App() {
  const [ready, setReady] = useState(false);
  const [tokensOk, setTokensOk] = useState(false);
  const [contests, setContests] = useState<ContestSpec[]>([]);
  const [precinctsRaw, setPrecinctsRaw] = useState<any>(null);
  const [outOfWardMask, setOutOfWardMask] = useState<any>(null);
  const [water, setWater] = useState<any>(null);
  const [wardBoundary, setWardBoundary] = useState<any>(null);
  const [transit, setTransit] = useState<any>(null);
  const [pois, setPois] = useState<Record<PoiCategory, any[]>>({} as any);

  const [state, setState] = useState<V3AppState>({
    scale: 'ward',
    view: 'map',
    activeContestId: 'schoolboard_4a',
    lockedPrecinctId: null,
    selectedPin10: null,
    hoveredPrecinctId: null,
    poiVisibility: initialPoiVisibility(),
    parcelSubMode: 'class_bucket',
  });

  // precinct street-life (fetched on precinct entry, never on cold load)
  const [streetLife, setStreetLife] = useState<StreetLifeDoc | null>(null);
  const [streetLifeState, setStreetLifeState] = useState<'idle' | 'loading' | 'error' | 'done'>('idle');

  // lot shard (fetched on lot selection)
  const [lotDoc, setLotDoc] = useState<LotShardDoc | null>(null);
  const [lotState, setLotState] = useState<'idle' | 'loading' | 'error' | 'done'>('idle');

  const onStateChange = useCallback((patch: Partial<V3AppState>) => {
    setState((prev) => ({ ...prev, ...patch }));
  }, []);

  // ── cold load: base map + tokens + 7-category POIs (zero lots/dossier) ──
  useEffect(() => {
    (async () => {
      try {
        await loadTokens();
        setTokensOk(true);
      } catch {
        setTokensOk(false);
      }
      const [contestsRes, precinctsRes, provRes, transitRes, poisRes] = await Promise.all([
        fetch('./data/contests.json').then((r) => r.json()),
        fetch('./data/precincts.geojson').then((r) => r.json()),
        import('./generated-geo.json'),
        fetch('./data/transit.geojson').then((r) => r.json()),
        fetch('./data/ward-pois.json').then((r) => r.json()),
      ]);
      setContests(contestsRes.contests);
      setPrecinctsRaw(precinctsRes);
      setOutOfWardMask((provRes as any).outOfWardMask);
      setWater((provRes as any).water);
      setWardBoundary((provRes as any).wardBoundary);
      setTransit(transitRes);
      setPois((poisRes.categories ?? {}) as Record<PoiCategory, any[]>);
      setReady(true);
    })();
  }, []);

  // ── polite live-region announcements on view/scale/contest/lot transitions ──
  const [liveAnnouncement, setLiveAnnouncement] = useState('');
  useEffect(() => {
    const parts: string[] = [];
    parts.push(state.view === 'dossier' ? 'Dossier view' : 'Map view');
    if (state.scale === 'precinct' && state.lockedPrecinctId) {
      parts.push(`Precinct ${state.lockedPrecinctId.slice(2)}`);
    } else if (state.scale === 'lot' && state.selectedPin10) {
      parts.push(`Lot ${state.selectedPin10}`);
    } else {
      parts.push('Ward 44 overview');
    }
    const contest = contests.find((c) => c.id === state.activeContestId);
    if (contest) parts.push(contest.label);
    setLiveAnnouncement(parts.join('. ') + '.');
  }, [
    state.view,
    state.scale,
    state.lockedPrecinctId,
    state.selectedPin10,
    state.activeContestId,
    contests,
  ]);

  // ── window Escape unwind: dossier->map, lot->precinct->ward ──
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key !== 'Escape') return;
      setState((prev) => {
        if (prev.view === 'dossier') return { ...prev, view: 'map' };
        if (prev.scale === 'lot') return { ...prev, scale: 'precinct', selectedPin10: null };
        if (prev.scale === 'precinct') {
          return { ...prev, scale: 'ward', lockedPrecinctId: null, selectedPin10: null };
        }
        return prev;
      });
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, []);

  // publish render state
  useEffect(() => {
    if (!ready) return;
    window.__PUBLIC_LEDGER = {
      precinctsRendered: precinctsRaw?.features?.length ?? 0,
      activeContestId: state.activeContestId,
      scale: state.scale,
      lockedPrecinctId: state.lockedPrecinctId,
      tokenVersion: tokensOk ? getTokens().version : 'unavailable',
    };
  }, [ready, tokensOk, precinctsRaw, state.activeContestId, state.scale, state.lockedPrecinctId]);

  // ── load street-life when entering precinct ──
  const loadStreetLife = useCallback(async () => {
    setStreetLifeState('loading');
    try {
      const doc = await fetch('./data/precinct-street-life.json').then((r) => r.json());
      setStreetLife(doc);
      setStreetLifeState('done');
    } catch {
      setStreetLifeState('error');
    }
  }, []);

  useEffect(() => {
    if (state.scale === 'precinct' && streetLifeState === 'idle') {
      loadStreetLife();
    }
  }, [state.scale, streetLifeState, loadStreetLife]);

  // ── load lot shard when a parcel is selected ──
  const loadLot = useCallback(async (precinctId: string) => {
    setLotState('loading');
    setLotDoc(null);
    try {
      const doc = await fetch(`./data/lots/${precinctId}.json`).then((r) => r.json());
      setLotDoc(doc);
      setLotState('done');
    } catch {
      setLotState('error');
    }
  }, []);

  useEffect(() => {
    if (state.scale === 'lot' && state.lockedPrecinctId) {
      loadLot(state.lockedPrecinctId);
    }
  }, [state.scale, state.lockedPrecinctId, loadLot]);

  const activeContest = useMemo(
    () => contests.find((c) => c.id === state.activeContestId),
    [contests, state.activeContestId]
  );

  const onSelectPrecinct = useCallback((wp: number) => {
    setState((prev) => ({
      ...prev,
      scale: 'precinct',
      lockedPrecinctId: String(wp),
      selectedPin10: null,
    }));
    setStreetLifeState('idle');
  }, []);

  const onSelectParcel = useCallback((pin10: string) => {
    setState((prev) => ({ ...prev, scale: 'lot', selectedPin10: pin10 }));
  }, []);

  const backToWard = useCallback(() => {
    setState((prev) => ({
      ...prev,
      scale: 'ward',
      lockedPrecinctId: null,
      selectedPin10: null,
    }));
  }, []);

  const backToPrecinct = useCallback(() => {
    setState((prev) => ({ ...prev, scale: 'precinct', selectedPin10: null }));
  }, []);

  const viewPrecinctFromDossier = useCallback((precinctId: string) => {
    setState((prev) => ({
      ...prev,
      view: 'map',
      scale: 'precinct',
      lockedPrecinctId: precinctId,
      selectedPin10: null,
    }));
    setStreetLifeState('idle');
  }, []);

  if (!ready || !precinctsRaw || !activeContest) {
    return (
      <div className="loading-screen">
        <div className="loading-skeleton" />
        <p>Loading The Public Ledger…</p>
      </div>
    );
  }

  const moreMaps = contests.filter((c) => !CORE_IDS.has(c.id));
  const breadcrumb = [
    { label: 'Ward 44', active: state.scale === 'ward', onClick: backToWard },
  ];
  if (state.scale !== 'ward' && state.lockedPrecinctId) {
    breadcrumb.push({
      label: `Precinct ${state.lockedPrecinctId.slice(2)}`,
      active: state.scale === 'precinct',
      onClick: backToPrecinct,
    });
  }
  if (state.scale === 'lot' && state.selectedPin10) {
    breadcrumb.push({ label: `Lot ${state.selectedPin10}`, active: true, onClick: () => {} });
  }

  const selectedParcel: LotParcel | null =
    lotDoc && state.selectedPin10
      ? lotDoc.parcels.find((p) => p.pin10 === state.selectedPin10) ?? null
      : null;

  return (
    <div className="app-root">
      <a className="skip-link" href="#map-region">Skip to map</a>
      <div className="sr-only" aria-live="polite" aria-atomic="true">{liveAnnouncement}</div>

      {/* ── Top bar (<=56px) ── */}
      <header className="topbar">
        <div className="topbar-title">The Public Ledger <span>Ward 44</span></div>

        <div className="view-switcher" role="tablist" aria-label="View">
          <button role="tab" aria-selected={state.view === 'map'}
            className={`view-btn ${state.view === 'map' ? 'active' : ''}`}
            onClick={() => onStateChange({ view: 'map' })}>Map</button>
          <button role="tab" aria-selected={state.view === 'dossier'}
            className={`view-btn ${state.view === 'dossier' ? 'active' : ''}`}
            onClick={() => onStateChange({ view: 'dossier' })}>Dossier</button>
        </div>

        <nav className="breadcrumb" aria-label="Scale">
          {breadcrumb.map((b, i) => (
            <React.Fragment key={b.label}>
              {i > 0 && <span className="bc-sep">→</span>}
              <button className={`bc-item ${b.active ? 'active' : ''}`} onClick={b.onClick} disabled={b.active}>
                {b.label}
              </button>
            </React.Fragment>
          ))}
        </nav>

        {state.view === 'map' && (
          <div className="map-controls">
            {CORE_MAPS.map((c) => (
              <button key={c.id}
                className={`core-btn ${state.activeContestId === c.id ? 'active' : ''}`}
                aria-pressed={state.activeContestId === c.id}
                onClick={() => onStateChange({ activeContestId: c.id })}>
                {c.label}
              </button>
            ))}
            <select className="more-maps" aria-label="More maps"
              value={CORE_IDS.has(state.activeContestId) ? '' : state.activeContestId}
              onChange={(e) => { if (e.target.value) onStateChange({ activeContestId: e.target.value }); }}>
              <option value="">More maps ({moreMaps.length}) ▾</option>
              {moreMaps.map((c) => (
                <option key={c.id} value={c.id}>{c.shortLabel}</option>
              ))}
            </select>
          </div>
        )}
      </header>

      {state.view === 'dossier' ? (
        <main className="dossier-wrap">
          <DossierPage onViewPrecinct={viewPrecinctFromDossier} />
        </main>
      ) : (
        <div className="main-content">
          <div className="content-column">
            <div className="map-area" id="map-region" role="region" aria-label="Ward 44 map">
              <MapView
                precinctsRaw={precinctsRaw}
                outOfWardMask={outOfWardMask}
                water={water}
                wardBoundary={wardBoundary}
                transit={transit}
                pois={pois}
                contests={contests}
                state={state}
                onSelectPrecinct={onSelectPrecinct}
                onSelectParcel={onSelectParcel}
              />

              {/* 7 POI toggle chips */}
              {state.scale === 'ward' && (
                <div className="poi-chips" role="group" aria-label="Ward POI layers">
                  {POI_CATEGORIES.map((cat) => (
                    <button key={cat}
                      className={`poi-chip ${state.poiVisibility[cat] ? 'active' : ''}`}
                      aria-pressed={state.poiVisibility[cat]}
                      onClick={() => onStateChange({
                        poiVisibility: { ...state.poiVisibility, [cat]: !state.poiVisibility[cat] },
                      })}>
                      {POI_LABELS[cat]}
                      <span className="poi-count"> {(pois[cat]?.length ?? 0)}</span>
                    </button>
                  ))}
                </div>
              )}
            </div>

            {state.scale === 'precinct' && state.lockedPrecinctId && (
              <StreetLifePanel
                precinctId={state.lockedPrecinctId}
                doc={streetLife}
                loading={streetLifeState === 'loading'}
                error={streetLifeState === 'error' ? 'Street-life data failed to load.' : null}
                onRetry={loadStreetLife}
                onBack={backToWard}
              />
            )}

            {state.scale === 'lot' && lotState === 'loading' && (
              <aside className="lot-toolbox" role="status">
                <div className="lt-header">
                  <button className="lt-back" onClick={backToPrecinct}>← Back to Precinct</button>
                </div>
                <div className="lt-body">Loading lot shard…</div>
              </aside>
            )}
            {state.scale === 'lot' && lotState === 'error' && (
              <aside className="lot-toolbox" role="alert">
                <div className="lt-header">
                  <button className="lt-back" onClick={backToPrecinct}>← Back to Precinct</button>
                </div>
                <div className="lt-body">
                  Lot shard failed to load.
                  <button className="lt-retry" onClick={() => state.lockedPrecinctId && loadLot(state.lockedPrecinctId)}>
                    Retry
                  </button>
                </div>
              </aside>
            )}
            {state.scale === 'lot' && lotState === 'done' && selectedParcel && lotDoc && (
              <LotToolbox parcel={selectedParcel} doc={lotDoc} onBack={backToPrecinct} />
            )}
            {state.scale === 'lot' && lotState === 'done' && !selectedParcel && lotDoc && (
              <aside className="lot-toolbox">
                <div className="lt-header">
                  <button className="lt-back" onClick={backToPrecinct}>← Back to Precinct</button>
                </div>
                <div className="lt-body">Parcel {state.selectedPin10} not found in shard.</div>
              </aside>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
