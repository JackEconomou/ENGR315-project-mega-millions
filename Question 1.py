import numpy as np
from scipy.stats import ttest_1samp, ttest_ind, chisquare, norm
import pandas as pd
import matplotlib.pyplot as plt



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
Mega_Ball = Findings_dataframe['Comparing Number']
NTD = Findings_dataframe['Number of Times Drawn']

# Expected (uniform) draws per Mega Ball number
Expected_Avg = float(np.mean(NTD))
expected_std = float(np.std(NTD, ddof=1))
expected_NTD = np.full(len(NTD), Expected_Avg, dtype=float)

# Chi-square goodness-of-fit test across Mega Ball numbers
Chi_stat, P_Value = chisquare(f_obs=NTD, f_exp=expected_NTD)
print(f"Chi-square statistic: {Chi_stat:.4f}, p-value: {P_Value:.4f}")

# Bar chart with Mega Ball numbers on the x-axis and draw counts on the y-axis
plt.figure(figsize=(10, 5))
plt.bar(
    Mega_Ball,
    NTD,
    width=0.8,
    alpha=0.65,
    edgecolor='black',
    label='Observed Draw Counts',
)

# Line mapping the average number of times each Mega Ball number is drawn
plt.plot(
    Mega_Ball,
    expected_NTD,
    linewidth=2,
    color='r',
    linestyle='--',
    label=f'Average Draws ({Expected_Avg:.1f})',
)

plt.xticks(Mega_Ball)
plt.xlabel('Mega Ball Number')
plt.ylabel('Number of Times Drawn')
plt.title('Mega Ball Draw Counts vs. Average Distribution')
plt.legend()
plt.tight_layout()
plt.show()