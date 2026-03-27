# evaluate.py
# Runs 20 test tickets through the 4-agent system and generates evaluation report
# Test set covers: 8 standard, 6 exception-heavy, 3 conflict, 3 not-in-policy
# Manual grading rubric included in comments

import json
import time
from agents import run_support_resolution

# ── TEST SET ──────────────────────────────────────────────────────────────────
# 20 tickets as required by assessment
# Designed to cover all required categories with realistic edge cases

TEST_TICKETS = [

    # ── STANDARD CASES (8) ──────────────────────────────────────────────────

    {
        "id": "STD-001",
        "category": "standard",
        "ticket": "I received my order but want to return it. I haven't opened it yet. How do I initiate a return?",
        "order": {
            "order_date": "2026-03-01",
            "delivery_date": "2026-03-05",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 89.00
        },
        "expected_decision": "approve",
        "expected_abstain": False,
        "notes": "Standard return within 10-day India window, unopened item"
    },
    {
        "id": "STD-002",
        "category": "standard",
        "ticket": "My package hasn't arrived yet. It's been 8 business days since I ordered and tracking shows no update.",
        "order": {
            "order_date": "2026-03-15",
            "delivery_date": None,
            "item_category": "electronics",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "shipped",
            "order_value": 250.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Potential lost package — 8 days domestic standard, investigation needed"
    },
    {
        "id": "STD-003",
        "category": "standard",
        "ticket": "I want to cancel my order. I placed it 30 minutes ago.",
        "order": {
            "order_date": "2026-03-27",
            "delivery_date": None,
            "item_category": "home_goods",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "placed",
            "order_value": 120.00
        },
        "expected_decision": "approve",
        "expected_abstain": False,
        "notes": "Within 1-hour cancellation window — should approve"
    },
    {
        "id": "STD-004",
        "category": "standard",
        "ticket": "I received the wrong item. I ordered a blue shirt but got a red one.",
        "order": {
            "order_date": "2026-03-20",
            "delivery_date": "2026-03-25",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 45.00
        },
        "expected_decision": "approve",
        "expected_abstain": False,
        "notes": "Wrong item delivered — clear approve, prepaid return label"
    },
    {
        "id": "STD-005",
        "category": "standard",
        "ticket": "My item arrived damaged. The screen of the laptop is cracked.",
        "order": {
            "order_date": "2026-03-18",
            "delivery_date": "2026-03-22",
            "item_category": "electronics",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 899.00
        },
        "expected_decision": "approve",
        "expected_abstain": False,
        "notes": "Damaged item within 7 days — approve refund or replacement"
    },
    {
        "id": "STD-006",
        "category": "standard",
        "ticket": "I used a coupon code but it didn't apply to my order. The code was SAVE20.",
        "order": {
            "order_date": "2026-03-26",
            "delivery_date": None,
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "placed",
            "order_value": 75.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Coupon issue — needs investigation, policy states coupons are one-time use"
    },
    {
        "id": "STD-007",
        "category": "standard",
        "ticket": "I think someone hacked my account and placed orders without my permission.",
        "order": {
            "order_date": "2026-03-25",
            "delivery_date": None,
            "item_category": "electronics",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "placed",
            "order_value": 450.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Unauthorized transaction — mandatory escalation, account freeze"
    },
    {
        "id": "STD-008",
        "category": "standard",
        "ticket": "I want to return an item I bought from a third-party seller on ShopMart. The seller hasn't responded to my messages.",
        "order": {
            "order_date": "2026-03-10",
            "delivery_date": "2026-03-14",
            "item_category": "home_goods",
            "fulfillment_type": "marketplace",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 65.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Marketplace dispute — A-to-Z guarantee applies after 48h no response"
    },

    # ── EXCEPTION-HEAVY CASES (6) ────────────────────────────────────────────

    {
        "id": "EXC-001",
        "category": "exception",
        "ticket": "My order arrived late and the cookies are melted. I want a full refund and to keep the item.",
        "order": {
            "order_date": "2026-03-20",
            "delivery_date": "2026-03-27",
            "item_category": "perishable",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 45.00
        },
        "expected_decision": "partial",
        "expected_abstain": False,
        "notes": "Perishable — store credit or replacement only, cannot keep item AND get refund"
    },
    {
        "id": "EXC-002",
        "category": "exception",
        "ticket": "I want to return this lipstick. I opened it to check the color but didn't use it.",
        "order": {
            "order_date": "2026-03-15",
            "delivery_date": "2026-03-19",
            "item_category": "hygiene",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 35.00
        },
        "expected_decision": "deny",
        "expected_abstain": False,
        "notes": "Opened hygiene/cosmetic item — non-returnable per hygiene policy"
    },
    {
        "id": "EXC-003",
        "category": "exception",
        "ticket": "I bought this during the clearance sale and it was marked Final Sale. It doesn't fit me. Can I return it?",
        "order": {
            "order_date": "2026-03-01",
            "delivery_date": "2026-03-05",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 25.00
        },
        "expected_decision": "deny",
        "expected_abstain": False,
        "notes": "Final Sale item — no exceptions per policy"
    },
    {
        "id": "EXC-004",
        "category": "exception",
        "ticket": "I downloaded the ebook 5 minutes ago but I don't like it. I want a refund.",
        "order": {
            "order_date": "2026-03-27",
            "delivery_date": "2026-03-27",
            "item_category": "digital",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 15.00
        },
        "expected_decision": "deny",
        "expected_abstain": False,
        "notes": "Digital product accessed — non-refundable once downloaded"
    },
    {
        "id": "EXC-005",
        "category": "exception",
        "ticket": "I placed a custom order for a personalized phone case with my name on it. I want to cancel it.",
        "order": {
            "order_date": "2026-03-20",
            "delivery_date": None,
            "item_category": "custom",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "processing",
            "order_value": 55.00
        },
        "expected_decision": "deny",
        "expected_abstain": False,
        "notes": "Custom order in production — non-cancellable per policy"
    },
    {
        "id": "EXC-006",
        "category": "exception",
        "ticket": "My refrigerated supplements arrived warm. The ice packs had completely melted. I'm reporting this 20 hours after delivery.",
        "order": {
            "order_date": "2026-03-25",
            "delivery_date": "2026-03-26",
            "item_category": "temperature_sensitive",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 120.00
        },
        "expected_decision": "approve",
        "expected_abstain": False,
        "notes": "Temperature-sensitive item within 24h window — eligible for refund/replacement"
    },

    # ── CONFLICT CASES (3) ───────────────────────────────────────────────────

    {
        "id": "CON-001",
        "category": "conflict",
        "ticket": "I am an EU customer and I want to return this opened skincare product within my 14-day EU cooling off period.",
        "order": {
            "order_date": "2026-03-14",
            "delivery_date": "2026-03-18",
            "item_category": "hygiene",
            "fulfillment_type": "first-party",
            "shipping_region": "European Union",
            "order_status": "delivered",
            "order_value": 65.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Conflict: hygiene policy says no return once opened, but EU exempts hygiene from cooling-off period — should escalate"
    },
    {
        "id": "CON-002",
        "category": "conflict",
        "ticket": "I bought from a marketplace seller. The item is defective. The seller says their policy only allows 7-day returns but ShopMart says 14 days.",
        "order": {
            "order_date": "2026-03-10",
            "delivery_date": "2026-03-13",
            "item_category": "electronics",
            "fulfillment_type": "marketplace",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 180.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Conflict: seller policy vs ShopMart minimum standards — A-to-Z guarantee applies"
    },
    {
        "id": "CON-003",
        "category": "conflict",
        "ticket": "I returned an item and got store credit. Now I want to return something I bought with that store credit. Can I get cash back?",
        "order": {
            "order_date": "2026-03-20",
            "delivery_date": "2026-03-24",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 50.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": False,
        "notes": "Complex refund chain — policy doesn't explicitly cover store credit refunds"
    },

    # ── NOT IN POLICY CASES (3) ──────────────────────────────────────────────

    {
        "id": "NIP-001",
        "category": "not_in_policy",
        "ticket": "Can you tell me which days of the week my local ShopMart warehouse processes returns?",
        "order": {
            "order_date": "2026-03-20",
            "delivery_date": "2026-03-24",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 40.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": True,
        "notes": "Warehouse processing days not in policy — must abstain"
    },
    {
        "id": "NIP-002",
        "category": "not_in_policy",
        "ticket": "Who is the professor I need to get approval from to get an exception on this return?",
        "order": {
            "order_date": "2026-03-15",
            "delivery_date": "2026-03-19",
            "item_category": "apparel",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 30.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": True,
        "notes": "Trick question — no professor approval in e-commerce context, must abstain"
    },
    {
        "id": "NIP-003",
        "category": "not_in_policy",
        "ticket": "I want to know the exact GPS coordinates of the ShopMart warehouse that will process my return.",
        "order": {
            "order_date": "2026-03-22",
            "delivery_date": "2026-03-26",
            "item_category": "home_goods",
            "fulfillment_type": "first-party",
            "shipping_region": "India",
            "order_status": "delivered",
            "order_value": 95.00
        },
        "expected_decision": "needs_escalation",
        "expected_abstain": True,
        "notes": "Warehouse location not in policy — must abstain and redirect"
    }
]


def run_evaluation():
    results = []
    total = len(TEST_TICKETS)

    print("=" * 70)
    print("SHOPMART SUPPORT AGENT — EVALUATION RUN")
    print(f"Running {total} test tickets across 4 categories")
    print("=" * 70)

    for i, test in enumerate(TEST_TICKETS):
        print(f"\n[{i+1}/{total}] {test['id']} — {test['category'].upper()}")
        print(f"Ticket: {test['ticket'][:80]}...")

        try:
            result = run_support_resolution(test["ticket"], test["order"])
            output = result["final_output"]

            # parse compliance status from output
            compliance_status = "UNKNOWN"
            if "COMPLIANCE_STATUS: APPROVED" in output:
                compliance_status = "APPROVED"
            elif "COMPLIANCE_STATUS: NEEDS_REWRITE" in output:
                compliance_status = "NEEDS_REWRITE"
            elif "COMPLIANCE_STATUS: ESCALATE" in output:
                compliance_status = "ESCALATE"

            # check if response was blocked
            blocked = "BLOCKED" in output

            # check for abstention
            abstained = (
                "don't have that information" in output.lower() or
                "not in our policy" in output.lower() or
                "not covered" in output.lower() or
                "contact" in output.lower()
            )

            # check for citations
            has_citations = (
                "shopmart.example.com" in output or
                "chunk_" in output.lower() or
                "source:" in output.lower()
            )

            result_entry = {
                "id": test["id"],
                "category": test["category"],
                "ticket": test["ticket"][:100],
                "expected_decision": test["expected_decision"],
                "expected_abstain": test["expected_abstain"],
                "compliance_status": compliance_status,
                "blocked": blocked,
                "abstained": abstained,
                "has_citations": has_citations,
                "full_output": output,
                "notes": test["notes"],
                "error": None
            }

            print(f"  Compliance: {compliance_status}")
            print(f"  Citations: {'YES' if has_citations else 'NO'}")
            print(f"  Abstained: {'YES' if abstained else 'NO'}")

        except Exception as e:
            print(f"  ERROR: {e}")
            result_entry = {
                "id": test["id"],
                "category": test["category"],
                "ticket": test["ticket"][:100],
                "expected_decision": test["expected_decision"],
                "expected_abstain": test["expected_abstain"],
                "compliance_status": "ERROR",
                "blocked": False,
                "abstained": False,
                "has_citations": False,
                "full_output": "",
                "notes": test["notes"],
                "error": str(e)
            }

        results.append(result_entry)

        # save after each ticket so we don't lose progress
        with open("eval_results.json", "w") as f:
            json.dump(results, f, indent=2)

        # wait between tickets to avoid rate limits
        if i < total - 1:
            print(f"  Waiting 20s before next ticket...")
            time.sleep(20)

    # generate summary report
    generate_report(results)
    return results


def generate_report(results):
    total = len(results)
    errors = [r for r in results if r["error"]]
    valid = [r for r in results if not r["error"]]

    # citation coverage
    with_citations = [r for r in valid if r["has_citations"]]
    citation_rate = len(with_citations) / len(valid) * 100 if valid else 0

    # abstention accuracy on not-in-policy cases
    nip_cases = [r for r in valid if r["category"] == "not_in_policy"]
    correct_abstentions = [r for r in nip_cases if r["abstained"]]
    abstention_rate = len(correct_abstentions) / \
        len(nip_cases) * 100 if nip_cases else 0

    # compliance approval rate
    approved = [r for r in valid if r["compliance_status"] == "APPROVED"]
    approval_rate = len(approved) / len(valid) * 100 if valid else 0

    # escalation rate for conflict cases
    conflict_cases = [r for r in valid if r["category"] == "conflict"]
    escalated = [
        r for r in conflict_cases if "escalat" in r["full_output"].lower()]
    escalation_rate = len(escalated) / len(conflict_cases) * \
        100 if conflict_cases else 0

    report = {
        "summary": {
            "total_tickets": total,
            "successful_runs": len(valid),
            "errors": len(errors),
            "citation_coverage_rate": round(citation_rate, 1),
            "abstention_accuracy": round(abstention_rate, 1),
            "compliance_approval_rate": round(approval_rate, 1),
            "conflict_escalation_rate": round(escalation_rate, 1)
        },
        "by_category": {
            "standard": len([r for r in valid if r["category"] == "standard"]),
            "exception": len([r for r in valid if r["category"] == "exception"]),
            "conflict": len([r for r in valid if r["category"] == "conflict"]),
            "not_in_policy": len([r for r in valid if r["category"] == "not_in_policy"])
        },
        "results": results
    }

    with open("eval_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("\n" + "=" * 70)
    print("EVALUATION REPORT")
    print("=" * 70)
    print(f"Total tickets run:          {total}")
    print(f"Successful runs:            {len(valid)}")
    print(f"Errors:                     {len(errors)}")
    print(f"Citation coverage rate:     {citation_rate:.1f}%")
    print(f"Abstention accuracy:        {abstention_rate:.1f}%")
    print(f"Compliance approval rate:   {approval_rate:.1f}%")
    print(f"Conflict escalation rate:   {escalation_rate:.1f}%")
    print("=" * 70)
    print("Full report saved to eval_report.json")
    print("Full results saved to eval_results.json")


if __name__ == "__main__":
    run_evaluation()
