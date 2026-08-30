# NetSage-AI — AI-Assisted Cisco Network Troubleshooting System

NetSage-AI is an end-to-end AI-assisted Cisco networking troubleshooting system designed for educational Cisco Packet Tracer scenarios.

It combines **Gemini AI diagnosis** with **deterministic Python rule validation** and **human review** to evaluate and improve AI-assisted network troubleshooting across 30 networking cases.

---

## 📐 End-to-End Pipeline Architecture

```
Cisco Packet Tracer Topology / Fault Scenario
                   ↓
     Cisco CLI Evidence Collection (.txt files)
                   ↓
          Evidence Parser Layer
          (parse_evidence)
         /               \
        ↓                 ↓
Deterministic Rules     Gemini AI Diagnosis
   (checker.py)        (diagnosis.py)
        \                 /
         ↓               ↓
      AI vs Deterministic Comparison
              (comparison.py)
                   ↓
         Human Review & Feedback
           (review_manager.py)
                   ↓
       Streamlit Interactive Dashboard
                  &
      Evaluation / Analytics Engine
```

---

## 🛠️ Technology Stack

- **Core Logic:** Python 3.10+
- **AI Framework:** `google-genai` (Google Gemini API)
- **Data Engine:** Pandas
- **Rule Engine:** Custom deterministic Python network verification module (`rule_checker/`)
- **Dashboard UI:** Streamlit
- **Testing:** Pytest
- **Environment:** Windows PowerShell, `.venv`

---

## 📁 Repository Folder Structure

```
NetSage-AI/
├── ai/                         # Gemini AI modules
│   ├── gemini_client.py        # Gemini client initialization & API calls
│   ├── diagnosis.py           # Diagnosis orchestrator
│   ├── response_parser.py     # JSON response cleaner & parser
│   ├── fault_classifier.py    # AI category normalization & matching
│   └── comparison.py          # AI vs Rule agreement comparison
├── rule_checker/               # Deterministic rule verification engine
│   ├── checker.py             # Central controller for rule validation
│   ├── evidence_parser.py     # Cisco CLI output parser
│   ├── utils.py               # Checker utility functions
│   └── checks/                # Specialized domain checks
│       ├── vlan_checks.py
│       ├── ip_checks.py
│       ├── interface_checks.py
│       ├── routing_checks.py
│       └── service_checks.py  # DHCP, DNS, ACL, NAT, Wireless checks
├── data/                       # Dataset & Evidence Layer
│   ├── processed/
│   │   └── cases.csv          # 30 troubleshooting cases dataset
│   ├── evidence/              # Per-case Cisco CLI evidence folders (C001 - C030)
│   └── evidence_manager.py    # Evidence loader, parser, & status layer
├── responsible_ai/             # Human review & safety compliance
│   ├── review_manager.py      # Responsible AI review recorder
│   ├── review_log.csv         # Permanent log of human evaluations
│   └── human_corrections.csv # Recorded human corrections
├── dashboard/                  # Dashboard metrics & visualization
│   ├── metrics.py             # Empirical metric calculations
│   └── charts.py              # Chart DataFrames & UI helpers
├── packet_tracer/              # Packet Tracer topologies by category
│   ├── cases/                 # Dedicated .pkt files (C001.pkt - C030.pkt)
│   ├── 01_vlan/ ... 08_wireless/
│   ├── LAB_INVENTORY.csv
│   └── RESOURCE_STATUS.md
├── prompts/                    # System & diagnosis prompts
│   ├── system_prompt.md
│   ├── diagnose_prompt.md
│   └── examples/              # Worked examples for reference
├── tests/                      # Pytest unit & integration test suite
├── pipeline.py                 # Core orchestration layer (run_case / load_case)
├── app.py                      # Streamlit interactive web application
├── requirements.txt            # Python dependencies
└── README.md                   # Documentation
```

---

## 🚀 Setup & Installation Instructions

### 1. Prerequisites
- Python 3.10 or higher
- Git

### 2. Environment Setup
```powershell
# Clone the repository (or navigate to existing directory)
cd d:\Netsage-AI

# Create virtual environment if not already created
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Configuration (`.env`)
Create a `.env` file in the project root directory:
```ini
GEMINI_API_KEY=your_actual_gemini_api_key_here
GEMINI_MODEL=gemini-2.0-flash
```
> 🔒 **Security Notice:** Never commit `.env` or print API keys in logs. `.env` is included in `.gitignore`.

---

## 💻 How to Run the System

### 1. Launch the Streamlit Dashboard
```powershell
.\.venv\Scripts\streamlit run app.py
```
Open your browser at `http://localhost:8501`.

### 2. Run the Automated Test Suite
```powershell
.\.venv\Scripts\python -m pytest tests/ -v
```

---

## 📡 Packet Tracer & Evidence Workflow

1. **Topology Setup:** Open a Packet Tracer lab file in `packet_tracer/`.
2. **Inject Fault:** Configure the planned troubleshooting scenario (e.g. C001 wrong VLAN assignment).
3. **Capture Evidence:** Execute diagnostic commands (`show vlan brief`, `show interfaces status`, `show ip interface brief`, `show ip route`, `ping`, `show ip nat translations`, `show access-lists`).
4. **Save Evidence Files:** Save raw text outputs into `data/evidence/C0xx/`:
   - `show_vlan_brief.txt`
   - `show_interfaces_status.txt`
   - `show_ip_interface_brief.txt`
   - `show_ip_route.txt`
   - `ping.txt`
   - `show_ip_nat_translations.txt`
   - `show_access_lists.txt`
5. **Validation:** The `evidence_manager` automatically discovers, loads, and parses new `.txt` files without requiring code modifications.

---

## 🤖 AI Diagnosis Workflow

1. **Input:** `pipeline.run_case(case_id)` loads case metadata and CLI evidence.
2. **Ground Truth Protection:** Ground-truth fault columns (`expected_fault`, `fault_type`) are **never** passed to Gemini.
3. **Prompt Construction:** Combines system instructions, symptom, topology note, and CLI output into structured markdown prompt.
4. **Gemini Execution:** `gemini_client.generate_diagnosis()` sends request to Gemini with `response_mime_type="application/json"`.
5. **Response Parsing:** `response_parser.parse_response()` cleans fences and validates JSON fields (`root_cause`, `confidence`, `verification_commands`, `recommended_fix`, `uncertainty`).

---

## 📏 Deterministic Rule-Checking Workflow

1. **Evidence Parsing:** `evidence_parser.parse_evidence()` converts raw CLI output strings into structured dictionaries.
2. **Domain Execution:** `checker.check_case(case, evidence)` dispatches to domain checkers (VLAN, IP, Gateway, Interface, Routing, DHCP, DNS, ACL, NAT, Wireless).
3. **Validation:** Compares observed values (e.g. actual VLAN 10) against case requirements (expected VLAN 20).
4. **Result:** Produces a structured result with status (`PASS`, `FAIL`, `ERROR`, `INSUFFICIENT_EVIDENCE`) and individual check details.

---

## 👤 Responsible AI & Human Review Workflow

1. **Comparison:** `comparison.compare_ai_and_rules()` compares AI diagnosis against deterministic rule results and flags disagreements.
2. **Review Options:** Reviewers evaluate cases using four decisions:
   - **Accept:** AI diagnosis is technically correct and verified.
   - **Correct:** AI diagnosis is partially wrong or incomplete; human provides correction.
   - **Reject:** AI diagnosis is incorrect or hallucinatory.
   - **Needs More Evidence:** Available CLI evidence is insufficient to verify diagnosis.
3. **Persistence:** Reviews are saved to `responsible_ai/review_log.csv` and `responsible_ai/human_corrections.csv`. Original AI outputs are preserved intact.

---

## 📊 Limitations & Future Improvements

### Limitations
- Current evidence files in `data/evidence/` are realistic simulated facsimiles for testing; real `.pkt` outputs can replace them case-by-case.
- Complex multi-device Packet Tracer topologies with multiple routers/switches require separate CLI text files per device.

### Future Improvements
- Automated CLI evidence capture script via Cisco Packet Tracer IPC/CLI API.
- Support for multi-device evidence grouping per case (e.g., `SW1_show_vlan_brief.txt` + `SW2_show_vlan_brief.txt`).
- Fine-tuning Gemini models using validated human corrections from `human_corrections.csv`.
