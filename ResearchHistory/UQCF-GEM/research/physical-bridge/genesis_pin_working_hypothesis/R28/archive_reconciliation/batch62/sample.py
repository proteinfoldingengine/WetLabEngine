import pandas as pd
s=pd.read_csv('Tmp/TOE/Sparc_runner/sparc_full_sample_summary.csv').set_index('galaxy').rmse_improvement
assert len(s)==s.index.nunique()==s.count()==175
print(len(s),s.mean(),sum(s<0),s.idxmin(),s.min(),s.rank(ascending=False).loc[['NGC2403','NGC3198','NGC6503']].tolist())
