"""AEGIS Sprint 8: decision support policy."""

import json
from datetime import datetime
from decimal import Decimal


def epss_level(percentile, thresholds):
    if percentile is None:
        return "unknown"

    p = Decimal(str(percentile))

    if not Decimal("0") <= p <= Decimal("1"):
        raise ValueError("Invalid EPSS percentile")

    if p >= Decimal(str(thresholds["high_min"])):
        return "high"

    if p >= Decimal(str(thresholds["middle_min"])):
        return "middle"

    return "low"


def cvss_level(score):
    if score is None:
        return "unknown"

    s = Decimal(str(score))

    if not Decimal("0") <= s <= Decimal("10"):
        raise ValueError("Invalid CVSS score")

    if s >= Decimal("9.0"):
        return "Critical"
    if s >= Decimal("7.0"):
        return "High"
    if s >= Decimal("4.0"):
        return "Medium"
    if s > 0:
        return "Low"

    return "None"


def select_cvss(vulnerability, policy):
    cvss = vulnerability.get("CVSS") or {}

    for source in policy["source_priority"]:
        entry = cvss.get(source) or {}
        vector = entry.get("V3Vector") or ""
        score = entry.get("V3Score")

        if (
            vector.startswith(policy["vector_prefix"])
            and score is not None
        ):
            return {
                "source": source,
                "version": policy["version"],
                "vector": vector,
                "score": score,
                "severity": cvss_level(score),
            }

    return {
        "source": None,
        "version": policy["version"],
        "vector": None,
        "score": None,
        "severity": "unknown",
    }


def judgement(kev, severity, epss, impact):
    if kev is not None and type(kev) is not bool:
        raise ValueError("Invalid KEV status")

    if severity not in {
        "Critical", "High", "Medium",
        "Low", "None", "unknown"
    }:
        raise ValueError("Invalid severity")

    if epss not in {
        "high", "middle", "low", "unknown"
    }:
        raise ValueError("Invalid EPSS level")

    if impact in {
        "expired",
        "fixed_contradiction",
        "invalid",
    }:
        return (
            "緊急影響再調査"
            if kev is True else "影響再調査"
        )

    if impact == "fixed_confirmed":
        return "修正確認完了"

    if impact == "not_affected":
        return "監視継続"

    if impact in {
        "under_investigation", "unassessed"
    }:
        return (
            "緊急影響調査"
            if kev is True else "影響調査"
        )

    if impact != "affected":
        raise ValueError("Invalid impact status")

    if kev is True:
        return "緊急対応"

    if (
        kev is None
        or severity == "unknown"
        or epss == "unknown"
    ):
        return "情報補完"

    if severity == "Critical" or epss == "high":
        return "優先対応"

    if severity == "High":
        return "計画対応"

    return "通常対応"


def inspect_vex(path, metadata, evaluation_at):
    try:
        document = json.loads(
            path.read_text(encoding="utf-8")
        )
    except json.JSONDecodeError:
        return {
            "accepted": False,
            "reason": "invalid_json",
        }

    if not isinstance(document, dict):
        return {
            "accepted": False,
            "reason": "invalid_document",
        }

    expires = datetime.fromisoformat(
        metadata["expires_at"]
    )
    evaluation = datetime.fromisoformat(
        evaluation_at
    )

    if expires <= evaluation:
        return {
            "accepted": False,
            "reason": "expired",
        }

    statements = document.get("statements")

    if not isinstance(statements, list) or not statements:
        return {
            "accepted": False,
            "reason": "invalid_statements",
        }

    for statement in statements:
        status = statement.get("status")

        if status not in {
            "not_affected", "affected",
            "under_investigation", "fixed"
        }:
            return {
                "accepted": False,
                "reason": "invalid_status",
            }

        if status == "not_affected" and not (
            statement.get("justification")
            or statement.get("impact_statement")
        ):
            return {
                "accepted": False,
                "reason": "missing_impact_evidence",
            }

        if status == "affected" and not (
            statement.get("action_statement")
        ):
            return {
                "accepted": False,
                "reason": "missing_action_statement",
            }

        if status == "fixed" and (
            metadata.get("fixed_version_verified")
            is not True
        ):
            return {
                "accepted": False,
                "reason": "unverified_fix",
            }

    return {
        "accepted": True,
        "reason": "accepted",
        "document": document,
    }
