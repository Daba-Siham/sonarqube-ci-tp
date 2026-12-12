def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values, default=0)
    result["maximum"] = max(values, default=0)
    result["positive"] = sum(1 for v in values if v > 0)
    result["negative"] = sum(1 for v in values if v < 0)
    result["zero"] = sum(1 for v in values if v == 0)
    result["range"] = result["maximum"] - result["minimum"]
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values, default=0)
    result["maximum"] = max(values, default=0)
    result["positive"] = sum(1 for v in values if v > 0)
    result["negative"] = sum(1 for v in values if v < 0)
    result["zero"] = sum(1 for v in values if v == 0)
    result["range"] = result["maximum"] - result["minimum"]
    result["rounded_total"] = round(result["total"], 2)
    result["rounded_average"] = round(result["average"], 2)
    return result