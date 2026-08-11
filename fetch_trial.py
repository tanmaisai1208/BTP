from tdc.multi_pred import TrialOutcome

data = TrialOutcome(name='phase1')   # or 'phase2', 'phase3'
df = data.get_data(format='df')
print(df.shape)
print(df.head())