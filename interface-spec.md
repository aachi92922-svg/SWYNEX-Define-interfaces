# Interface Spec: Virtual Sensor (simulated)

Format: CSV with a header row, one reading per line. Sample data is hourly, in UTC.

| Field | Type | Unit | Rule | Example |
|---|---|---|---|---|
| sample_id | text | none | required | SAMPLE-0001 |
| timestamp | ISO 8601 text | UTC | required, YYYY-MM-DDTHH:MM:SSZ | 2026-01-01T08:00:00Z |
| sensor | text | none | voltage, current or temperature | voltage |
| value | number | depends on sensor | required, 0 to 100 | 42 |
| threshold | number | same as value | required, 0 to 100 | 60 |
| status | text | none | open, pending or closed | open |

## Units (assumed, not given in the supplied files)
- voltage: volts (V)
- current: amperes (A)
- temperature: degrees Celsius (degC)

## Behaviour
- Missing or invalid data is rejected with a reason. It is never silently replaced.
- A reading is "above threshold" when value > threshold. This does not change status.
