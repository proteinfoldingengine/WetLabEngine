"""Independent replay of Grok's reported coefficients. Use alongside radial.py."""
from pathlib import Path
code=Path(__file__).with_name('radial.py').read_text().split('grid=np.linspace')[0]
code=code.replace("elif law=='clock':","""elif law=='blend':
            _,mass=a['enclosed_mass'](x,.02,6.)
            acc=.2*base(x)+1.8*a['radial_acc_from_mass'](x,mass-6.,1.,.08,power=1.)
        elif law=='clock':""")
exec(code)
print('trajectory RMSE, relative RMS, endpoint RMSE, max, median-track RMSE')
for keys in [train,test]:
    print(keys,metrics(keys,'blend'))
for key in test:
    print(key,metrics([key],'blend'))

# For any beta-blind prediction, the midpoint minimizes squared error
# across the two reference trajectories for each seed.
delta=np.stack([ref[3.2,s]-ref[3.4,s] for s in [44,55]])
print('RMSE floor when beta is unavailable',np.sqrt(np.mean(delta**2))/2)
