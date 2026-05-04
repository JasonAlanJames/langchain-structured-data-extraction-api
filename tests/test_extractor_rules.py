from app.extractor import build_fallback_record, contains_sensitive_data


def test_sensitive_data_detection_for_api_key():
    text = "The customer accidentally pasted an API key into the support ticket."
    assert contains_sensitive_data(text) is True


def test_sensitive_data_detection_for_normal_text():
    text = "The customer asked for a follow-up call tomorrow."
    assert contains_sensitive_data(text) is False


def test_fallback_record_detects_high_risk_production_issue():
    text = (
        "Customer Acme Corp reported that their production login system is failing "
        "for all users. Sarah from support needs to escalate this to engineering today. "
        "The customer is frustrated and says this is blocking their launch."
    )

    record = build_fallback_record(text)

    assert record.customer_name == "Acme Corp"
    assert record.priority in {"high", "critical"}
    assert record.risk_level == "high"
    assert record.sentiment == "negative"
    assert record.action_items[0].due_date == "today"