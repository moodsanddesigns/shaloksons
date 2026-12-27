import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

API_URL = "https://api.fenegosida.org/api/website/v1/Dashboard/today"
ROOT = Path(__file__).resolve().parent.parent
RATES_FILE = ROOT / "rates.json"


def fetch_rates():
    request = Request(API_URL, headers={"User-Agent": "Shakyamuni-Lockman-Sons-Website/1.0"})
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)

    if isinstance(payload, dict):
        rows = payload.get("value") or payload.get("data") or []
    elif isinstance(payload, list):
        rows = payload
    else:
        rows = []

    return rows


def find_rate(rows, nepali_text):
    for row in rows:
        rate_type = str(row.get("rateType", ""))
        if nepali_text in rate_type:
            today = row.get("todayBaseRatePerGram")
            yesterday = row.get("yestardayBaseRatePerGram")
            if today is not None:
                return {
                    "today": float(today),
                    "yesterday": float(yesterday) if yesterday is not None else float(today),
                    "todayDate": row.get("todayDate"),
                    "yesterdayDate": row.get("yestardayDate"),
                }
    return None


def main():
    try:
        rows = fetch_rates()
        gold_ten = find_rate(rows, "छापावाल सुन (१० ग्राम)")
        gold_tola = find_rate(rows, "छापावाल सुन (१ तोला)")
        silver_ten = find_rate(rows, "असली चाँदी दर (१० ग्राम)")
        silver_tola = find_rate(rows, "असली चाँदी दर (१ तोला)")

        required = [gold_ten, gold_tola, silver_ten, silver_tola]
        if any(item is None for item in required):
            raise RuntimeError("FENEGOSIDA returned an unexpected rate structure")

        updated_at = gold_ten["todayDate"] or datetime.now(timezone.utc).isoformat()
        yesterday_at = gold_ten["yesterdayDate"] or datetime.now(timezone.utc).isoformat()

        output = {
            "source": "FENEGOSIDA / Nepal bullion market",
            "updatedAt": updated_at,
            "yesterdayAt": yesterday_at,
            "fineGold": {
                "tenGram": round(gold_ten["today"]),
                "tola": round(gold_tola["today"]),
            },
            "silver": {
                "tenGram": round(silver_ten["today"]),
                "tola": round(silver_tola["today"]),
            },
            "yesterday": {
                "fineGold": {
                    "tenGram": round(gold_ten["yesterday"]),
                    "tola": round(gold_tola["yesterday"]),
                },
                "silver": {
                    "tenGram": round(silver_ten["yesterday"]),
                    "tola": round(silver_tola["yesterday"]),
                },
            },
        }

        RATES_FILE.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(output, ensure_ascii=False))
    except Exception as error:
        print(f"Unable to update rates: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
