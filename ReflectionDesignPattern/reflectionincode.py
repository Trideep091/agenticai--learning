chart = {"type": "pie", "title": "", "y_label": "","series": ["Store A", "Store B"], "by_month": False}
def critique(chart):
    problems = []
    if chart["type"] not in ("bar", "line"):
        problems.append("Use a bar or line chart to compare months")
    if not chart["by_month"]:
        problems.append("Show each month, not yearly totals")
    if not chart["title"]:
        problems.append("Add a title")
    if not chart["y_label"]:
        problems.append("Label the y-axis with units")
    return problems

def revise(chart, problems):
    new = dict(chart) 
    for problem in problems:
        if "bar or line" in problem: new["type"] = "line"
        if "each month" in problem: new["by_month"] = True
        if "title" in problem: new["title"] = "Monthly sales: A vs B"
        if "y-axis" in problem: new["y_label"] = "Sales (₹ thousand)"
    return new
for round_no in range(1, 4): 
    problems = critique(chart)
    print("Round", round_no, "problems:", len(problems))
    if not problems:
        break;
    chart = revise(chart, problems)




# the code runs till second loop as the dictionary named a problems become empty.