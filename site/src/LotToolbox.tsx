import React, { useState } from 'react';

export interface LotParcel {
  pin10: string;
  building_class_v3: string;
  unit_band: string;
  unit_source: string;
  unit_count?: number;
  commercial_unit_count?: number;
  economics?: {
    e14_rent_sf?: number;
    e14_cap_rate?: number;
    e14_egi?: number;
    bedroom_mix?: Record<string, number>;
    vp1_assessed_1999_2026?: { unit: string; series: Array<[number, number]> };
    vp1_market?: Record<string, number>;
    vp1_sales?: Array<[string, number | null]>;
  };
  history?: {
    year_built?: number;
    e13_transitions?: Array<number | [number, number]>;
    e5_permits_2006_2026?: Array<[number, string, number | null]>;
    e15_violations_2020p?: number;
    z1_zone?: string;
    d1_tif?: string;
    d1_tif_majority?: string;
    d1_ssa?: string;
  };
}

export interface LotShardDoc {
  precinct: string;
  parcel_count: number;
  context: { ward_precinct: string; hertz_context: string; tif_pdfs_declared_gap: string };
  parcels: LotParcel[];
}

const PERMIT_LABELS: Record<string, string> = {
  express: 'Express', easy: 'Easy permit', reno: 'Renovation', sign: 'Signs',
  new: 'New construction', wreck: 'Wrecking / demo', elev: 'Elevator',
  scaff: 'Scaffolding', reinstate: 'Reinstate', other: 'Other',
};

function Sparkline({ series }: { series: Array<[number, number]> }) {
  if (!series || series.length < 2) return <div className="lt-muted">No assessed series</div>;
  const w = 240;
  const h = 60;
  const xs = series.map((p) => p[0]);
  const ys = series.map((p) => p[1]);
  const minX = Math.min(...xs);
  const maxX = Math.max(...xs);
  const minY = Math.min(...ys);
  const maxY = Math.max(...ys);
  const sx = (x: number) => ((x - minX) / Math.max(1, maxX - minX)) * (w - 8) + 4;
  const sy = (y: number) => h - 4 - ((y - minY) / Math.max(1, maxY - minY)) * (h - 8);
  const d = series.map((p, i) => `${i === 0 ? 'M' : 'L'}${sx(p[0]).toFixed(1)},${sy(p[1]).toFixed(1)}`).join(' ');
  return (
    <div className="lt-sparkline">
      <svg viewBox={`0 0 ${w} ${h}`} className="lt-spark-svg" preserveAspectRatio="none" role="img"
        aria-label={`Assessed value ${minX} to ${maxX}`}>
        <path d={d} fill="none" stroke="#1f3a5f" strokeWidth={1.5} />
      </svg>
      <div className="lt-spark-axis">
        <span>{minX}</span>
        <span>${Math.round(minY).toLocaleString('en-US')}k – ${Math.round(maxY).toLocaleString('en-US')}k</span>
        <span>{maxX}</span>
      </div>
    </div>
  );
}

export default function LotToolbox({
  parcel,
  doc,
  onBack,
}: {
  parcel: LotParcel;
  doc: LotShardDoc;
  onBack: () => void;
}) {
  const [tab, setTab] = useState<'economics' | 'history'>('economics');
  const econ = parcel.economics ?? {};
  const hist = parcel.history ?? {};
  const ctx = doc.context;

  return (
    <aside className="lot-toolbox" aria-label={`Lot ${parcel.pin10}`}>
      <div className="lt-header">
        <button className="lt-back" onClick={onBack}>← Back to Precinct {doc.precinct.slice(2)}</button>
        <h2 className="lt-title">PIN {parcel.pin10}</h2>
        <div className="lt-subline">
          {parcel.building_class_v3} · {parcel.unit_band}
          {parcel.unit_count !== undefined ? ` · ${parcel.unit_count} units` : ' · units n/a'}
        </div>
      </div>

      <div className="lt-tabs" role="tablist" aria-label="Lot sections">
        <button role="tab" aria-selected={tab === 'economics'}
          className={`lt-tab ${tab === 'economics' ? 'active' : ''}`}
          onClick={() => setTab('economics')}>Economics</button>
        <button role="tab" aria-selected={tab === 'history'}
          className={`lt-tab ${tab === 'history' ? 'active' : ''}`}
          onClick={() => setTab('history')}>Lot History</button>
      </div>

      {tab === 'economics' && (
        <div className="lt-body">
          <div className="lt-metric"><span>Rent / SF</span><span className="tabular-nums">{econ.e14_rent_sf !== undefined ? `$${econ.e14_rent_sf}` : '—'}</span></div>
          <div className="lt-metric"><span>Cap rate</span><span className="tabular-nums">{econ.e14_cap_rate !== undefined ? `${(econ.e14_cap_rate * 100).toFixed(2)}%` : '—'}</span></div>
          <div className="lt-metric"><span>EGI</span><span className="tabular-nums">{econ.e14_egi !== undefined ? `$${Math.round(econ.e14_egi).toLocaleString('en-US')}` : '—'}</span></div>
          {econ.bedroom_mix && (
            <div className="lt-mix">
              {Object.entries(econ.bedroom_mix).map(([k, v]) => (
                <span key={k} className="lt-mix-chip">{k}: {v}</span>
              ))}
            </div>
          )}
          <div className="lt-section-title">Assessed value 1999–2026</div>
          {econ.vp1_assessed_1999_2026
            ? <Sparkline series={econ.vp1_assessed_1999_2026.series} />
            : <div className="lt-muted">No VP1 assessed panel for this PIN.</div>}
          {econ.vp1_market && (
            <>
              <div className="lt-section-title">Market value</div>
              <div className="lt-market">
                {Object.entries(econ.vp1_market).sort().map(([y, v]) => (
                  <span key={y} className="lt-mix-chip">{y}: ${v.toLocaleString('en-US')}</span>
                ))}
              </div>
            </>
          )}
          {econ.vp1_sales && econ.vp1_sales.length > 0 && (
            <>
              <div className="lt-section-title">Sales</div>
              <div className="lt-sales">
                {econ.vp1_sales.slice(0, 8).map(([d, p], i) => (
                  <div key={i} className="lt-sale-row">
                    <span>{d}</span>
                    <span className="tabular-nums">{p === null ? '—' : `$${p.toLocaleString('en-US')}`}</span>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      )}

      {tab === 'history' && (
        <div className="lt-body">
          <div className="lt-metric"><span>Year built</span><span className="tabular-nums">{hist.year_built ?? '—'}</span></div>
          {hist.e13_transitions && hist.e13_transitions.length > 0 && (
            <div className="lt-transitions">
              <div className="lt-section-title">Assessment transitions</div>
              <div className="lt-mix">
                {hist.e13_transitions.map((t, i) => (
                  <span key={i} className="lt-mix-chip">
                    {Array.isArray(t) ? `${t[0]}–${t[1]}` : t}
                  </span>
                ))}
              </div>
            </div>
          )}
          {hist.e5_permits_2006_2026 && hist.e5_permits_2006_2026.length > 0 && (
            <div className="lt-permits">
              <div className="lt-section-title">Permits 2006–2026 ({hist.e5_permits_2006_2026.length})</div>
              {hist.e5_permits_2006_2026.slice(0, 12).map((p, i) => (
                <div key={i} className="lt-permit-row">
                  <span className="tabular-nums">{p[0]}</span>
                  <span>{PERMIT_LABELS[p[1]] ?? p[1]}</span>
                  <span className="tabular-nums">{p[2] === null ? '—' : `$${p[2].toLocaleString('en-US')}`}</span>
                </div>
              ))}
            </div>
          )}
          <div className="lt-metric"><span>Violations 2020+</span><span className="tabular-nums">{hist.e15_violations_2020p ?? 0}</span></div>
          <div className="lt-metric"><span>Zoning</span><span>{hist.z1_zone ?? '—'}</span></div>
          <div className="lt-metric"><span>Hertz crosswalk</span><span className="lt-small">{ctx.hertz_context}</span></div>
          {hist.d1_tif && (
            <div className="lt-metric"><span>TIF</span><span>{hist.d1_tif}{hist.d1_tif_majority ? ` (${hist.d1_tif_majority})` : ''}</span></div>
          )}
          {hist.d1_ssa && <div className="lt-metric"><span>SSA</span><span>{hist.d1_ssa}</span></div>}
          <div className="lt-declared-gap">
            <span className="caveat-flag">DECLARED-GAP</span> {ctx.tif_pdfs_declared_gap}
          </div>
        </div>
      )}
    </aside>
  );
}
