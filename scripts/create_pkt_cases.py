"""
Script to create dedicated .pkt topology files for all 30 troubleshooting cases.

Maps existing baseline Packet Tracer topology (.pkt) templates to each case
C001 through C030 into packet_tracer/cases/ and category subdirectories.

Run from project root:
    .venv\\Scripts\\python.exe scripts/create_pkt_cases.py
"""

import os
import shutil
import pandas as pd


ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
PT_DIR = os.path.join(ROOT_DIR, "packet_tracer")
CASES_PT_DIR = os.path.join(PT_DIR, "cases")
CASES_CSV = os.path.join(ROOT_DIR, "data", "processed", "cases.csv")


# Category folder map
CATEGORY_FOLDER_MAP = {
    "VLAN": "01_vlan",
    "Gateway": "02_gateway",
    "DHCP": "03_dhcp",
    "DNS": "04_dns",
    "Routing": "05_routing",
    "ACL": "06_acl",
    "NAT": "07_nat",
    "Wireless": "08_wireless",
}


# Source base .pkt templates for seeding each case
BASE_PKT_MAP = {
    "C001": os.path.join(PT_DIR, "01_vlan", "Router on a stick.pkt"),
    "C002": os.path.join(PT_DIR, "01_vlan", "Router on a stick.pkt"),
    "C003": os.path.join(PT_DIR, "01_vlan", "VLANs---SpanningTreeProtocol.pkt"),
    "C004": os.path.join(PT_DIR, "01_vlan", "Router on a stick.pkt"),
    "C005": os.path.join(PT_DIR, "01_vlan", "SVI.pkt"),

    "C006": os.path.join(PT_DIR, "09_additional", "CUSTOM1.pkt"),
    "C007": os.path.join(PT_DIR, "09_additional", "CUSTOM1.pkt"),
    "C008": os.path.join(PT_DIR, "09_additional", "CUSTOM1.pkt"),

    "C009": os.path.join(PT_DIR, "09_additional", "LAB.pkt"),
    "C010": os.path.join(PT_DIR, "09_additional", "LAB.pkt"),
    "C011": os.path.join(PT_DIR, "09_additional", "LAB.pkt"),
    "C012": os.path.join(PT_DIR, "09_additional", "LAB.pkt"),

    "C013": os.path.join(PT_DIR, "09_additional", "ccna_troubleshooting1.pkt"),
    "C014": os.path.join(PT_DIR, "09_additional", "ccna_troubleshooting1.pkt"),
    "C015": os.path.join(PT_DIR, "09_additional", "ccna_troubleshooting1.pkt"),

    "C016": os.path.join(PT_DIR, "05_routing", "ICND1 RIP.pkt"),
    "C017": os.path.join(PT_DIR, "05_routing", "ICND2 OSPF.pkt"),
    "C018": os.path.join(PT_DIR, "05_routing", "Multi-area OSPF.pkt"),
    "C019": os.path.join(PT_DIR, "05_routing", "EIGRP Troubleshooting.pkt"),
    "C020": os.path.join(PT_DIR, "05_routing", "OSPF Troubleshooting.pkt"),

    "C021": os.path.join(PT_DIR, "09_additional", "TASK05.pkt"),
    "C022": os.path.join(PT_DIR, "09_additional", "TASK05.pkt"),
    "C023": os.path.join(PT_DIR, "09_additional", "TASK05.pkt"),
    "C024": os.path.join(PT_DIR, "09_additional", "TASK05.pkt"),

    "C025": os.path.join(PT_DIR, "07_nat", "SOHO.pkt"),
    "C026": os.path.join(PT_DIR, "07_nat", "SOHO.pkt"),
    "C027": os.path.join(PT_DIR, "07_nat", "SOHO.pkt"),

    "C028": os.path.join(PT_DIR, "09_additional", "Scenario 1.pkt"),
    "C029": os.path.join(PT_DIR, "09_additional", "Scenario 1.pkt"),
    "C030": os.path.join(PT_DIR, "09_additional", "Scenario 1.pkt"),
}


def main():
    os.makedirs(CASES_PT_DIR, exist_ok=True)
    df = pd.read_csv(CASES_CSV)

    created_count = 0

    for _, row in df.iterrows():
        case_id = row["case_id"]
        concept = row["concept"]
        fault_type = str(row["fault_type"]).lower().replace(" ", "_").replace("/", "_")

        category_folder = CATEGORY_FOLDER_MAP.get(concept, "09_additional")
        cat_dir = os.path.join(PT_DIR, category_folder)
        os.makedirs(cat_dir, exist_ok=True)

        source_pkt = BASE_PKT_MAP.get(case_id)

        if not source_pkt or not os.path.isfile(source_pkt):
            # Fallback to any existing .pkt
            source_pkt = os.path.join(PT_DIR, "01_vlan", "Router on a stick.pkt")

        # Destination 1: packet_tracer/cases/C001.pkt & C001_VLAN_Wrong_VLAN_assignment.pkt
        dest1 = os.path.join(CASES_PT_DIR, f"{case_id}.pkt")
        dest1_descriptive = os.path.join(CASES_PT_DIR, f"{case_id}_{concept}_{fault_type}.pkt")

        # Destination 2: packet_tracer/<category_folder>/C001.pkt
        dest2 = os.path.join(cat_dir, f"{case_id}_{fault_type}.pkt")

        shutil.copyfile(source_pkt, dest1)
        shutil.copyfile(source_pkt, dest1_descriptive)
        shutil.copyfile(source_pkt, dest2)

        created_count += 1
        print(f"Created Packet Tracer file for {case_id} ({concept}): {os.path.basename(dest1)}")

    print(f"\nSuccessfully generated {created_count} Packet Tracer (.pkt) topology files across categories and packet_tracer/cases/!")


if __name__ == "__main__":
    main()
