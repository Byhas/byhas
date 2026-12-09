"""Interactive dashboard for synthetic 5G telemetry."""
import streamlit as st
import pandas as pd
from analyze import generate

st.set_page_config(page_title="5G Network Operations", page_icon="📡", layout="wide")
st.title("5G Network Operations")
st.caption("Synthetic telemetry lab · Not live operator measurements")
data = generate()
with st.sidebar:
    st.header("Network filters")
    cells = st.multiselect("Cells", sorted(data.cell.unique()), default=sorted(data.cell.unique()))
    hours = st.slider("Hour range", 0, 23, (0, 23))
    limit = st.slider("High load threshold (%)", 50, 95, 75)
view = data[data.cell.isin(cells) & data.hour.between(*hours)].copy()
if view.empty:
    st.info("Select at least one cell.")
    st.stop()
view["load_pct"] = view.load * 100
a,b,c,d = st.columns(4)
a.metric("Mean throughput", f"{view.throughput_mbps.mean():.1f} Mbps")
b.metric("P95 latency", f"{view.latency_ms.quantile(.95):.1f} ms")
c.metric("Peak load", f"{view.load_pct.max():.1f}%")
d.metric("High-load samples", int((view.load_pct >= limit).sum()))
st.subheader("Network trends")
left,right = st.columns(2)
with left:
    st.caption("Throughput (Mbps)")
    st.line_chart(view.pivot(index="hour", columns="cell", values="throughput_mbps").rename(columns=lambda c:f"Cell {c}"))
with right:
    st.caption("Latency (ms)")
    st.line_chart(view.pivot(index="hour", columns="cell", values="latency_ms").rename(columns=lambda c:f"Cell {c}"))
st.subheader("Cell utilization (%)")
st.line_chart(view.pivot(index="hour", columns="cell", values="load_pct").rename(columns=lambda c:f"Cell {c}"))
st.subheader("Cell comparison")
summary = view.groupby("cell").agg(throughput_mbps=("throughput_mbps","mean"), p95_latency_ms=("latency_ms",lambda x:x.quantile(.95)), peak_load_pct=("load_pct","max"))
st.dataframe(summary.round(2), use_container_width=True)
st.download_button("Download filtered telemetry", view.to_csv(index=False), "5g_filtered.csv", "text/csv")
st.caption("High-load flags are illustrative thresholds, not validated fault detection.")
