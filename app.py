from engine import replay,read,np
from controls import controls
import streamlit as st
st.set_page_config(page_title="MacroQuant",layout="wide")
st.caption("MACROQUANT   /   19     •     UNITED STATES   /   2020")
st.title("What was known then?")
st.write("Replay the labor and yield releases available on the tenth day of each following month.")
args,_=controls(dict(months=("Last observed month",1,12,11,1),cap=("Maximum risk sleeve (%)",0,100,70,1),threshold=("Stress threshold (%)",1,99,50,1)))
try:
    r=replay(read(),**args)
except (ValueError,OSError):
    st.error("Check the dated data.csv against the package manifest.")
    st.stop()
last=r.iloc[-1]
for c,k,v in zip(st.columns(3),["Decision date","Stress probability","Risk sleeve"],[last['asof'],f"{last.stress:.1%}",f"{last.risk:.1%}"]):
    c.metric(k,v)
st.subheader("Filtered regime")
st.line_chart(r[['stress','risk']],height=220)
st.caption("Both series are fractions. The remaining allocation stays in reserve. Hypothetical policy only.")
st.subheader("Why did stress change?")
period=st.selectbox("Observation month",list(r.index),index=len(r)-1)
row=r.loc[period]
st.write(f"As of {row['asof']}, stress probability was {row.stress:.2%}. The model starts with prior log odds of {row.prior_log_odds:+.3f}.")
st.dataframe([
    {"Input":"Unemployment change","Release":row.labor_date,"Log odds added":row.labor_evidence},
    {"Input":"10Y minus 2Y","Release":f"{row.ten_date} / {row.two_date}","Log odds added":row.curve_evidence}
],hide_index=True)
st.caption("Positive contributions favor stress. Add both to the prior and apply the logistic function. January assumes zero labor change. Later changes use the previous decision’s frozen value. These are model assumptions, not causal effects.")
st.subheader("Recession comparison")
st.write(f"{(r.flag & r.contraction).sum()} of {r.contraction.sum()} contraction months flagged · {(r.flag & ~r.contraction).sum()} false alarms. Labels are used only for comparison.")
st.subheader("Quarterly growth bridge")
st.write(f"Latest annualized proxy {last.bridge:+.1f}%. This simple rule can miss extreme moves.")
q=r[r.advance.notna()]
if len(q):
    st.write(f"Mean absolute error {abs(q.bridge-q.advance).mean():.1f} percentage points over {len(q)} released quarters.")
st.dataframe(r)
st.download_button("Download release replay",r.to_csv(),"regimes.csv")
