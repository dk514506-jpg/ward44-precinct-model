import type { PublicLedgerTokens, ContestSpec, CalloutSpec } from './types';

let _tokens: PublicLedgerTokens | null = null;

export async function loadTokens(): Promise<PublicLedgerTokens> {
  if (_tokens) return _tokens;
  const resp = await fetch('./data/tokens.json');
  _tokens = await resp.json();
  return _tokens!;
}

export function getTokens(): PublicLedgerTokens {
  if (!_tokens) throw new Error('Tokens not loaded');
  return _tokens;
}

// ── Color helpers ──────────────────────────────────────────────────────

export function hexToRgb(hex: string): [number, number, number] {
  const h = hex.replace('#', '');
  return [
    parseInt(h.substring(0, 2), 16),
    parseInt(h.substring(2, 4), 16),
    parseInt(h.substring(4, 6), 16),
  ];
}

export function interpolateColor(stops: string[], t: number): string {
  const clamped = Math.max(0, Math.min(1, t));
  const n = stops.length - 1;
  const idx = clamped * n;
  const lo = Math.floor(idx);
  const hi = Math.min(lo + 1, n);
  const frac = idx - lo;
  const [r1, g1, b1] = hexToRgb(stops[lo]);
  const [r2, g2, b2] = hexToRgb(stops[hi]);
  const r = Math.round(r1 + (r2 - r1) * frac);
  const g = Math.round(g1 + (g2 - g1) * frac);
  const b = Math.round(b1 + (b2 - b1) * frac);
  return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`;
}

// ── Contest value lookup from rug ──────────────────────────────────────

export function buildRugLookup(contest: ContestSpec): Map<number, number> {
  const m = new Map<number, number>();
  for (const r of contest.rug) m.set(r.wardPrecinct, r.value);
  return m;
}

// ── Contest color computation ──────────────────────────────────────────

export function contestColor(
  contest: ContestSpec,
  value: number | null | undefined,
  leader?: string | null
): string {
  const t = getTokens();
  if (value === null || value === undefined) return t.status.unknownFill;

  switch (contest.rampId) {
    case 'P1_diverging': {
      const ramp = t.politicalRamps.P1_diverging;
      const hinge = contest.hinge ?? ramp.hinge;
      const breaks = contest.breaks;
      if (value < hinge) {
        const sideBreaks = breaks.filter((b) => b < hinge);
        let idx = 0;
        for (let i = 0; i < sideBreaks.length; i++) {
          if (value >= sideBreaks[i]) idx = i + 1;
        }
        return ramp.sideA[Math.min(idx, ramp.sideA.length - 1)];
      } else {
        const sideBreaks = breaks.filter((b) => b > hinge);
        let idx = 0;
        for (let i = 0; i < sideBreaks.length; i++) {
          if (value >= sideBreaks[i]) idx = i + 1;
        }
        return ramp.sideB[Math.min(idx, ramp.sideB.length - 1)];
      }
    }
    case 'P2_plurality': {
      const ramp = t.politicalRamps.P2_plurality;
      const hueKey = leader ? contest.leaderHueMap?.[leader] : undefined;
      if (!hueKey) return t.status.unknownFill;
      const colors = ramp.candidates[hueKey];
      if (!colors) return t.status.unknownFill;
      const tiers = ramp.marginTiersPp;
      let idx = 0;
      for (let i = 0; i < tiers.length; i++) {
        if (value >= tiers[i]) idx = i + 1;
      }
      return colors[Math.min(idx, colors.length - 1)];
    }
    case 'P3_sequential': {
      const ramp = t.politicalRamps.P3_sequential;
      const [lo, hi] = contest.domainWindow;
      return interpolateColor(ramp.stops, (value - lo) / (hi - lo));
    }
    case 'P4_swing_pos': {
      const ramp = t.politicalRamps.P4_swing_pos;
      const [lo, hi] = contest.domainWindow;
      return interpolateColor(ramp.stops, (value - lo) / (hi - lo));
    }
    default:
      return t.status.unknownFill;
  }
}

// ── Unit band → token key mapping ──────────────────────────────────────

export function unitBandTokenKey(raw: string): string {
  switch (raw) {
    case 'single family': return 'single_family';
    case 'three-flat': return 'three_flat';
    case '4-6': return 'band_4_6';
    case '7-12': return 'band_7_12';
    case '13-30': return 'band_13_30';
    case '31-50': return 'band_31_50';
    case '51+': return 'band_51plus';
    case 'duplex': return 'duplex';
    default: return raw;
  }
}

export function parcelColor(
  subMode: 'class_bucket' | 'unit_band',
  classBucket: string | null | undefined,
  unitBand: string | null | undefined
): string {
  const t = getTokens();
  if (subMode === 'class_bucket') {
    const key = classBucket ?? 'special_unclear';
    return t.contextLenses.parcelClasses[key] ?? t.status.unknownFill;
  }
  const raw = unitBand ?? 'UNKNOWN';
  if (raw === 'UNKNOWN') return t.status.unknownFill;
  const key = unitBandTokenKey(raw);
  return t.contextLenses.unitBands[key] ?? t.status.unknownFill;
}

// ── Geometry era ───────────────────────────────────────────────────────

export function contestGeometryEra(contest: ContestSpec): 'M1' | 'M2' {
  const g = contest.group;
  if (g === '2026_primary' || g === 'swing' || g === 'acs_context') return 'M2';
  return 'M1';
}

// ── Callout helper ─────────────────────────────────────────────────────

export function activeCallouts(contest: ContestSpec): CalloutSpec[] {
  return contest.editorialCallouts ?? [];
}
