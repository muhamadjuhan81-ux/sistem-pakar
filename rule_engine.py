from knowledge_base import RULES

def inference(data):
    matched_rules = []

    # Cek seluruh rule
    for rule in RULES:
        if rule["condition"](data):
            matched_rules.append(rule)

    # Jika ada rule yang cocok
    if matched_rules:
        return matched_rules

    # Rule default (R22)
    return [{
        "id": "R22",
        "decision": "Tunda Pengecoran",
        "reason": "Data yang dimasukkan tidak sesuai dengan aturan pada basis pengetahuan."
    }]