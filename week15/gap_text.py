import statistics

NO_VALUE = "값 없음"

def show_share(value):
    """숫자를 글자로 바꿔 돌려준다."""
    return f"{value:g}"

def standing_text(row, key):
    """지역 카드의 순위 텍스트를 만든다."""
    if key == "access":
        return ""
    
    text = "전국 230곳 가운데 상위 " + show_share(row["pct_" + key]) + "% 자리(작을수록 넉넉)"
    
    if row.get("basis_" + key) == "비슷한 지역 대비":
        text += " · 비슷한 지역이라면 상위 " + show_share(row["exp_pct_" + key]) + "% 자리"
    else:
        text += " · 전국 가운데는 상위 50% 자리"
    
    return text

def ref_item(rows, row, ref, show):
    """참조 항목의 텍스트와 노트를 만든다."""
    key, label, unit, mode, tag = ref
    value = row[key]
    note = ""
    
    if value is None:
        text = NO_VALUE
    elif mode == "has":
        text = "있음" if value > 0 else "없음"
    elif mode == "count":
        text = str(int(value)) + unit
    else:
        text = show(value) + unit
        if mode == "median":
            valid_values = [r[key] for r in rows if r[key] is not None]
            if valid_values:
                median_val = statistics.median(valid_values)
                note = "전국 중앙값(참고) " + show(median_val) + unit
            else:
                note = ""
                
    return {"label": label, "value": text, "note": note, "tag": tag}

def mental_ref(rows, row, show):
    """정신건강 지표의 참조 텍스트를 만든다."""
    if row["depress_pct"] is None or row["depress_se"] is None:
        return {"value": NO_VALUE, "note": "", "flag": ""}
    
    valid_pcts = [r["depress_pct"] for r in rows if r["depress_pct"] is not None]
    median = statistics.median(valid_pcts) if valid_pcts else 0
    margin = 1.96 * row["depress_se"]
    
    return {
        "value": show(row["depress_pct"]) + "%",
        "note": "오차 ±" + show(margin) + " · 전국 중앙값(참고) " + show(median) + "%",
        "flag": row["depress_flag"]
    }

def lacking_items(card):
    """부족한 항목들을 찾는다."""
    result = []
    for domain in card.get("domains", []):
        if domain.get("level") == "부족" and domain.get("counted"):
            for item in domain.get("items", []):
                if item.get("worse"):
                    result.append((domain, item))
    return result

def summary_rules(card, total):
    """요약 문구를 위한 허용/금지 목록을 만든다."""
    allowed = {str(total), str(card["lacking_count"])}
    
    for domain, item in lacking_items(card):
        allowed.add(item["value"])
        
    banned = []
    for domain in card.get("domains", []):
        if domain.get("level") != "부족" or not domain.get("counted"):
            banned.append(domain["name"])
            
    return (allowed, banned)