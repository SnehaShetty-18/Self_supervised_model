"""
EcoVision AI — Batch Archive Retrofit Script
Scans all historical analysis runs in analysis_output/ and:
1. Generates and saves explanations.json for each run.
2. Updates or regenerates VISUAL_REPORT.html with full graph explanation cards.
"""

import sys
import os
import json
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from server import parse_single_run, ANALYSIS_OUTPUT_DIR
from utils.explanations import generate_graph_explanations
from utils.visual_report import create_interactive_report

def retrofit_all_archives():
    print("=" * 80)
    print("🚀 ECOVISION AI — RETROFITTING ALL HISTORICAL ARCHIVES WITH EXPLANATIONS")
    print("=" * 80)
    
    if not ANALYSIS_OUTPUT_DIR.exists():
        print(f"❌ Analysis output directory not found: {ANALYSIS_OUTPUT_DIR}")
        return

    subdirs = [p for p in ANALYSIS_OUTPUT_DIR.iterdir() if p.is_dir()]
    print(f"Found {len(subdirs)} historical run directories.\n")

    success_count = 0
    html_updated = 0

    for run_dir in subdirs:
        try:
            parsed = parse_single_run(run_dir)
            if not parsed:
                continue

            loc = parsed["location"]
            cond = parsed["condition"]
            start_yr = parsed["start_year"]
            end_yr = parsed["end_year"]
            metrics = parsed["metrics"]
            indicators = parsed["indicators_by_year"]

            # Generate explanations
            explanations = generate_graph_explanations(
                location=loc,
                condition=cond,
                start_year=start_yr,
                end_year=end_yr,
                metrics=metrics,
                indicators_by_year=indicators
            )

            # 1. Save explanations.json
            exp_path = run_dir / "explanations.json"
            with open(exp_path, "w", encoding="utf-8") as f:
                json.dump(explanations, f, indent=2, ensure_ascii=False)
            success_count += 1

            # 2. Update VISUAL_REPORT.html if feature files exist
            feature_files = {}
            for yr in parsed["years"]:
                feat_f = run_dir / f"features_{yr}.npy"
                if feat_f.exists():
                    feature_files[yr] = str(feat_f)

            report_file = run_dir / "VISUAL_REPORT.html"
            if feature_files and report_file.exists():
                try:
                    create_interactive_report(
                        analysis_dir=str(run_dir),
                        place_name=loc,
                        condition=cond,
                        start_year=start_yr,
                        end_year=end_yr,
                        feature_files=feature_files,
                        output_html=str(report_file),
                        explanations=explanations
                    )
                    html_updated += 1
                except Exception as ex:
                    print(f"   ⚠️ Could not re-render HTML for {run_dir.name}: {ex}")

            print(f"✅ [{run_dir.name}] Saved explanations.json" + (" & updated VISUAL_REPORT.html" if report_file.exists() and feature_files else ""))

        except Exception as e:
            print(f"❌ Error processing {run_dir.name}: {e}")

    print("\n" + "=" * 80)
    print(f"🎉 RETROFIT COMPLETED: {success_count}/{len(subdirs)} archives updated with explanations.json!")
    print(f"📄 {html_updated} interactive HTML reports updated with embedded explanation cards.")
    print("=" * 80)

if __name__ == "__main__":
    retrofit_all_archives()
