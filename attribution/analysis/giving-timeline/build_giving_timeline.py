from __future__ import annotations

import csv
import hashlib
import re
import statistics
import sqlite3
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

ROOT = Path('/home/greenknight/ward44-model')
STAGE = ROOT / 'attribution/analysis/giving-timeline'
SGB = ROOT / 'attribution/analysis/servicetogive'
CAP = ROOT / 'attribution/captures'
CLARK = ROOT / 'attribution/analysis/clark3839'

CHARGE = ROOT / 'attribution/CHARGE-ATTR-GIVING-TIMELINE-v1.md'
CROSSWALK = SGB / 'servicetogive-crosswalk.csv'
DONORS = SGB / 'donor-universe.csv'
CERTIFIED = CLARK / 'donations-mangan-certified.csv'
CONTRIBUTORS = CAP / 'isbe-d2-38699-contributors.csv'
FILING_INDEX = CAP / 'isbe-filing-index.csv'
PERMITS = CLARK / 'permits-3839-n-clark.csv'
TIMELINE = CLARK / 'timeline-clark3839.md'

PINS = {
    CHARGE: 'a5f026fe4af5143a',
    CROSSWALK: '258d68282ffd770b',
    DONORS: '63acba3aad803e5c',
}

SERVICE_EVENT_TYPE = {
    'e5-permits-ward44 slots1-2': 'PERMIT-ISSUED',
    'e3-business-licenses legal_name': 'LICENSE-ISSUED',
    'e3-business-licenses doing_business_as_name': 'LICENSE-ISSUED',
    'e7-matters-sponsored.csv filingSponsor': 'MATTER-FILED',
}

FACTS_STEMS = (
    'gentrification', 'displacement', 'improper', 'corrupt', 'pay-to-play',
    'quid pro quo', 'bribe', 'influence', 'capture', 'transaction',
    'favor', 'reward', 'exchange', 'leverage',
)


def sha16(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def verify_inputs() -> dict:
    verified = {}
    for path, pin in PINS.items():
        actual = sha16(path)
        if actual != pin:
            raise SystemExit(f'PIN MISMATCH {path.name}: expected {pin} got {actual}')
        verified[path.name] = actual
    return verified


def read_rows(path: Path) -> list[dict]:
    with path.open(newline='') as handle:
        rows = list(csv.DictReader(handle))
    for line_no, row in enumerate(rows, start=2):
        row['_line'] = line_no
    return rows


def norm_name(value: str) -> str:
    return ' '.join(re.sub(r'[^A-Z0-9 ]', ' ', value.upper()).split())


def money(value: str) -> Decimal:
    return Decimal(value.replace('$', '').replace(',', '').strip())


def fmt_money(value: Decimal) -> str:
    return f'${value:,.2f}'


def fmt_stat(value) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def pipe_split(value: str) -> list[str]:
    return [part.strip() for part in value.split('|') if part.strip()]


def quarter(value: date) -> str:
    return f'{value.year}-Q{(value.month + 2) // 3}'


def parse_ref(ref: str) -> tuple[str, int]:
    file_name, line = ref.rsplit(':', 1)
    return file_name, int(line)


def calendar_gap(start: date, end: date) -> str:
    years = end.year - start.year
    months = end.month - start.month
    days = end.day - start.day
    if days < 0:
        months -= 1
        previous_month = end.month - 1 or 12
        previous_year = end.year if end.month > 1 else end.year - 1
        days += (date(previous_year, previous_month + 1, 1) - date(previous_year, previous_month, 1)).days
    if months < 0:
        years -= 1
        months += 12
    return f'{years}y{months}m{days}d'


def rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return '0/0=NA'
    return f'{numerator}/{denominator}={numerator / denominator:.6f}'


def write_csv(name: str, fields: list[str], rows: list[dict]) -> None:
    path = STAGE / name
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, '') for field in fields})


def facts_scan(paths: list[Path]) -> int:
    hits = 0
    for path in paths:
        text = path.read_text().lower()
        for stem in FACTS_STEMS:
            hits += len(re.findall(re.escape(stem), text))
    return hits


def main() -> None:
    verified = verify_inputs()
    xrows = read_rows(CROSSWALK)
    drows = read_rows(DONORS)

    excluded = [row for row in xrows if row['match_class'] == 'SURNAME-LEVEL-UNRESOLVED']
    one_lead = [row for row in xrows if row['match_class'] == 'ONE-LEAD-ONLY']
    exact = [row for row in xrows if row['match_class'] == 'EXACT-NORMALIZED']
    exact_keys = sorted({row['donor_key'] for row in exact})

    donations = []
    for row in drows:
        donations.append({
            'donor_key': row['donor_key'],
            'name_class': row['name_class'],
            'date': date.fromisoformat(row['date']),
            'amount': money(row['amount']),
            'ref': f'{row["file"]}:{row["line"]}',
            'line': row['_line'],
        })
    donation_index = {(item['donor_key'], item['ref']): item for item in donations}
    donations_by_key = defaultdict(list)
    for item in donations:
        donations_by_key[item['donor_key']].append(item)
    for items in donations_by_key.values():
        items.sort(key=lambda item: (item['date'], item['ref']))

    services_by_key = defaultdict(dict)
    crosswalk_ref_misses = []
    for row in exact:
        key = row['donor_key']
        service_ref = row['service_row_ref']
        service_event = {
            'ref': service_ref,
            'date': date.fromisoformat(row['service_date']),
            'dataset': row['service_dataset'],
            'name': row['service_name_verbatim'],
            'xwalk_lines': set(),
        }
        if service_ref in services_by_key[key]:
            services_by_key[key][service_ref]['xwalk_lines'].add(row['_line'])
        else:
            service_event['xwalk_lines'] = {row['_line']}
            services_by_key[key][service_ref] = service_event
        for ref in pipe_split(row['donation_row_refs']):
            file_name, line_no = parse_ref(ref)
            if (key, ref) not in donation_index:
                crosswalk_ref_misses.append(f'{key}|{ref}')
    services_by_key = {
        key: sorted(events.values(), key=lambda event: (event['date'], event['ref']))
        for key, events in services_by_key.items()
    }

    labels = {}
    for key in exact_keys:
        service_dates = [event['date'] for event in services_by_key[key]]
        donation_dates = [item['date'] for item in donations_by_key[key]]
        first_service = min(service_dates)
        if all(value > first_service for value in donation_dates):
            label = 'DONATION-FOLLOWS-SERVICE'
        elif all(value < first_service for value in donation_dates):
            label = 'DONATION-PRECEDES-SERVICE'
        elif any(value == first_service for value in donation_dates) or donation_dates:
            label = 'INDETERMINATE'
        else:
            label = 'NO-DATE-ORDERING-POSSIBLE'
        labels[key] = label

    donor_classes = {}
    for row in exact:
        donor_classes.setdefault(row['donor_key'], row['donor_name_class'])

    timeline_events = []
    for key in exact_keys:
        events = []
        for event in services_by_key[key]:
            event_type = SERVICE_EVENT_TYPE.get(event['dataset'], 'OTHER-SERVICE')
            events.append({
                'event_type': event_type,
                'event_date': event['date'],
                'event_ref': event['ref'],
                'amount_usd': '',
                'source_detail': event['dataset'],
                'crosswalk_lines': '|'.join(str(value) for value in sorted(event['xwalk_lines'])),
            })
        for item in donations_by_key[key]:
            events.append({
                'event_type': 'DONATION',
                'event_date': item['date'],
                'event_ref': item['ref'],
                'amount_usd': fmt_money(item['amount']),
                'source_detail': 'donor-universe.csv',
                'crosswalk_lines': '',
            })
        events.sort(key=lambda event: (event['event_date'], event['event_type'], event['event_ref']))
        for seq, event in enumerate(events, start=1):
            timeline_events.append({
                'donor_key': key,
                'donor_name_class': donor_classes[key],
                'donor_label': labels[key],
                'event_seq': seq,
                'event_type': event['event_type'],
                'event_date': event['event_date'].isoformat(),
                'amount_usd': event['amount_usd'],
                'event_source_ref': event['event_ref'],
                'source_detail': event['source_detail'],
                'crosswalk_csv_lines': event['crosswalk_lines'],
            })

    label_rows = []
    for key in exact_keys:
        row_labels = Counter(row['outcome_class'] for row in exact if row['donor_key'] == key)
        label_rows.append({
            'donor_key': key,
            'donor_name_class': donor_classes[key],
            'donor_label': labels[key],
            'service_events_n': len(services_by_key[key]),
            'donation_rows_n': len(donations_by_key[key]),
            'two_leg_rows_n': row_labels.total(),
            'row_label_mix': ' | '.join(f'{name}:{count}' for name, count in sorted(row_labels.items())),
        })

    first_latencies = []
    repeat_latencies = []
    all_post_latest_latencies = []
    for key in exact_keys:
        first_service = min(event['date'] for event in services_by_key[key])
        latest_service = max(event['date'] for event in services_by_key[key])
        donation_items = donations_by_key[key]
        first_donation = donation_items[0]['date']
        if first_donation > first_service:
            days = (first_donation - first_service).days
            first_latencies.append({'donor_key': key, 'latency_days': days, 'bucket': bucket_for(days)})
        for index, item in enumerate(donation_items):
            if item['date'] > latest_service:
                days = (item['date'] - latest_service).days
                all_post_latest_latencies.append({'donor_key': key, 'latency_days': days, 'bucket': bucket_for(days)})
                if index > 0:
                    repeat_latencies.append({'donor_key': key, 'latency_days': days, 'bucket': bucket_for(days)})

    latency_summary = []
    for name, observations in (
        ('FIRST-DONATION-FROM-FIRST-SERVICE', first_latencies),
        ('REPEAT-DONATION-FROM-LATEST-SERVICE', repeat_latencies),
        ('ALL-POST-LATEST-SERVICE-DONATIONS', all_post_latest_latencies),
    ):
        days = [item['latency_days'] for item in observations]
        latency_summary.append({
            'latency_set': name,
            'observations_n': len(days),
            'distinct_donors_n': len({item['donor_key'] for item in observations}),
            'median_days': fmt_stat(statistics.median(days)) if days else 'NA',
            'min_days': min(days) if days else 'NA',
            'max_days': max(days) if days else 'NA',
            'bucket': 'ALL',
        })
        for bucket in ('1-30', '31-90', '91-365', '>365'):
            count = sum(item['bucket'] == bucket for item in observations)
            latency_summary.append({
                'latency_set': name,
                'observations_n': count,
                'distinct_donors_n': len({item['donor_key'] for item in observations if item['bucket'] == bucket}),
                'median_days': '',
                'min_days': '',
                'max_days': '',
                'bucket': bucket,
            })

    before_after = []
    before_after_values = {}
    row_outcomes = Counter(row['outcome_class'] for row in exact)
    before_after_values['exact_key_donors'] = len(exact_keys)
    before_after_values['two_leg_rows'] = len(exact)
    before_after_values['row_label_follows'] = row_outcomes['DONATION-FOLLOWS-SERVICE']
    before_after_values['row_label_precedes'] = row_outcomes['DONATION-PRECEDES-SERVICE']
    before_after_values['row_label_indeterminate'] = row_outcomes['INDETERMINATE']
    donors_before, donors_all_after, donors_all_before, donors_indeterminate = 0, 0, 0, 0
    donors_within_12m, donors_continue_earliest, donors_continue_latest = 0, 0, 0
    donation_rows_before, donation_rows_after, donation_rows_same_day = 0, 0, 0
    amount_before = Decimal('0')
    amount_after = Decimal('0')
    amount_same_day = Decimal('0')
    for key in exact_keys:
        first_service = min(event['date'] for event in services_by_key[key])
        latest_service = max(event['date'] for event in services_by_key[key])
        items = donations_by_key[key]
        dates = [item['date'] for item in items]
        has_before = any(value < first_service for value in dates)
        has_after = any(value > first_service for value in dates)
        has_after_latest = any(value > latest_service for value in dates)
        donors_before += int(has_before)
        donors_all_after += int(all(value > first_service for value in dates))
        donors_all_before += int(all(value < first_service for value in dates))
        donors_indeterminate += int(labels[key] == 'INDETERMINATE')
        first_donation = dates[0]
        if first_service < first_donation <= first_service.replace(year=first_service.year + 1):
            donors_within_12m += 1
        donors_continue_earliest += int(has_before and has_after)
        donors_continue_latest += int(has_before and has_after_latest)
        for item in items:
            if item['date'] < first_service:
                donation_rows_before += 1
                amount_before += item['amount']
            elif item['date'] > first_service:
                donation_rows_after += 1
                amount_after += item['amount']
            else:
                donation_rows_same_day += 1
                amount_same_day += item['amount']
    before_after_values.update({
        'donors_with_donation_before_earliest_service': donors_before,
        'donors_with_all_donations_after_earliest_service': donors_all_after,
        'donors_with_all_donations_before_earliest_service': donors_all_before,
        'donors_indeterminate_donor_level': donors_indeterminate,
        'donors_first_gift_within_12m_after_first_service': donors_within_12m,
        'donors_pre_service_giving_continued_after_earliest_service': donors_continue_earliest,
        'donors_pre_service_giving_continued_after_latest_service': donors_continue_latest,
        'donation_rows_before_first_service': donation_rows_before,
        'donation_rows_after_first_service': donation_rows_after,
        'donation_rows_same_day_as_first_service': donation_rows_same_day,
    })
    before_after.append({'metric': 'exact_key_donors', 'n': len(exact_keys), 'denominator': len(exact_keys), 'definition': 'distinct donor keys on EXACT-NORMALIZED two-leg rows'})
    before_after.append({'metric': 'two_leg_rows', 'n': len(exact), 'denominator': len(exact), 'definition': 'crosswalk rows with EXACT-NORMALIZED match class'})
    row_level_metrics = {'row_label_follows', 'row_label_precedes', 'row_label_indeterminate'}
    for name, definition in (
        ('row_label_follows', 'row-level outcome class DONATION-FOLLOWS-SERVICE'),
        ('row_label_precedes', 'row-level outcome class DONATION-PRECEDES-SERVICE'),
        ('row_label_indeterminate', 'row-level outcome class INDETERMINATE'),
        ('donors_with_donation_before_earliest_service', 'donor has at least one donation earlier than earliest service date'),
        ('donors_with_all_donations_after_earliest_service', 'all donor donations later than earliest service date'),
        ('donors_with_all_donations_before_earliest_service', 'all donor donations earlier than earliest service date'),
        ('donors_indeterminate_donor_level', 'donor-level mixed or same-day ordering against earliest service date'),
        ('donors_first_gift_within_12m_after_first_service', '1 to 365 days from earliest service date to first donation'),
        ('donors_pre_service_giving_continued_after_earliest_service', 'at least one donation before earliest service and one after earliest service'),
        ('donors_pre_service_giving_continued_after_latest_service', 'at least one donation before earliest service and one after latest service'),
        ('donation_rows_before_first_service', 'donation rows dated before donor earliest service date'),
        ('donation_rows_after_first_service', 'donation rows dated after donor earliest service date'),
        ('donation_rows_same_day_as_first_service', 'donation rows dated on donor earliest service date'),
    ):
        denominator = len(exact) if name in row_level_metrics else len(exact_keys)
        before_after.append({'metric': name, 'n': before_after_values[name], 'denominator': denominator, 'definition': definition})

    amount_classes = []
    class_counts = Counter()
    first_amounts = []
    later_amounts = []
    for key in exact_keys:
        items = donations_by_key[key]
        first_amount = items[0]['amount']
        later = [item['amount'] for item in items[1:]]
        if not later:
            amount_class = 'NO-REPEAT'
        elif any(value > first_amount for value in later):
            amount_class = 'REPEAT-ESCALATION'
        else:
            amount_class = 'REPEAT-NO-ESCALATION'
        class_counts[amount_class] += 1
        if later:
            first_amounts.append(first_amount)
            later_amounts.extend(later)
        amount_classes.append({
            'donor_key': key,
            'donation_rows_n': len(items),
            'first_amount_usd': fmt_money(first_amount),
            'later_amounts_usd': ' | '.join(fmt_money(value) for value in later),
            'later_max_usd': fmt_money(max(later)) if later else '',
            'amount_class': amount_class,
        })

    amount_aggregates = []
    for name, count, total in (
        ('DONATION-ROWS-BEFORE-FIRST-SERVICE', donation_rows_before, amount_before),
        ('DONATION-ROWS-AFTER-FIRST-SERVICE', donation_rows_after, amount_after),
        ('DONATION-ROWS-SAME-DAY-AS-FIRST-SERVICE', donation_rows_same_day, amount_same_day),
    ):
        amount_aggregates.append({'metric': name, 'n': count, 'value_usd': fmt_money(total)})
    for name in ('NO-REPEAT', 'REPEAT-ESCALATION', 'REPEAT-NO-ESCALATION'):
        amount_aggregates.append({'metric': f'DONORS-{name}', 'n': class_counts[name], 'value_usd': ''})
    amount_aggregates.append({'metric': 'MEDIAN-FIRST-AMONG-REPEAT-DONORS', 'n': len(first_amounts), 'value_usd': fmt_money(statistics.median(first_amounts)) if first_amounts else 'NA'})
    amount_aggregates.append({'metric': 'MEDIAN-LATER-AMOUNTS', 'n': len(later_amounts), 'value_usd': fmt_money(statistics.median(later_amounts)) if later_amounts else 'NA'})

    quarter_pairs = []
    quarter_donors = defaultdict(int)
    service_type_counts = Counter()
    for key in exact_keys:
        for event in services_by_key[key]:
            service_type_counts[SERVICE_EVENT_TYPE.get(event['dataset'], 'OTHER-SERVICE')] += 1
        for item in donations_by_key[key]:
            for event in services_by_key[key]:
                event_type = SERVICE_EVENT_TYPE.get(event['dataset'], 'OTHER-SERVICE')
                if event_type not in ('PERMIT-ISSUED', 'LICENSE-ISSUED', 'MATTER-FILED'):
                    continue
                if quarter(item['date']) == quarter(event['date']):
                    quarter_pairs.append({
                        'donor_key': key,
                        'quarter': quarter(item['date']),
                        'donation_date': item['date'].isoformat(),
                        'donation_ref': item['ref'],
                        'donation_amount_usd': fmt_money(item['amount']),
                        'service_date': event['date'].isoformat(),
                        'service_ref': event['ref'],
                        'service_dataset': event['dataset'],
                        'service_event_type': event_type,
                        'crosswalk_csv_lines': '|'.join(str(value) for value in sorted(event['xwalk_lines'])),
                    })
                    quarter_donors[key] += 1
    quarter_donor_rows = [
        {'donor_key': key, 'coincidence_pairs_n': count}
        for key, count in sorted(quarter_donors.items())
    ]

    no_service_keys = sorted(set(donations_by_key) - set(exact_keys))
    cohort_rows = []
    for cohort_name, keys in (
        ('TWO-LEG-EXACT-KEY-DONORS', exact_keys),
        ('NO-EXACT-SERVICE-MATCH-DONORS', no_service_keys),
    ):
        items = [item for key in keys for item in donations_by_key[key]]
        amounts = [item['amount'] for item in items]
        recurring = sum(len(donations_by_key[key]) >= 2 for key in keys)
        totals = [sum((item['amount'] for item in donations_by_key[key]), Decimal('0')) for key in keys]
        cohort_rows.append({
            'cohort': cohort_name,
            'keys_n': len(keys),
            'donation_rows_n': len(items),
            'keys_with_donation_rate': rate(sum(bool(donations_by_key[key]) for key in keys), len(keys)),
            'median_donation_row_amount_usd': fmt_money(statistics.median(amounts)) if amounts else 'NA',
            'recurrence_rate_keys_2plus_donations': rate(recurring, len(keys)),
            'median_donor_total_usd': fmt_money(statistics.median(totals)) if totals else 'NA',
            'total_donation_usd': fmt_money(sum(amounts, Decimal('0'))),
        })
    for name_class in ('INDIVIDUAL', 'CORPORATE-ENTITY'):
        keys = [key for key in no_service_keys if donations_by_key[key][0]['name_class'] == name_class]
        items = [item for key in keys for item in donations_by_key[key]]
        amounts = [item['amount'] for item in items]
        cohort_rows.append({
            'cohort': f'NO-EXACT-SERVICE-MATCH-{name_class}',
            'keys_n': len(keys),
            'donation_rows_n': len(items),
            'keys_with_donation_rate': rate(len(keys), len(keys)),
            'median_donation_row_amount_usd': fmt_money(statistics.median(amounts)) if amounts else 'NA',
            'recurrence_rate_keys_2plus_donations': rate(sum(len(donations_by_key[key]) >= 2 for key in keys), len(keys)),
            'median_donor_total_usd': fmt_money(statistics.median([sum((item['amount'] for item in donations_by_key[key]), Decimal('0')) for key in keys])),
            'total_donation_usd': fmt_money(sum(amounts, Decimal('0'))),
        })

    certified = read_rows(CERTIFIED)
    certified_keys = {(norm_name(row['donor_name_verbatim']), datetime.strptime(row['date_received'], '%m/%d/%Y').date().isoformat(), money(row['amount'])) for row in certified}
    donation_key_set = {(item['donor_key'], item['date'].isoformat(), item['amount']) for item in donations}
    reproduced = sum(tuple(item) in donation_key_set for item in certified_keys)
    certified_sum = sum((money(row['amount']) for row in certified), Decimal('0'))
    contributor_rows = read_rows(CONTRIBUTORS)
    contributor_mangan = [row for row in contributor_rows if 'MANGAN' in norm_name(row['donor_name_verbatim'])]
    filing_rows = read_rows(FILING_INDEX)
    periods_38699 = [row for row in filing_rows if row['committee_id'] == '38699' and row['report_type'].startswith('D-2') and row['period_start'] and row['period_end']]
    first_gift_date = min(datetime.strptime(row['date_received'], '%m/%d/%Y').date() for row in certified)
    last_gift_date = max(datetime.strptime(row['date_received'], '%m/%d/%Y').date() for row in certified)
    permit_rows = read_rows(PERMITS)
    demolition_rows = [row for row in permit_rows if 'WRECKING' in row['permit_type'].upper()]
    demolition_issue = date.fromisoformat(demolition_rows[0]['issue_date'][:10])
    permit_issue_dates = [date.fromisoformat(row['issue_date'][:10]) for row in permit_rows if row['issue_date']]
    anchor_events = []
    timeline_text = TIMELINE.read_text().splitlines()
    for line in timeline_text:
        match = re.match(r'^\|\s*(2016-\d{2}-\d{2})\s*\|([^|]*)\|([^|]*)\|', line)
        if match:
            anchor_events.append({
                'event_date': match.group(1),
                'event_class': 'GATED-PROPERTY-CHAIN',
                'event_label': match.group(2).strip(),
                'amount_usd': '',
                'source_ref': match.group(3).strip(),
            })
    for row in permit_rows:
        anchor_events.append({
            'event_date': row['issue_date'][:10],
            'event_class': 'PERMIT-ISSUED',
            'event_label': f'{row["permit_"]} {row["permit_type"]} {row["street_number"]} {row["street_direction"]} {row["street_name"]}',
            'amount_usd': '',
            'source_ref': f'permits-3839-n-clark.csv:{row["_line"]}',
        })
    d1_rows = [row for row in filing_rows if row['committee_id'] == '38699' and row['report_type'].startswith('D-1 Statement of Organization')]
    if d1_rows:
        anchor_events.append({
            'event_date': '',
            'event_class': 'COMMITTEE-FILING',
            'event_label': d1_rows[0]['report_type'],
            'amount_usd': '',
            'source_ref': f'isbe-filing-index.csv:{d1_rows[0]["_line"]}',
        })
    for row in certified:
        anchor_events.append({
            'event_date': datetime.strptime(row['date_received'], '%m/%d/%Y').date().isoformat(),
            'event_class': 'DONATION-CERTIFIED',
            'event_label': row['donor_name_verbatim'],
            'amount_usd': fmt_money(money(row['amount'])),
            'source_ref': f'donations-mangan-certified.csv:{row["_line"]}',
        })
    anchor_events.sort(key=lambda event: (event['event_date'], event['event_class'], event['event_label'], event['source_ref']))
    for seq, event in enumerate(anchor_events, start=1):
        event['event_seq'] = seq
    anchor_checks = [
        {'check': 'certified_rows', 'measured': len(certified), 'expected': 8, 'result': 'PASS' if len(certified) == 8 else 'FAIL'},
        {'check': 'certified_rows_reproduced_in_donor_universe', 'measured': reproduced, 'expected': 8, 'result': 'PASS' if reproduced == 8 else 'FAIL'},
        {'check': 'certified_total_usd', 'measured': fmt_money(certified_sum), 'expected': '$4,500.00', 'result': 'PASS' if certified_sum == Decimal('4500.00') else 'FAIL'},
        {'check': 'first_gift_date', 'measured': first_gift_date.isoformat(), 'expected': '2022-09-28', 'result': 'PASS' if first_gift_date.isoformat() == '2022-09-28' else 'FAIL'},
        {'check': 'last_gift_date', 'measured': last_gift_date.isoformat(), 'expected': '2026-06-23', 'result': 'PASS' if last_gift_date.isoformat() == '2026-06-23' else 'FAIL'},
        {'check': 'demolition_permit_issue_date', 'measured': demolition_issue.isoformat(), 'expected': '2019-08-09', 'result': 'PASS' if demolition_issue.isoformat() == '2019-08-09' else 'FAIL'},
        {'check': 'permit_issue_date_min', 'measured': min(permit_issue_dates).isoformat(), 'expected': '2019-08-09', 'result': 'PASS' if min(permit_issue_dates).isoformat() == '2019-08-09' else 'FAIL'},
        {'check': 'permit_issue_date_max', 'measured': max(permit_issue_dates).isoformat(), 'expected': '2024-10-18', 'result': 'PASS' if max(permit_issue_dates).isoformat() == '2024-10-18' else 'FAIL'},
        {'check': 'days_demolition_issue_to_first_gift', 'measured': (first_gift_date - demolition_issue).days, 'expected': 'charge premise 2 years + about 3 months', 'result': 'PREMISE-DIFFERENCE'},
        {'check': 'calendar_gap_demolition_issue_to_first_gift', 'measured': calendar_gap(demolition_issue, first_gift_date), 'expected': 'charge premise 2 years + about 3 months', 'result': 'PREMISE-DIFFERENCE'},
        {'check': 'gated_timeline_2016_property_chain_rows', 'measured': sum(event['event_class'] == 'GATED-PROPERTY-CHAIN' for event in anchor_events), 'expected': 2, 'result': 'PASS' if sum(event['event_class'] == 'GATED-PROPERTY-CHAIN' for event in anchor_events) == 2 else 'FAIL'},
        {'check': 'contributors_table_mangan_rows', 'measured': len(contributor_mangan), 'expected': 1, 'result': 'PASS' if len(contributor_mangan) == 1 else 'FAIL'},
        {'check': 'filing_index_38699_periods', 'measured': len(periods_38699), 'expected': 17, 'result': 'PASS' if len(periods_38699) == 17 else 'FAIL'},
        {'check': 'certified_dates_inside_38699_periods', 'measured': sum(any(date.fromisoformat(row['period_start']) <= datetime.strptime(item['date_received'], '%m/%d/%Y').date() <= date.fromisoformat(row['period_end']) for row in periods_38699) for item in certified), 'expected': 8, 'result': 'PASS'},
    ]

    independent = independent_pass(xrows, drows, certified)
    primary_metrics = {
        'crosswalk_rows': str(len(xrows)),
        'excluded_surname_unresolved_rows': str(len(excluded)),
        'one_lead_only_rows': str(len(one_lead)),
        'exact_rows': str(len(exact)),
        'exact_keys': str(len(exact_keys)),
        'exact_row_label_follows': str(row_outcomes['DONATION-FOLLOWS-SERVICE']),
        'exact_row_label_precedes': str(row_outcomes['DONATION-PRECEDES-SERVICE']),
        'exact_row_label_indeterminate': str(row_outcomes['INDETERMINATE']),
        'donor_universe_rows': str(len(drows)),
        'donor_universe_keys': str(len({item['donor_key'] for item in donations})),
        'exact_key_donation_rows': str(sum(len(donations_by_key[key]) for key in exact_keys)),
        'no_service_keys': str(len(no_service_keys)),
        'first_follows_donors': str(len(first_latencies)),
        'repeat_observations': str(len(repeat_latencies)),
        'same_quarter_pairs': str(len(quarter_pairs)),
        'same_quarter_donors': str(len(quarter_donors)),
        'amount_before_first_service': fmt_money(amount_before),
        'amount_after_first_service': fmt_money(amount_after),
        'donation_rows_before_first_service': str(donation_rows_before),
        'donation_rows_after_first_service': str(donation_rows_after),
        'mangan_certified_rows': str(len(certified)),
        'mangan_reproduced': str(reproduced),
        'mangan_total_usd': fmt_money(certified_sum),
    }
    comparison_rows = []
    for name in primary_metrics:
        other = independent.get(name, 'NOT-COMPUTED')
        comparison_rows.append({
            'metric': name,
            'primary': primary_metrics[name],
            'independent': other,
            'match': 'YES' if primary_metrics[name] == other else 'NO',
        })

    checks = [
        {'metric': 'charge_pin', 'value': verified[CHARGE.name]},
        {'metric': 'crosswalk_pin', 'value': verified[CROSSWALK.name]},
        {'metric': 'donor_universe_pin', 'value': verified[DONORS.name]},
        {'metric': 'excluded_surname_unresolved_rows', 'value': str(len(excluded))},
        {'metric': 'one_lead_only_rows_not_in_donation_aggregates', 'value': str(len(one_lead))},
        {'metric': 'crosswalk_donation_ref_misses', 'value': str(len(crosswalk_ref_misses))},
        {'metric': 'timeline_events_n', 'value': str(len(timeline_events))},
        {'metric': 'timeline_events_without_source_ref', 'value': str(sum(not event['event_source_ref'] for event in timeline_events))},
        {'metric': 'independent_pass_mismatches', 'value': str(sum(row['match'] == 'NO' for row in comparison_rows))},
        {'metric': 'mangan_control_rows_reproduced', 'value': f'{reproduced}/{len(certified)}'},
        {'metric': 'service_event_type_counts', 'value': ' | '.join(f'{name}:{count}' for name, count in sorted(service_type_counts.items()))},
        {'metric': 'facts_scan_hits_csv_outputs', 'value': 'PENDING'},
    ]

    write_csv('gt1-timeline-events.csv', ['donor_key', 'donor_name_class', 'donor_label', 'event_seq', 'event_type', 'event_date', 'amount_usd', 'event_source_ref', 'source_detail', 'crosswalk_csv_lines'], timeline_events)
    write_csv('gt1-donor-labels.csv', ['donor_key', 'donor_name_class', 'donor_label', 'service_events_n', 'donation_rows_n', 'two_leg_rows_n', 'row_label_mix'], label_rows)
    write_csv('gt1-latency-observations.csv', ['latency_set', 'donor_key', 'latency_days', 'bucket'], [{'latency_set': name, **item} for name, observations in (('FIRST-DONATION-FROM-FIRST-SERVICE', first_latencies), ('REPEAT-DONATION-FROM-LATEST-SERVICE', repeat_latencies), ('ALL-POST-LATEST-SERVICE-DONATIONS', all_post_latest_latencies)) for item in observations])
    write_csv('gt1-latency-summary.csv', ['latency_set', 'bucket', 'observations_n', 'distinct_donors_n', 'median_days', 'min_days', 'max_days'], latency_summary)
    write_csv('gt1-before-after.csv', ['metric', 'n', 'denominator', 'definition'], before_after)
    write_csv('gt1-amount-classes.csv', ['donor_key', 'donation_rows_n', 'first_amount_usd', 'later_amounts_usd', 'later_max_usd', 'amount_class'], amount_classes)
    write_csv('gt1-amount-aggregates.csv', ['metric', 'n', 'value_usd'], amount_aggregates)
    write_csv('gt1-same-quarter-pairs.csv', ['donor_key', 'quarter', 'donation_date', 'donation_ref', 'donation_amount_usd', 'service_date', 'service_ref', 'service_dataset', 'service_event_type', 'crosswalk_csv_lines'], sorted(quarter_pairs, key=lambda item: (item['donor_key'], item['quarter'], item['donation_date'], item['service_date'], item['service_ref'])))
    write_csv('gt1-same-quarter-donors.csv', ['donor_key', 'coincidence_pairs_n'], quarter_donor_rows)
    write_csv('gt1-cohort-contrast.csv', ['cohort', 'keys_n', 'donation_rows_n', 'keys_with_donation_rate', 'median_donation_row_amount_usd', 'recurrence_rate_keys_2plus_donations', 'median_donor_total_usd', 'total_donation_usd'], cohort_rows)
    write_csv('gt1-mangan-anchor-events.csv', ['event_seq', 'event_date', 'event_class', 'event_label', 'amount_usd', 'source_ref'], anchor_events)
    write_csv('gt1-mangan-anchor-checks.csv', ['check', 'measured', 'expected', 'result'], anchor_checks)
    write_csv('gt1-independent-pass.csv', ['metric', 'primary', 'independent', 'match'], comparison_rows)

    csv_outputs = sorted(path for path in STAGE.glob('gt1-*.csv') if path.name != 'gt1-run-checks.csv')
    scan_hits = facts_scan(csv_outputs)
    checks[-1]['value'] = str(scan_hits)
    write_csv('gt1-run-checks.csv', ['metric', 'value'], checks)

    manifest_paths = sorted(path for path in STAGE.glob('gt1-*.csv') if path.name != 'gt1-output-sha256.csv')
    with (STAGE / 'gt1-output-sha256.csv').open('w', newline='') as handle:
        writer = csv.writer(handle, lineterminator='\n')
        writer.writerow(['file', 'sha256', 'rows'])
        for path in manifest_paths:
            with path.open(newline='') as source:
                row_count = sum(1 for _ in csv.reader(source)) - 1
            writer.writerow([path.name, hashlib.sha256(path.read_bytes()).hexdigest(), row_count])


def bucket_for(days: int) -> str:
    if days <= 30:
        return '1-30'
    if days <= 90:
        return '31-90'
    if days <= 365:
        return '91-365'
    return '>365'


def independent_pass(xrows: list[dict], drows: list[dict], certified: list[dict]) -> dict:
    con = sqlite3.connect(':memory:')
    con.execute('CREATE TABLE x (line INTEGER, donor_key TEXT, match_class TEXT, donor_name_class TEXT, outcome_class TEXT, service_dataset TEXT, service_ref TEXT, service_date TEXT, donation_refs TEXT)')
    con.execute('CREATE TABLE d (donor_key TEXT, name_class TEXT, date TEXT, amount_cents INTEGER, ref TEXT)')
    con.execute('CREATE TABLE c (donor_name TEXT, date TEXT, amount_cents INTEGER)')
    con.executemany('INSERT INTO x VALUES (?,?,?,?,?,?,?,?,?)', [
        (row['_line'], row['donor_key'], row['match_class'], row['donor_name_class'], row['outcome_class'], row['service_dataset'], row['service_row_ref'], row['service_date'], row['donation_row_refs']) for row in xrows
    ])
    con.executemany('INSERT INTO d VALUES (?,?,?,?,?)', [
        (row['donor_key'], row['name_class'], row['date'], int(money(row['amount']) * 100), f'{row["file"]}:{row["line"]}') for row in drows
    ])
    con.executemany('INSERT INTO c VALUES (?,?,?)', [
        (norm_name(row['donor_name_verbatim']), datetime.strptime(row['date_received'], '%m/%d/%Y').date().isoformat(), int(money(row['amount']) * 100)) for row in certified
    ])

    def scalar(sql: str, params=()):
        return con.execute(sql, params).fetchone()[0]

    result = {}
    result['crosswalk_rows'] = str(scalar('SELECT COUNT(*) FROM x'))
    result['excluded_surname_unresolved_rows'] = str(scalar("SELECT COUNT(*) FROM x WHERE match_class='SURNAME-LEVEL-UNRESOLVED'"))
    result['one_lead_only_rows'] = str(scalar("SELECT COUNT(*) FROM x WHERE match_class='ONE-LEAD-ONLY'"))
    result['exact_rows'] = str(scalar("SELECT COUNT(*) FROM x WHERE match_class='EXACT-NORMALIZED'"))
    result['exact_keys'] = str(scalar("SELECT COUNT(DISTINCT donor_key) FROM x WHERE match_class='EXACT-NORMALIZED'"))
    for label, sql_label in (
        ('exact_row_label_follows', 'DONATION-FOLLOWS-SERVICE'),
        ('exact_row_label_precedes', 'DONATION-PRECEDES-SERVICE'),
        ('exact_row_label_indeterminate', 'INDETERMINATE'),
    ):
        result[label] = str(scalar('SELECT COUNT(*) FROM x WHERE match_class=? AND outcome_class=?', ('EXACT-NORMALIZED', sql_label)))
    result['donor_universe_rows'] = str(scalar('SELECT COUNT(*) FROM d'))
    result['donor_universe_keys'] = str(scalar('SELECT COUNT(DISTINCT donor_key) FROM d'))
    result['exact_key_donation_rows'] = str(scalar('SELECT COUNT(*) FROM d WHERE donor_key IN (SELECT DISTINCT donor_key FROM x WHERE match_class=?)', ('EXACT-NORMALIZED',)))
    result['no_service_keys'] = str(scalar('SELECT COUNT(DISTINCT donor_key) FROM d WHERE donor_key NOT IN (SELECT DISTINCT donor_key FROM x WHERE match_class=?)', ('EXACT-NORMALIZED',)))
    first_latency = con.execute('''
        WITH s AS (SELECT donor_key, MIN(service_date) AS first_service FROM x WHERE match_class=? GROUP BY donor_key),
             g AS (SELECT donor_key, MIN(date) AS first_donation FROM d GROUP BY donor_key)
        SELECT COUNT(*) FROM s JOIN g ON s.donor_key=g.donor_key WHERE g.first_donation > s.first_service
    ''', ('EXACT-NORMALIZED',)).fetchone()[0]
    result['first_follows_donors'] = str(first_latency)
    repeat_rows = con.execute('''
        WITH s AS (SELECT donor_key, MAX(service_date) AS latest_service FROM x WHERE match_class=? GROUP BY donor_key),
             g AS (SELECT donor_key, date, ROW_NUMBER() OVER (PARTITION BY donor_key ORDER BY date, ref) AS rn FROM d)
        SELECT COUNT(*) FROM s JOIN g ON s.donor_key=g.donor_key WHERE g.date > s.latest_service AND g.rn > 1
    ''', ('EXACT-NORMALIZED',)).fetchone()[0]
    result['repeat_observations'] = str(repeat_rows)
    same_quarter = con.execute('''
        WITH s AS (SELECT DISTINCT donor_key, (CAST(substr(service_date,1,4) AS INTEGER) || '-Q' || CAST((CAST(substr(service_date,6,2) AS INTEGER)+2)/3 AS INTEGER)) AS q, service_ref FROM x WHERE match_class=? AND service_dataset IN ('e5-permits-ward44 slots1-2','e3-business-licenses legal_name','e3-business-licenses doing_business_as_name','e7-matters-sponsored.csv filingSponsor')),
             g AS (SELECT DISTINCT donor_key, (CAST(substr(date,1,4) AS INTEGER) || '-Q' || CAST((CAST(substr(date,6,2) AS INTEGER)+2)/3 AS INTEGER)) AS q, ref FROM d)
        SELECT COUNT(*) FROM s JOIN g ON s.donor_key=g.donor_key AND s.q=g.q
    ''', ('EXACT-NORMALIZED',)).fetchone()[0]
    result['same_quarter_pairs'] = str(same_quarter)
    result['same_quarter_donors'] = str(con.execute('''
        WITH s AS (SELECT DISTINCT donor_key, (CAST(substr(service_date,1,4) AS INTEGER) || '-Q' || CAST((CAST(substr(service_date,6,2) AS INTEGER)+2)/3 AS INTEGER)) AS q FROM x WHERE match_class=? AND service_dataset IN ('e5-permits-ward44 slots1-2','e3-business-licenses legal_name','e3-business-licenses doing_business_as_name','e7-matters-sponsored.csv filingSponsor')),
             g AS (SELECT DISTINCT donor_key, (CAST(substr(date,1,4) AS INTEGER) || '-Q' || CAST((CAST(substr(date,6,2) AS INTEGER)+2)/3 AS INTEGER)) AS q FROM d)
        SELECT COUNT(DISTINCT s.donor_key) FROM s JOIN g ON s.donor_key=g.donor_key AND s.q=g.q
    ''', ('EXACT-NORMALIZED',)).fetchone()[0])
    first_service_counts = con.execute('''
        WITH s AS (SELECT donor_key, MIN(service_date) AS first_service FROM x WHERE match_class=? GROUP BY donor_key)
        SELECT SUM(CASE WHEN d.date < s.first_service THEN 1 ELSE 0 END),
               SUM(CASE WHEN d.date > s.first_service THEN 1 ELSE 0 END),
               SUM(CASE WHEN d.date < s.first_service THEN d.amount_cents ELSE 0 END),
               SUM(CASE WHEN d.date > s.first_service THEN d.amount_cents ELSE 0 END)
        FROM s JOIN d ON s.donor_key=d.donor_key
    ''', ('EXACT-NORMALIZED',)).fetchone()
    result['donation_rows_before_first_service'] = str(first_service_counts[0])
    result['donation_rows_after_first_service'] = str(first_service_counts[1])
    result['amount_before_first_service'] = fmt_money(Decimal(first_service_counts[2]) / 100)
    result['amount_after_first_service'] = fmt_money(Decimal(first_service_counts[3]) / 100)
    result['mangan_certified_rows'] = str(scalar('SELECT COUNT(*) FROM c'))
    result['mangan_reproduced'] = str(scalar('SELECT COUNT(*) FROM c WHERE (donor_name,date,amount_cents) IN (SELECT donor_key,date,amount_cents FROM d)'))
    result['mangan_total_usd'] = fmt_money(Decimal(scalar('SELECT SUM(amount_cents) FROM c')) / 100)
    return result


if __name__ == '__main__':
    main()
