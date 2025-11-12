# NYC DOT Traffic Speeds NBE - Dataset Documentation

## Overview

**Dataset Name**: DOT Traffic Speeds NBE
**Dataset ID**: `i4gi-tjb9`
**Domain**: data.cityofnewyork.us
**Category**: Transportation
**Owner**: NYC Department of Transportation
**Update Frequency**: Approximately every 15 minutes
**First Published**: 2014

**Dataset URL**: https://data.cityofnewyork.us/Transportation/DOT-Traffic-Speeds-NBE/i4gi-tjb9

---

## Dataset Description

Real-time traffic speed data collected from sensors across New York City's roadways. The dataset provides current speeds, travel times, and traffic status for major roads and highways.

**Use Cases**:
- Real-time traffic monitoring
- Anomaly detection (this project!)
- Historical trend analysis
- Route optimization
- Event impact assessment

---

## Schema

### Key Fields

| Field Name | Type | Description | Example |
|-----------|------|-------------|---------|
| **data_as_of** | DateTime | Timestamp of data collection | 2024-11-12T14:30:00 |
| **link_id** | Number | Unique identifier for road segment | 4614314 |
| **link_points** | Text | Geospatial coordinates | LINESTRING(...) |
| **encoded_poly_line** | Text | Encoded polyline for mapping | `abcd123...` |
| **encoded_poly_line_lvls** | Text | Polyline encoding levels | `AB...` |
| **owner** | Text | Agency responsible | DOT |
| **transcom_id** | Number | TRANSCOM system ID | 4614314 |
| **borough** | Text | NYC borough | Manhattan |
| **link_name** | Text | Human-readable name | FDR Drive Southbound |
| **speed** | Number | Current speed (mph) | 35.2 |
| **travel_time** | Number | Current travel time (seconds) | 142 |
| **status** | Number | Traffic status code | See below |
| **data_id** | Number | Record identifier | 123456 |
| **link_id_1** | Text | Alternative link ID | Link_4614314 |

### Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| **0** | Normal | Traffic flowing normally |
| **1** | Slow | Traffic moving slowly |
| **2** | Stop-and-Go | Heavy congestion |
| **-101** | Offline | Sensor not reporting |
| **-999** | Unknown | Status unknown |

---

## Sample Queries

### Get Current Slowest Segments

```soql
SELECT
  link_name,
  borough,
  speed,
  status,
  data_as_of
WHERE
  speed < 20 AND
  status >= 0
ORDER BY
  speed ASC
LIMIT 10
```

### Count Critical Alerts by Borough

```soql
SELECT
  borough,
  COUNT(*) as alert_count,
  AVG(speed) as avg_speed
WHERE
  speed < 10 AND
  status >= 0
GROUP BY
  borough
ORDER BY
  alert_count DESC
```

### Get Most Recent Update Time

```soql
SELECT
  MAX(data_as_of) as latest_update
```

### Find Offline Sensors

```soql
SELECT
  link_name,
  borough,
  status,
  data_as_of
WHERE
  status = -101
ORDER BY
  borough, link_name
```

---

## Data Quality Notes

### Known Issues

1. **Missing Data**: Some sensors occasionally go offline (status: -101)
2. **Delayed Updates**: Updates may be delayed during system maintenance
3. **Speed Accuracy**: Speeds are estimates based on sensor algorithms
4. **Coverage Gaps**: Not all roads have sensors (primarily major routes)

### Data Validation

When using this dataset, always:
- ✅ Filter out offline sensors (`status != -101`)
- ✅ Check data freshness (`data_as_of` timestamp)
- ✅ Validate speed ranges (0-80 mph typical)
- ✅ Handle null/missing values
- ✅ Account for update frequency (~15 min lag)

---

## Thresholds for Anomaly Detection

Based on NYC traffic patterns, suggested thresholds:

### Speed-Based Alerts

| Level | Threshold | Action |
|-------|-----------|--------|
| **Critical** | < 10 mph | Immediate investigation |
| **Warning** | < 20 mph | Monitor closely |
| **Normal** | ≥ 20 mph | No action |

### Time-Based Context

| Time Period | Adjust Threshold | Reason |
|------------|------------------|--------|
| **Rush Hour** (7-9am, 5-7pm) | -5 mph | Expected slower |
| **Late Night** (12-5am) | +5 mph | Normally faster |
| **Weekends** | +5 mph | Less congestion |

### Event-Based Context

| Event Type | Expected Impact | Areas Affected |
|-----------|-----------------|----------------|
| **Marathon** | Major slowdowns | Route + 2 blocks |
| **Parade** | Complete closures | Parade route |
| **Construction** | Persistent slow | Work zone |
| **Weather** (snow) | Citywide slow | All areas |

---

## Integration with Other Datasets

### Complementary NYC Open Data

- **NYC Events**: Official city events calendar
- **DOT Construction**: Planned roadwork
- **Weather Data**: Historical weather conditions
- **311 Complaints**: Citizen-reported traffic issues
- **Accidents**: NYPD motor vehicle collision data

### Cross-Reference Examples

```soql
-- Check if slow speed correlates with 311 complaints
-- (requires joining datasets in analysis)

-- Traffic data
SELECT link_name, speed, data_as_of
FROM i4gi-tjb9
WHERE speed < 10

-- 311 data (erm2-nwe9)
SELECT complaint_type, created_date, incident_address
FROM erm2-nwe9
WHERE complaint_type = 'Traffic Signal Condition'
```

---

## API Access Notes

### Using OpenGov MCP Server

This project uses the OpenGov MCP Server to query this dataset:

```json
{
  "dataset": "i4gi-tjb9",
  "domain": "data.cityofnewyork.us",
  "query": {
    "$select": "link_name,speed,borough",
    "$where": "speed < 10",
    "$order": "speed ASC",
    "$limit": "10"
  }
}
```

### Rate Limits

- **Without App Token**: 1,000 requests/day
- **With App Token**: Higher limits (get token at data.cityofnewyork.us)
- **Recommended**: Cache data locally, use app token for production

### Caching Strategy

For this analysis:
- ✅ Cache deterministic queries (threshold-based)
- ✅ Fresh queries for LLM analysis (need current context)
- ✅ Store snapshots for historical comparison

---

## Historical Context

### Dataset History

- **2014**: Dataset first published
- **2016**: Expanded sensor coverage
- **2020**: Reduced coverage during COVID-19
- **2023**: Full coverage restored
- **2024**: Enhanced real-time updates

### Traffic Pattern Changes

- **COVID Impact**: 40% reduction in average speeds (2020-2021)
- **Recovery**: Gradual return to pre-COVID patterns (2022-2024)
- **Current**: Near pre-pandemic levels with some variations

---

## References

- [NYC DOT Traffic Data Portal](https://data.cityofnewyork.us/browse?category=Transportation)
- [Socrata Open Data API Documentation](https://dev.socrata.com/)
- [NYC DOT Real-Time Traffic Map](https://www.nyc.gov/html/dot/html/motorist/trafficcam.shtml)

---

## Changelog

### 2024-11-12
- Initial documentation for traffic anomaly detection project
- Added sample queries and thresholds
- Documented integration with OpenGov MCP

---

**Maintained by**: NYC Traffic Anomaly Detection Project
**Last Updated**: 2024-11-12
