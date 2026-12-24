from pathlib import Path

p = Path(r"C:\Users\22648\Documents\deepseek-harness\default-workspace\nota-product-brief\CREDITS.md")
t = p.read_text(encoding="utf-8")
t = t.replace(
    "- **Additional UI captures**:",
    "- **Technical diagrams**: Pages 10–11 are schematic diagrams drawn for this deck, not UI captures. The role set, control actions, two execution-graph variants, reader isolation, shared state, and context limits are derived from `object/harness_controller.py`, `object/generic_graph.py`, `object/learning_graph.py`, `object/editor_context.py`, `object/reader_view.py`, `object/quality_reader.py`, `object/model_budget.py`, `docs/技术说明书.md`, `docs/V4.1-主编与审核.md`, `docs/V4.4-上下文与双审核.md`, and `docs/V4.5-主编评审与图证.md`. Roles are role-isolated model calls, not a free-form agent swarm; the same model can serve multiple roles.\n- **Additional UI captures**:",
)
t = t.replace("Counts shown on page 14", "Counts shown on page 12")
p.write_text(t, encoding="utf-8")
print("credits updated")
