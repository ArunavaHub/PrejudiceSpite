import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from pylab import rcParams



plt.rcParams.update({
    'text.usetex': True,
    'font.family': 'serif',
    'font.serif': ['Times New Roman'],
    'axes.labelsize': 20,
    'axes.linewidth':2.5,
    'xtick.labelsize': 28,
    'ytick.labelsize': 28,
    'legend.fontsize': 20,
})



# Load data
Data_10_uniform = np.loadtxt('N=10_w=0.95_mu=0.1.txt')
Data_10_e_middle = np.loadtxt('N=10_w=0.95_mu=0.1_e_0.192to0.2.txt')

Data_20_uniform = np.loadtxt('N=20_w=0.95_mu=0.1.txt')
Data_20_e_middle = np.loadtxt('N=20_w=0.95_mu=0.1_e_0.192to0.2.txt')

Data_100_uniform = np.loadtxt('N=100_w=0.95_mu=0.1.txt')
Data_100_e_middle = np.loadtxt('N=100_w=0.95_mu=0.1_e_0.192to0.2.txt')

# Uniform e values
e_uniform = np.linspace(0, 0.4, 51)   # 0.0 → 0.4
e_middle = np.linspace(0.192, 0.2, 51)  
e_middle = e_middle[1:-1] ## Delete first and last elements

Data_10_e_middle = Data_10_e_middle[1:-1]
Data_20_e_middle = Data_20_e_middle[1:-1]
Data_100_e_middle = Data_100_e_middle[1:-1]


# Merge arrays
e_total = np.concatenate([e_uniform, e_middle])

Data_10_total = np.concatenate([Data_10_uniform, Data_10_e_middle])
Data_20_total = np.concatenate([Data_20_uniform, Data_20_e_middle])
Data_100_total = np.concatenate([Data_100_uniform, Data_100_e_middle])


# Sort by e
sort_idx = np.argsort(e_total)
prejudice_array = e_total[sort_idx]

Data_10 = Data_10_total[sort_idx]
Data_20 = Data_20_total[sort_idx]
Data_100 = Data_100_total[sort_idx]

# prejudice_array=np.linspace(0, 0.4, 51)



# print(prejudice_array)
Prej_spite_10=np.zeros(len(prejudice_array))
Prej_spite_20=np.zeros(len(prejudice_array))
Prej_spite_100=np.zeros(len(prejudice_array))

prej_individual_10=np.zeros(len(prejudice_array))
prej_individual_20=np.zeros(len(prejudice_array))
prej_individual_100=np.zeros(len(prejudice_array))

for i in range(len(prejudice_array)): 
    Prej_spite_10[i]=Data_10[i][2]+Data_10[i][6]
    Prej_spite_20[i]=Data_20[i][2]+Data_20[i][6]
    Prej_spite_100[i]=Data_100[i][2]+Data_100[i][6]
    print(Prej_spite_100[i], prejudice_array[i])

    prej_ind_10=0
    prej_ind_20=0
    prej_ind_100=0
    for j in range(4):
        prej_ind_10+=Data_10[i][j]
        prej_ind_20+=Data_20[i][j]
        prej_ind_100+=Data_100[i][j]
    prej_individual_10[i]=prej_ind_10
    prej_individual_20[i]=prej_ind_20
    prej_individual_100[i]=prej_ind_100



xticks=[0.0,0.2,0.4]
yticks=[0.0,0.5,1.0]

fig= plt.subplots(figsize=(11, 10))
plt.axvline(x=0.2, ls='solid', lw=2.2, color='#aaa9ab')
plt.text(x=0.208, y=0.6, s=r'$e=e_c$', fontsize=30, ha='center', va='center', rotation=90)
plt.plot(prejudice_array[1:-1], Prej_spite_10[1:-1], '#007894', markersize=3.5, label=r'$N=10$',lw=2.2, linestyle= '--')
plt.plot(prejudice_array[1:-1], Prej_spite_20[1:-1], '#007894', markersize=3.5, label=r'$N=20$',lw=2.2, linestyle= 'dotted')
plt.plot(prejudice_array[1:-1], Prej_spite_100[1:-1], '#007894', markersize=3.5, label=r'$N=100$',lw=2.2, linestyle= 'solid')

plt.plot(prejudice_array[1:-1], prej_individual_10[1:-1], 'k', markersize=3.5, label=r'$N=10$',lw=2.2, linestyle= '--', alpha=1.0)
plt.plot(prejudice_array[1:-1], prej_individual_20[1:-1], 'k', markersize=3.5, label=r'$N=20$',lw=2.2, linestyle= 'dotted', alpha=1.0)
plt.plot(prejudice_array[1:-1], prej_individual_100[1:-1], 'k', markersize=3.5, label=r'$N=100$',lw=2.2, linestyle= 'solid', alpha=1.0)

plt.xlabel(r'$e$', fontsize=40)
plt.ylim(0,1.0)

plt.axhline(y=0.5, ls='solid', lw=2.2, color='k')
plt.yticks(yticks, fontsize=30)
plt.xticks(xticks,fontsize=30)
plt.tick_params(axis='both', which='major', width=2, length=10)
# plt.text(x=0.208, y=0.6, s=r'$e=e_c$', fontsize=30, ha='center', va='center', rotation=90)

ax = plt.gca()  # Get current axis
ax.text(-0.1, 0.25, r'$x_{\textrm{spite}}$', color='#007894',fontsize=34, rotation=90, transform=ax.transAxes, va='center')
ax.text(-0.1, 0.75, r'$x_{\textrm{prej}}$', color='k',fontsize=34, rotation=90, transform=ax.transAxes, va='center')
plt.savefig("Fig_mu=0.1.pdf", dpi=1000)

plt.show()

