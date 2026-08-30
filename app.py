import os
import pandas as pd
import streamlit as st

from pipeline import load_all_cases, load_case, run_case
from data.evidence_manager import get_evidence_status, load_raw_evidence, get_evidence_for_case
from responsible_ai.review_manager import record_review, get_review_for_case, load_all_reviews
from dashboard.metrics import compute_metrics
from dashboard.charts import (
    category_bar_data,
    severity_bar_data,
    agreement_bar_data,
    decision_bar_data,
    checks_table_data,
)


# ============================================================
# 1. PAGE CONFIGURATION & STYLING
# ============================================================

st.set_page_config(
    page_title="NetSage AI — Cisco Troubleshooting System",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #64748B;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
    }
    .badge-pass {
        background-color: #DEF7EC;
        color: #03543F;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
    }
    .badge-fail {
        background-color: #FDE8E8;
        color: #9B1C1C;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
    }
    .badge-agree {
        background-color: #E1F5FE;
        color: #0277BD;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
    }
    .badge-disagree {
        background-color: #FFF3E0;
        color: #E65100;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# 2. DATASET INITIALIZATION
# ============================================================

DATA_PATH = "data/processed/cases.csv"

@st.cache_data
def get_cases_data():
    try:
        return pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        return None

cases_df = get_cases_data()

if cases_df is None:
    st.error(f"❌ Dataset not found at `{DATA_PATH}`. Please check file path.")
    st.stop()


# ============================================================
# 3. NAVIGATION & SIDEBAR
# ============================================================

with st.sidebar:
    st.title("🌐 NetSage AI")
    st.caption("AI-Assisted Cisco Network Troubleshooting")
    st.divider()

    navigation = st.radio(
        "Navigation",
        ["🔍 Case Diagnostics", "📊 System Analytics", "📁 Dataset Explorer"],
        index=0
    )

    st.divider()
    st.caption("⚙️ Environment Status")
    api_key_set = bool(os.getenv("GEMINI_API_KEY"))
    if api_key_set:
        st.success("Gemini API Key: Configured")
    else:
        st.warning("Gemini API Key: Not set in .env")

    st.info(f"Loaded {len(cases_df)} Troubleshooting Cases")


# ============================================================
# TAB 1: CASE DIAGNOSTICS & PIPELINE
# ============================================================

if navigation == "🔍 Case Diagnostics":
    st.markdown('<div class="main-title">🔍 Network Fault Diagnosis Pipeline</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Select a network case, inspect CLI evidence, run Gemini AI & rule verification, and record human reviews.</div>', unsafe_allow_html=True)

    # Top Selection Row
    col_filter1, col_filter2 = st.columns([1, 2])

    with col_filter1:
        concept_filter = st.selectbox(
            "Filter by Category",
            ["All"] + sorted(list(cases_df["concept"].unique()))
        )

    filtered_cases = cases_df if concept_filter == "All" else cases_df[cases_df["concept"] == concept_filter]

    with col_filter2:
        case_options = [
            f"{row['case_id']} - [{row['concept']}] {row['symptom'][:60]}..."
            for _, row in filtered_cases.iterrows()
        ]
        selected_option = st.selectbox("Select Case ID", case_options)
        selected_case_id = selected_option.split(" - ")[0]

    st.divider()

    # Load selected case details & evidence
    case_dict = load_case(selected_case_id)
    raw_evidence = load_raw_evidence(selected_case_id)
    evidence_meta = get_evidence_status(selected_case_id)

    # Case Info Banner
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Case ID", case_dict.get("case_id"))
    with c2:
        st.metric("Category", case_dict.get("concept"))
    with c3:
        st.metric("Severity", case_dict.get("severity"))
    with c4:
        st.metric("OSI Layer", case_dict.get("osi_layer"))

    # Problem Overview Expander / Columns
    with st.expander("📋 Case Details & Symptom Context", expanded=True):
        col_info1, col_info2 = st.columns(2)
        with col_info1:
            st.markdown(f"**Observed Symptom:** {case_dict.get('symptom')}")
            st.markdown(f"**Topology Note:** {case_dict.get('topology_note')}")
            st.markdown(f"**Fault Type:** `{case_dict.get('fault_type')}`")
        with col_info2:
            st.markdown(f"**Commands to Collect:** `{case_dict.get('evidence_commands')}`")
            st.markdown(f"**Packet Tracer Status:** `{case_dict.get('packet_tracer_status')}`")
            st.markdown(f"**Evidence Files on Disk:** `{evidence_meta['file_count']} file(s) ({evidence_meta['status']})`")

    # CLI Evidence Viewer
    st.subheader("🖥️ Cisco CLI Evidence")

    if raw_evidence:
        evidence_tabs = st.tabs(list(raw_evidence.keys()))
        for idx, (cmd, content) in enumerate(raw_evidence.items()):
            with evidence_tabs[idx]:
                st.code(content, language="text")
    else:
        st.warning("⚠️ No CLI evidence files found for this case in `data/evidence/`.")

    # Pipeline Run Section
    st.divider()
    st.subheader("⚙️ NetSage Analysis Pipeline")

    run_button = st.button("🚀 Run Full Pipeline Analysis", type="primary", use_container_width=True)

    # Store result in session state to survive UI interactions (e.g. human review form)
    session_key = f"result_{selected_case_id}"

    if run_button:
        with st.spinner("Executing pipeline: Evidence Parsing → Rule Checker → Gemini AI Diagnosis → Comparison..."):
            pipeline_result = run_case(selected_case_id)
            st.session_state[session_key] = pipeline_result

    # Display Pipeline Results if available
    if session_key in st.session_state:
        res = st.session_state[session_key]

        if not res.get("success"):
            st.error(f"❌ Pipeline Execution Failed at stage `{res.get('stage')}`: {res.get('error')}")
            if "raw_evidence" in res:
                st.info("Evidence was parsed, but AI or Rule checker encountered an issue.")
        else:
            st.success("✅ Pipeline execution completed successfully!")

            # ----------------------------------------------------
            # 1. AI DIAGNOSIS
            # ----------------------------------------------------
            st.write("### 🤖 Gemini AI Diagnosis")
            ai_data = res.get("ai_result", {})

            col_ai1, col_ai2 = st.columns([2, 1])

            with col_ai1:
                st.markdown(f"**Root Cause:** {ai_data.get('root_cause', 'N/A')}")
                st.markdown(f"**Detailed Diagnosis:** {ai_data.get('diagnosis', 'N/A')}")
                st.markdown(f"**Evidence Used:** {ai_data.get('evidence_used', 'N/A')}")

                st.markdown("**Expected vs Actual:**")
                st.info(f"Expected: {ai_data.get('expected', 'N/A')}  \nActual: {ai_data.get('actual', 'N/A')}")

            with col_ai2:
                conf = ai_data.get("confidence", 0)
                st.metric("AI Confidence", f"{conf}%")
                st.progress(min(max(int(conf), 0), 100) / 100.0)

                st.markdown(f"**AI Category:** `{res.get('ai_fault', 'UNKNOWN')}`")
                if ai_data.get("interface"):
                    st.markdown(f"**Implicated Interface:** `{ai_data.get('interface')}`")

            col_ai3, col_ai4 = st.columns(2)
            with col_ai3:
                st.markdown("**Recommended Fix:**")
                st.code(ai_data.get("recommended_fix", "None"), language="text")

            with col_ai4:
                st.markdown("**Verification Commands:**")
                ver_cmds = ai_data.get("verification_commands", [])
                if isinstance(ver_cmds, list):
                    st.code("\n".join(ver_cmds), language="text")
                else:
                    st.code(str(ver_cmds), language="text")

            if ai_data.get("uncertainty"):
                st.caption(f"⚠️ **Uncertainty / Notes:** {ai_data.get('uncertainty')}")

            # ----------------------------------------------------
            # 2. DETERMINISTIC RULE VERIFICATION
            # ----------------------------------------------------
            st.divider()
            st.write("### 📏 Deterministic Rule Checker Validation")
            rule_data = res.get("rule_result", {})
            rule_status = rule_data.get("status", "UNKNOWN")

            if rule_status == "PASS":
                st.success(f"**Overall Status:** PASS — {rule_data.get('message')}")
            elif rule_status == "FAIL":
                st.error(f"**Overall Status:** FAIL — {rule_data.get('message')}")
            elif rule_status == "INSUFFICIENT_EVIDENCE":
                st.warning(f"**Overall Status:** INSUFFICIENT EVIDENCE — {rule_data.get('message')}")
            else:
                st.info(f"**Overall Status:** {rule_status} — {rule_data.get('message')}")

            checks_df = checks_table_data(rule_data)
            if not checks_df.empty:
                st.dataframe(checks_df, use_container_width=True)

            # ----------------------------------------------------
            # 3. AI VS RULE COMPARISON
            # ----------------------------------------------------
            st.divider()
            st.write("### ⚖️ AI vs Deterministic Rule Comparison")

            comp = res.get("comparison", {})
            col_cmp1, col_cmp2, col_cmp3 = st.columns(3)

            with col_cmp1:
                st.metric("AI Fault Category", comp.get("ai_fault_category", "UNKNOWN"))
            with col_cmp2:
                st.metric("Rule Fault Category", comp.get("rule_fault_category", "UNKNOWN"))
            with col_cmp3:
                agreement = comp.get("agreement", "UNKNOWN")
                if agreement == "YES":
                    st.success("Agreement: YES")
                elif agreement == "NO":
                    st.error("Agreement: NO (Disagreement)")
                else:
                    st.warning(f"Agreement: {agreement}")

            st.markdown(f"**Comparison Summary:** {comp.get('message', '')}")
            if comp.get("fault_category_agreement"):
                st.caption(f"Category Alignment: `{comp.get('fault_category_agreement')}`")

            # ----------------------------------------------------
            # 4. RESPONSIBLE AI & HUMAN REVIEW
            # ----------------------------------------------------
            st.divider()
            st.write("### 👤 Responsible AI — Human Review")
            st.markdown("Record human evaluation decisions to validate AI performance and record corrections.")

            # Check existing review
            existing_review = get_review_for_case(selected_case_id)
            if existing_review:
                st.info(
                    f"ℹ️ Previously reviewed on `{existing_review.get('timestamp')}`: "
                    f"**{existing_review.get('decision')}** — {existing_review.get('comment', 'No comment')}"
                )

            with st.form(key=f"review_form_{selected_case_id}"):
                col_rev1, col_rev2 = st.columns([1, 2])

                with col_rev1:
                    decision = st.radio(
                        "Review Decision",
                        ["Accept", "Correct", "Reject", "Needs More Evidence"],
                        index=0
                    )

                with col_rev2:
                    correction_input = st.text_area(
                        "Human Correction (Required if 'Correct' selected)",
                        placeholder="Provide corrected diagnosis or root cause..."
                    )
                    comment_input = st.text_input(
                        "Reviewer Comment / Rationale",
                        placeholder="Optional comment..."
                    )

                submit_review = st.form_submit_button("💾 Save Human Review", use_container_width=True)

                if submit_review:
                    rev_res = record_review(
                        case_id=selected_case_id,
                        ai_result=res.get("ai_result"),
                        rule_result=res.get("rule_result"),
                        comparison=res.get("comparison"),
                        decision=decision,
                        correction=correction_input,
                        comment=comment_input
                    )
                    if rev_res.get("success"):
                        st.success("✅ Human review recorded successfully!")
                    else:
                        st.error(f"❌ Failed to record review: {rev_res.get('error')}")


# ============================================================
# TAB 2: SYSTEM ANALYTICS
# ============================================================

elif navigation == "📊 System Analytics":
    st.markdown('<div class="main-title">📊 System Analytics & Performance Metrics</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Evaluation metrics calculated from real evaluated cases and human review logs.</div>', unsafe_allow_html=True)

    reviews = load_all_reviews()
    metrics = compute_metrics(cases_df, reviews)

    # Metric summary cards
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        st.metric("Total Cases", metrics["total_cases"])
    with m2:
        st.metric("Evaluated Cases", metrics["reviewed_count"])
    with m3:
        acc = f"{metrics['ai_accuracy']}%" if metrics['ai_accuracy'] is not None else "N/A"
        st.metric("AI Accuracy", acc)
    with m4:
        agr = f"{metrics['agreement_rate']}%" if metrics['agreement_rate'] is not None else "N/A"
        st.metric("AI / Rule Agreement Rate", agr)
    with m5:
        st.metric("Insufficient Evidence Cases", metrics["insufficient_evidence_count"])

    if metrics.get("note"):
        st.info(f"💡 {metrics['note']}")

    st.divider()

    # Visualizations
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.subheader("Cases by Category")
        cat_df = category_bar_data(metrics["by_category"])
        st.bar_chart(cat_df.set_index("Category"))

    with col_chart2:
        st.subheader("Cases by Severity")
        sev_df = severity_bar_data(metrics["by_severity"])
        st.bar_chart(sev_df.set_index("Severity"))

    st.divider()

    col_chart3, col_chart4 = st.columns(2)

    with col_chart3:
        st.subheader("AI vs Rule Agreement Distribution")
        agr_df = agreement_bar_data(
            metrics["agreement_count"],
            metrics["disagreement_count"],
            metrics["unknown_count"]
        )
        st.bar_chart(agr_df.set_index("Result"))

    with col_chart4:
        st.subheader("Human Review Decisions")
        dec_df = decision_bar_data(metrics)
        st.bar_chart(dec_df.set_index("Decision"))

    # Log Table
    st.divider()
    st.subheader("📜 Human Review Log")
    if reviews:
        st.dataframe(pd.DataFrame(reviews), use_container_width=True)
    else:
        st.caption("No human review entries recorded yet.")


# ============================================================
# TAB 3: DATASET EXPLORER
# ============================================================

elif navigation == "📁 Dataset Explorer":
    st.markdown('<div class="main-title">📁 Troubleshooting Dataset Explorer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Inspect the complete 30-case Cisco troubleshooting dataset.</div>', unsafe_allow_html=True)

    # Search & Filter
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        search_query = st.text_input("🔍 Search Symptom or Concept", "")
    with col_s2:
        selected_concept = st.multiselect("Filter by Concept", list(cases_df["concept"].unique()))

    filtered_df = cases_df.copy()

    if search_query:
        filtered_df = filtered_df[
            filtered_df["symptom"].str.contains(search_query, case=False, na=False) |
            filtered_df["concept"].str.contains(search_query, case=False, na=False) |
            filtered_df["case_id"].str.contains(search_query, case=False, na=False)
        ]

    if selected_concept:
        filtered_df = filtered_df[filtered_df["concept"].isin(selected_concept)]

    st.markdown(f"**Showing {len(filtered_df)} of {len(cases_df)} cases**")
    st.dataframe(filtered_df, use_container_width=True)