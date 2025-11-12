# NYC Traffic Anomaly Detection

**Hybrid deterministic + LLM approach for detecting and filtering traffic anomalies using NYC Open Data**

## 🎯 Project Goal

Demonstrate how combining traditional threshold-based monitoring with LLM context-awareness can dramatically reduce false positive alerts in traffic monitoring systems.

### The Problem

Traditional traffic monitoring sends alerts for every slowdown:
- Marathon happening? **15 ALERTS!**
- Street fair? **10 ALERTS!**
- Actual accident? **1 ALERT** (buried in noise)

### Our Solution

**Deterministic Analysis** (Fast, Cheap)
→ Identifies all anomalies based on thresholds

**LLM Trigger Logic** (Smart)
→ Decides if context analysis is needed

**LLM Analysis** (Context-Aware)
→ Filters false positives, identifies real issues

**Result**: "15 alerts → 3 real problems, 12 are marathon-related"

---

## 📊 Dataset

**NYC DOT Traffic Speeds NBE**
- **Dataset ID**: `i4gi-tjb9`
- **Domain**: data.cityofnewyork.us
- **Update Frequency**: ~15 minutes
- **Key Fields**: link_id, speed, data_as_of, borough, link_name
- **Coverage**: Real-time traffic speeds across NYC

---

## 🏗️ Project Structure

```
nyc-traffic-anomaly-detection/
├── .cursor/
│   └── mcp.json                 # MCP configuration
├── analysis/
│   ├── 1_deterministic.py       # Threshold-based detection
│   ├── 2_triggers.py            # LLM trigger logic
│   ├── 3_llm_analysis.py        # Context-aware analysis
│   ├── quick_demo.py            # 5-minute proof of concept
│   └── utils.py                 # Shared utilities
├── data/                        # Downloaded/cached data
├── results/
│   ├── alerts.json              # Deterministic alerts
│   ├── patterns.json            # Pattern analysis
│   ├── insights.md              # LLM insights
│   └── final_report.md          # Comparison report
├── docs/
│   └── dataset_notes.md         # Dataset documentation
└── README.md                    # This file
```

---

## 🚀 Quick Start

### Prerequisites

This project uses the [civic-ai-tools](https://github.com/npstorey/civic-ai-tools) infrastructure:

1. **Python 3.11+** and **uv**
2. **Node.js** (for OpenGov MCP Server)
3. **civic-ai-tools** cloned as sibling directory
4. **opengov-mcp-server** cloned and built

See [civic-ai-tools setup guide](https://github.com/npstorey/civic-ai-tools#-prerequisites) for details.

### Directory Structure

```
/Users/your-username/Code/
├── civic-ai-tools/                  # Infrastructure ✓
├── opengov-mcp-server/              # MCP server ✓
└── nyc-traffic-anomaly-detection/  # This project
```

### Installation

```bash
# Clone this repository
cd /Users/your-username/Code
git clone https://github.com/npstorey/nyc-traffic-anomaly-detection.git
cd nyc-traffic-anomaly-detection

# MCP configuration is ready at .cursor/mcp.json
# Open this directory in Cursor/Claude Code to activate MCPs
```

---

## 🎬 Running the Analysis

### Option 1: Quick Demo (5 Minutes)

Prove the concept with a focused analysis:

```bash
python analysis/quick_demo.py
```

**What it does**:
1. Queries 10 slowest traffic segments right now
2. Counts critical alerts (speed < 10 mph)
3. Checks for NYC events today
4. Shows which alerts are false positives

**Output**:
```
Without LLM: "ALERT! 15 segments critical!"
With LLM: "3 real issues, 12 are marathon-related"
```

### Option 2: Full Analysis Pipeline

Run the complete hybrid analysis:

```bash
# Step 1: Deterministic detection
python analysis/1_deterministic.py

# Step 2: Check if LLM needed
python analysis/2_triggers.py

# Step 3: If triggered, run LLM analysis
python analysis/3_llm_analysis.py

# View results
cat results/final_report.md
```

---

## 📈 Analysis Approach

### 1. Deterministic Analysis

**File**: `analysis/1_deterministic.py`

Applies fixed thresholds to traffic data:
- **Critical**: speed < 10 mph
- **Warning**: speed < 20 mph
- **Offline**: sensor status == -101

Groups alerts by borough and route.

**Output**: `results/alerts.json`

### 2. Trigger Logic

**File**: `analysis/2_triggers.py`

Decides if LLM analysis is cost-effective:
- **Trigger**: 5+ severe slowdowns in same area
- **Trigger**: Unusual temporal patterns
- **Skip**: Isolated incidents, off-peak slowdowns

**Output**: Decision + context for LLM

### 3. LLM Context Analysis

**File**: `analysis/3_llm_analysis.py`

Uses Claude with OpenGov MCP Companion Skill to:
- Query for NYC events (marathons, parades, games)
- Cross-reference slowdown locations with event routes
- Identify false positives vs. real anomalies
- Provide actionable insights

**Output**: `results/insights.md` + `results/final_report.md`

---

## 🔑 Key Insights Demonstrated

### Traditional Monitoring (Deterministic Only)

```
🚨 ALERT: 15 critical slowdowns detected!
   - FDR Drive Southbound: 8 mph
   - 1st Avenue: 5 mph
   - East River Drive: 7 mph
   - [... 12 more ...]
```

→ Operations team investigates all 15
→ Wastes time on 12 marathon-related alerts
→ Real issues get lost in noise

### Hybrid Approach (Deterministic + LLM)

```
✅ Context: NYC Marathon active (routes: FDR, 1st Ave, ...)

📊 Analysis:
   - 12 alerts: Marathon-related (expected)
   - 3 alerts: Unrelated to marathon (investigate!)
     1. Brooklyn Bridge: Possible accident
     2. Queens Boulevard: Sensor malfunction
     3. West Side Highway: Construction backup

🎯 Action Needed: Investigate 3 real issues
```

→ Operations focuses on 3 real problems
→ 80% reduction in false positives
→ Faster response to actual issues

---

## 🛠️ Technical Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Data Source** | NYC Open Data (Socrata) | Real-time traffic speeds |
| **MCP Server** | OpenGov MCP Server | Query Socrata API |
| **Skill** | OpenGov MCP Companion | Guide LLM queries |
| **LLM** | Claude (via Claude Code) | Context-aware analysis |
| **Infrastructure** | civic-ai-tools | Reusable MCP/Skills setup |

---

## 📚 Documentation

- [Dataset Notes](docs/dataset_notes.md) - NYC DOT Traffic Speeds details
- [civic-ai-tools](https://github.com/npstorey/civic-ai-tools) - Infrastructure setup
- [OpenGov MCP Server](https://github.com/npstorey/opengov-mcp-server) - Socrata MCP

---

## 🎓 Lessons Learned

### What Works

✅ **Deterministic first**: Fast, cheap, catches everything
✅ **LLM for context**: Expensive but eliminates false positives
✅ **Trigger logic**: Balances cost vs. value
✅ **Hybrid approach**: Best of both worlds

### What Doesn't

❌ **LLM-only**: Too slow/expensive for real-time monitoring
❌ **Deterministic-only**: Too many false positives
❌ **No triggers**: Wasteful LLM calls on non-issues

---

## 🔮 Future Enhancements

- [ ] Historical event correlation (past marathons → expected patterns)
- [ ] Multi-city comparison (how does NYC compare?)
- [ ] Real-time dashboard (Streamlit + live data)
- [ ] Automated email alerts (only for LLM-confirmed issues)
- [ ] Weather integration (snow → expected slowdowns)

---

## 📝 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

- **NYC Department of Transportation** - Open data access
- **civic-ai-tools** - Reusable MCP infrastructure
- **Anthropic** - Claude Code & MCP support

---

**Built with [civic-ai-tools](https://github.com/npstorey/civic-ai-tools)**

Demonstrating proper project structure and MCP workflow for civic data analysis.
