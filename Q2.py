import numpy as np
from scipy.stats import ttest_1samp, ttest_ind, chisquare, norm
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

file_path = "Mega-Millions.csv"

dataframe = pd.read_csv(file_path)

#  1. Is there an even distribution between mega ball numbers drawn?
# Can be solved with multpiple ways. 
# Morgul recommended that we compare individual numbers with paired ttests:# ie. (1-2, 1-3, 1-4, 1-5, 1-6, 1-8, 1-9, 1-10, etc...)
#The independent ttests should print if the difference betweeen the two mega ball numbers
# are significant and which pair carries the more significant difference.
#The "simpler" way to do this is with a chi^2 test. The chi^2 test will have the Mega Ball nummbers
# themselves acting as bins. ( bins = np.linspace( 1, 52)) The bins will get filled with the count of how many times said number
# is pulled. The test will have its mean and standard deviation calculated like it was in the previous project/ exam
# Most likely utilizing a for loop, independent ttests, and chi^2


Numerical_MBNumbers = sorted(dataframe['Mega Ball'].dropna().unique()) #Putting the Mega Ball numbers in order from low to high
# for ease of calculation and comparison.

Drawn = {} #Empty list that will be filled with whether a numebr is drawn.
Comparison_Spotlight = 1 #Who (what number) are we comparing to 

for draw_number in Numerical_MBNumbers:
    Drawn[draw_number] = (dataframe['Mega Ball'] == draw_number)
List_of_Occurance = Drawn[Comparison_Spotlight] #Controls the print of the amoount of times x number is drawn
Number_of_Times_Drawn = int(np.sum(List_of_Occurance))
print(f"Total draws in dataset: {len(dataframe)}")
print(f"Number 1 drawn as Mega Ball: {Number_of_Times_Drawn} times\n")

Findings = []
alpha = 0.05

for Number in Numerical_MBNumbers:

    #if Number == Comparison_Spotlight:
    #   continue #We skipping whatever number we're comparing to since it would be the null hypothesis
                #because it's the same data
    Other_Number_Occurance = Drawn[Number]
    Other_Number_of_Times_Drawn =int(np.sum(Other_Number_Occurance))
    t_stat, p_value = ttest_ind(List_of_Occurance, Other_Number_Occurance, equal_var = False)

    if p_value < alpha:
        Null_or_Not = 0
    else:
        Null_or_Not = 1
    Findings.append({
        'Comparing Number': Number,
        'Number of Times Drawn': Other_Number_of_Times_Drawn,
        'The difference in draws': Number_of_Times_Drawn - Other_Number_of_Times_Drawn,
        'The p-value of the difference': float(p_value),
        'The TStat between the Mega Ball numbers': np.round(float(t_stat), 2),
        'Null Hypothesis': Null_or_Not
        })
    
Findings_dataframe = pd.DataFrame(Findings)

sample_MB = Findings_dataframe.loc[Findings_dataframe['Comparing Number'] == Number]
rejected_MB = Findings_dataframe.loc[Findings_dataframe['Null Hypothesis'] == 0]
accepted_MB = Findings_dataframe.loc[Findings_dataframe['Null Hypothesis'] == 1]

######
print(rejected_MB[['Comparing Number', 'Number of Times Drawn', 'The difference in draws', 'The p-value of the difference']], '\n')
print(accepted_MB[['Comparing Number', 'Number of Times Drawn', 'The difference in draws', 'The p-value of the difference']], '\n')
######

NTD = Findings_dataframe['Number of Times Drawn']
Picked_least = NTD.min()
Picked_most = NTD.max()
bins = np.linspace(Picked_least, Picked_most, 9)
bins_inf = np.r_[-np.inf, bins, np.inf] 

Observed_Counts, _ = np.histogram(NTD, bins =bins_inf, density = False)

Expected_Avg = np.mean(NTD)
expected_std = np.std(NTD, ddof = 1)
if expected_std == 0:
    expected_std = 1.0
expected_prob = np.diff(norm.cdf(bins_inf, loc=Expected_Avg, scale=expected_std))
expected_count = expected_prob * np.sum(Observed_Counts)
#Calculates the expected probability of each bin based on the normal distribution curve.
if np.sum(expected_count) > 0:
    expected_count = expected_count * (np.sum(Observed_Counts)/np.sum(expected_count))

Min_picked_Obs = np.min(Observed_Counts)
Max_picked_Obs = np.max(Observed_Counts)

Chi_stat, P_Value = chisquare(f_obs = Observed_Counts, f_exp = expected_count)


plt.figure(figsize=(8, 5))
plt.hist(
    NTD,
    bins=bins,
    alpha=0.6,
    edgecolor='black',
    label='Observed Draw Counts',
)

x = np.linspace(Picked_least, Picked_most, 100)
bin_width = bins[1] - bins[0]
curve_y = (norm.pdf(x, loc=Expected_Avg, scale=expected_std)*len(NTD)*bin_width)
plt.plot(
    x,
    curve_y,
    linewidth=2,
    color='r',
    label='Expected Normal Distribution',
)

plt.xlabel('Number of Times Drawn')
plt.ylabel('Count of Mega Ball Numbers')
plt.title('Mega Ball Draw Frequency Distribution')
plt.legend()
plt.tight_layout()
plt.show()