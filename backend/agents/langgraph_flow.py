from langgraph.graph import StateGraph, START, END

def build_graph():
    g = StateGraph(dict)

    g.add_node("resume", lambda s: {**s, "resume": "parsed"})
    g.add_node("jobs", lambda s: {**s, "jobs": "matched"})
    g.add_node("interview", lambda s: {**s, "interview": "done"})

    g.add_edge(START, "resume")
    g.add_edge("resume", "jobs")
    g.add_edge("jobs", "interview")
    g.add_edge("interview", END)

    return g.compile()
