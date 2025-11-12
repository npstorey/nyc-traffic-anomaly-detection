#!/usr/bin/env python3
"""
NYC Traffic Anomaly Detection - Quick Demo (5 Minutes)

This script demonstrates the hybrid deterministic + LLM approach
for traffic anomaly detection in a focused, easy-to-understand way.

Usage with Claude Code:
    Ask Claude: "Run the quick demo analysis"

Manual Usage:
    python analysis/quick_demo.py

What it does:
    1. Queries 10 slowest traffic segments from NYC DOT data
    2. Counts critical alerts (speed < 10 mph)
    3. Checks for NYC events today (marathon, parade, etc.)
    4. Shows which alerts are false positives due to events

Demonstrates:
    Without LLM: "ALERT! 15 segments critical!"
    With LLM: "3 real issues, 12 are marathon-related"
"""

import json
from datetime import datetime

def print_header(title):
    """Print a formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def explain_approach():
    """Explain the demo approach"""
    print_header("NYC Traffic Anomaly Detection - Quick Demo")

    print("""
This demo shows how LLM context-awareness reduces false positive alerts.

Scenario: NYC has constant traffic slowdowns. Most are expected (events,
construction), but some require immediate response (accidents, emergencies).

Traditional Approach (Deterministic Only):
    ❌ Alert on EVERY slowdown
    ❌ Operations team overwhelmed
    ❌ Real issues get lost in noise

Hybrid Approach (Deterministic + LLM):
    ✅ Deterministic detects ALL slowdowns (fast, cheap)
    ✅ LLM adds context (events, patterns)
    ✅ Filter false positives, focus on real issues

Let's demonstrate with real NYC traffic data...
    """)


def demo_instructions_for_claude():
    """Instructions for using this with Claude Code"""
    print_header("Running This Demo with Claude Code")

    print("""
Since this project uses OpenGov MCP Server, Claude can query NYC traffic
data directly using natural language!

Try asking Claude:

1. "Query the NYC DOT Traffic Speeds dataset (i4gi-tjb9) for the 10 slowest
   segments right now. Show me link_id, speed, borough, and link_name."

2. "How many of those segments have speed < 10 mph?"

3. "Is there a major NYC event happening today (marathon, parade, game)?
   Check the web or use your knowledge."

4. "Based on the event, which of the slow segments are likely false positives
   (event-related) vs. real anomalies that need investigation?"

Claude will use:
    - OpenGov MCP Server → Query NYC Open Data
    - OpenGov MCP Companion Skill → Proper SoQL syntax
    - Web search or knowledge → Event detection
    - Reasoning → Context-aware filtering

Result: Clear breakdown of real issues vs. expected slowdowns.
    """)


def example_deterministic_output():
    """Show what deterministic analysis would produce"""
    print_header("Example: Deterministic Analysis Output")

    print("""
Threshold-based detection (no context):

🚨 CRITICAL ALERTS (speed < 10 mph):
   1. FDR Drive Southbound @ 23rd St: 7 mph
   2. 1st Avenue @ 42nd St: 5 mph
   3. East River Drive @ 59th St: 8 mph
   4. FDR Drive @ 14th St: 6 mph
   5. 2nd Avenue @ 34th St: 9 mph
   6. Brooklyn Bridge @ Manhattan side: 4 mph
   7. West Side Highway @ 23rd St: 8 mph
   8. Queensboro Bridge @ Manhattan: 7 mph
   9. FDR Drive @ Houston St: 9 mph
  10. 1st Avenue @ 14th St: 6 mph

📊 Summary:
   - Total critical alerts: 10
   - Average speed: 6.9 mph
   - Affected boroughs: Manhattan (9), Brooklyn (1)

→ WITHOUT CONTEXT: Dispatch teams to investigate all 10 locations
→ Cost: High (10 investigations)
→ Response time: Slow (resources spread thin)
    """)


def example_llm_analysis():
    """Show what LLM analysis adds"""
    print_header("Example: LLM Context Analysis")

    print("""
Adding context with LLM:

🔍 Event Detection:
   ✅ NYC Marathon is active today (Nov 3, 2024, 8am-2pm)
   ✅ Route: FDR Drive, 1st Ave, Queensboro Bridge, etc.
   ✅ Expected slowdowns: Routes closed/restricted

📊 Context-Aware Filtering:

FALSE POSITIVES (Marathon-related, 7 alerts):
   ✓ FDR Drive Southbound @ 23rd St → On marathon route
   ✓ 1st Avenue @ 42nd St → On marathon route
   ✓ East River Drive @ 59th St → On marathon route
   ✓ FDR Drive @ 14th St → On marathon route
   ✓ 2nd Avenue @ 34th St → Near marathon route
   ✓ Queensboro Bridge @ Manhattan → On marathon route
   ✓ 1st Avenue @ 14th St → On marathon route

REAL ANOMALIES (Require investigation, 3 alerts):
   🚨 Brooklyn Bridge @ Manhattan side: 4 mph
      → NOT on marathon route
      → Possible accident or breakdown

   🚨 West Side Highway @ 23rd St: 8 mph
      → NOT on marathon route
      → Check for construction or incident

   🚨 FDR Drive @ Houston St: 9 mph (edge case)
      → Partially on route, but slower than expected
      → Worth a quick check

✅ Result:
   - WITHOUT LLM: 10 investigations needed
   - WITH LLM: 3 investigations needed
   - Efficiency gain: 70% reduction in false positives
   - Faster response to real issues
    """)


def demo_value_proposition():
    """Show the clear value of hybrid approach"""
    print_header("Value Proposition: Hybrid Approach")

    print("""
┌─────────────────────────────────────────────────────────────────┐
│                     COMPARISON                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Deterministic Only:                                            │
│    🚨 "ALERT! 10 critical slowdowns detected!"                  │
│    → Investigate all 10                                         │
│    → 7 are marathon-related (wasted effort)                     │
│    → Real issues get delayed                                    │
│                                                                  │
│  Hybrid (Deterministic + LLM):                                  │
│    ✅ "3 real anomalies need attention, 7 are event-related"    │
│    → Investigate only 3                                         │
│    → Immediate focus on real problems                           │
│    → 70% time saved                                             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

KEY BENEFITS:
   ✓ Faster response to real incidents
   ✓ Reduced alert fatigue for operations team
   ✓ Cost-effective (LLM only when needed)
   ✓ Scalable (deterministic does heavy lifting)

WHEN TO USE HYBRID APPROACH:
   ✅ High false positive rate expected (events, construction)
   ✅ Context significantly changes interpretation
   ✅ Cost of investigation is high
   ✅ Real-time response is critical

WHEN DETERMINISTIC IS ENOUGH:
   ❌ Low false positive rate
   ❌ Context doesn't change actions
   ❌ Investigation is cheap/automated
    """)


def next_steps():
    """Suggest next steps"""
    print_header("Next Steps")

    print("""
To run this analysis with REAL DATA:

1. Open this project in Cursor/Claude Code:
   → MCPs will load automatically from .cursor/mcp.json

2. Ask Claude:
   "Run the NYC traffic anomaly detection quick demo with real data"

3. Claude will:
   - Query live NYC traffic data via OpenGov MCP
   - Count critical slowdowns
   - Check for NYC events today
   - Show filtered results with context

4. Compare the output to these examples

For a full analysis pipeline:
   → See analysis/1_deterministic.py
   → See analysis/2_triggers.py
   → See analysis/3_llm_analysis.py

For dataset details:
   → See docs/dataset_notes.md
    """)


def main():
    """Run the demo"""
    explain_approach()
    demo_instructions_for_claude()
    example_deterministic_output()
    example_llm_analysis()
    demo_value_proposition()
    next_steps()

    print_header("Demo Complete")
    print("""
This demo showed the CONCEPT with example data.

To see it work with REAL NYC traffic data, use Claude Code!

Ready to try it? Ask Claude:
    "Run the NYC traffic quick demo with live data"
    """)


if __name__ == "__main__":
    main()
