import html

try:
    import graphviz
except ImportError:
    graphviz = None


def state_label(state):
    return ", ".join(sorted(state)) if state else "Empty"


def _card_html(info, algo, role="explored"):
    themes = {
        "start": ("START FRIDGE", "#0284C7", "#E0F2FE", "#0F172A", "#F8FAFC", "#1E293B", "#7DD3FC", "#38BDF8", "1.6"),
        "goal": ("GOAL REACHED", "#059669", "#ECFDF5", "#022C22", "#ECFDF5", "#064E3B", "#6EE7B7", "#10B981", "2.2"),
        "win": ("OPTIMAL STEP", "#047857", "#D1FAE5", "#06281E", "#ECFDF5", "#064E3B", "#6EE7B7", "#34D399", "1.5"),
        "explored": ("EXPLORED", "#1E293B", "#64748B", "#0F172A", "#94A3B8", "#162032", "#64748B", "#334155", "1.0"),
    }
    title, hdr_bg, hdr_fg, card_bg, body_fg, ftr_bg, ftr_fg, border, pen = themes[role]

    items = sorted(info["state"]) if info and info.get("state") else ["Empty"]
    wrapped = [", ".join(items[i:i + 3]) for i in range(0, len(items), 3)]
    body_txt = "<BR/>".join(html.escape(line) for line in wrapped)

    if info:
        if algo == "A*":
            ftr_txt = f"g: {info['g']}m  |  h: {info['h']}m  |  f: {info['f']}m"
        else:
            ftr_txt = f"cost (g): {info['g']} min"
    else:
        ftr_txt = ""

    return (
        f'<<TABLE BORDER="{pen}" CELLBORDER="0" CELLSPACING="0" CELLPADDING="4" '
        f'STYLE="ROUNDED" COLOR="{border}" BGCOLOR="{card_bg}">'
        f'<TR><TD BGCOLOR="{hdr_bg}" CELLPADDING="3"><FONT COLOR="{hdr_fg}" POINT-SIZE="8"><B>{title}</B></FONT></TD></TR>'
        f'<TR><TD CELLPADDING="7"><FONT COLOR="{body_fg}" POINT-SIZE="10">{body_txt}</FONT></TD></TR>'
        f'<TR><TD BGCOLOR="{ftr_bg}" CELLPADDING="3"><FONT COLOR="{ftr_fg}" POINT-SIZE="8">{ftr_txt}</FONT></TD></TR>'
        f'</TABLE>>'
    )


def build_search_tree(edges, win_edges, start_lbl, goal_lbl=None, node_info=None, algo="UCS"):
    if graphviz is None:
        return None

    node_info = node_info or {}
    dot = graphviz.Digraph(format="png")
    dot.attr(
        rankdir="TB",
        bgcolor="transparent",
        splines="true",
        nodesep="0.45",
        ranksep="0.65",
        pad="0.2",
    )
    dot.attr("node", shape="plain", fontname="Segoe UI, Arial")
    dot.attr("edge", fontname="Segoe UI, Arial", fontsize="9", arrowhead="vee", arrowsize="0.8")

    win_set = set(win_edges)
    win_nodes = {start_lbl}
    for u, v in win_edges:
        win_nodes.add(u)
        win_nodes.add(v)

    dot.node(start_lbl, label=_card_html(node_info.get(start_lbl), algo, "start"))

    if goal_lbl:
        dot.node(goal_lbl, label=_card_html(node_info.get(goal_lbl), algo, "goal"))

    for u, v, lbl in edges:
        if v not in (start_lbl, goal_lbl):
            role = "win" if v in win_nodes else "explored"
            dot.node(v, label=_card_html(node_info.get(v), algo, role))

        if (u, v) in win_set:
            dot.edge(u, v, label=f"  {lbl}  ", color="#10B981", fontcolor="#34D399", penwidth="2.6")
        else:
            dot.edge(u, v, label=f"  {lbl}  ", color="#475569", fontcolor="#64748B", penwidth="1.2", style="dashed")

    return dot