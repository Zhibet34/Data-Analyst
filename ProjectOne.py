import pandas as pd

data = pd.read_csv('./medical-charges.csv')

print('=' * 60)
print('MEDICAL INSURANCE COST ANALYSIS BY REGION')
print('=' * 60)
print('')

print('##### Region: Northeast ######')
print('')

# Average cost of insurance in the northeast
northeast_charges = data[data['region'] == 'northeast']['charges']
print(f'Average insurance cost for the Northeast: ${northeast_charges.mean():.2f}')

# Average cost of insurance for non-smokers in the northeast
northeast_nonsmokers = data[(data['smoker'] == 'no') & (data['region'] == 'northeast')]
print(f'Average non-smokers insurance cost in the Northeast: ${northeast_nonsmokers["charges"].mean():.2f}')

# Average cost of insurance for non-smokers in the northeast with at least one child
northeast_nonsmokers_with_children = data[(data['smoker'] == 'no') & 
                                         (data['region'] == 'northeast') &
                                         (data['children'] >= 1)]
print(f'Average insurance cost for non-smokers in the Northeast with at least one child: ${northeast_nonsmokers_with_children["charges"].mean():.2f}')

# Average cost of insurance for non-smokers in the northeast with no children
northeast_nonsmokers_no_children = data[(data['smoker'] == 'no') & 
                                        (data['region'] == 'northeast') &
                                        (data['children'] == 0)]
print(f'Average insurance cost for non-smokers in the Northeast with no children: ${northeast_nonsmokers_no_children["charges"].mean():.2f}')

# Average cost of insurance for smokers in the northeast
northeast_smokers = data[(data['smoker'] == 'yes') & (data['region'] == 'northeast')]
print(f'Average smokers insurance cost in the Northeast: ${northeast_smokers["charges"].mean():.2f}')

# Average cost of insurance for smokers in the northeast with no children
northeast_smokers_no_children = data[(data['smoker'] == 'yes') & 
                                    (data['region'] == 'northeast') & 
                                    (data['children'] == 0)]
print(f'Average insurance cost for Northeast smokers with no children: ${northeast_smokers_no_children["charges"].mean():.2f}')

# Average cost of insurance for smokers in the northeast with at least one child
northeast_smokers_with_children = data[(data['smoker'] == 'yes') & 
                                      (data['region'] == 'northeast') & 
                                      (data['children'] >= 1)]
print(f'Average insurance cost for Northeast smokers with at least one child: ${northeast_smokers_with_children["charges"].mean():.2f}')

# Cost difference between smokers and non-smokers in Northeast
northeast_nonsmoker_avg = northeast_nonsmokers['charges'].mean()
northeast_smoker_avg = northeast_smokers['charges'].mean()
northeast_cost_difference = northeast_smoker_avg - northeast_nonsmoker_avg
print(f'\nSmokers pay ${northeast_cost_difference:.2f} more in medical insurance in the Northeast')

print('\n')
print('##### Region: Southeast ######')
print('')

# Average cost of insurance in the southeast
southeast_charges = data[data['region'] == 'southeast']['charges']
print(f'Average insurance cost for the Southeast: ${southeast_charges.mean():.2f}')

# Average cost of insurance for non-smokers in the southeast
southeast_nonsmokers = data[(data['smoker'] == 'no') & (data['region'] == 'southeast')]
print(f'Average non-smokers insurance cost in the Southeast: ${southeast_nonsmokers["charges"].mean():.2f}')

# Average cost of insurance for non-smokers in the southeast with at least one child
southeast_nonsmokers_with_children = data[(data['smoker'] == 'no') & 
                                         (data['region'] == 'southeast') &
                                         (data['children'] >= 1)]
print(f'Average insurance cost for non-smokers in the Southeast with at least one child: ${southeast_nonsmokers_with_children["charges"].mean():.2f}')

# Average cost of insurance for non-smokers in the southeast with no children
southeast_nonsmokers_no_children = data[(data['smoker'] == 'no') & 
                                        (data['region'] == 'southeast') &
                                        (data['children'] == 0)]
print(f'Average insurance cost for non-smokers in the Southeast with no children: ${southeast_nonsmokers_no_children["charges"].mean():.2f}')

# Average cost of insurance for smokers in the southeast
southeast_smokers = data[(data['smoker'] == 'yes') & (data['region'] == 'southeast')]
print(f'Average smokers insurance cost in the Southeast: ${southeast_smokers["charges"].mean():.2f}')

# Average cost of insurance for smokers in the southeast with no children
southeast_smokers_no_children = data[(data['smoker'] == 'yes') & 
                                    (data['region'] == 'southeast') & 
                                    (data['children'] == 0)]
print(f'Average insurance cost for Southeast smokers with no children: ${southeast_smokers_no_children["charges"].mean():.2f}')

# Average cost of insurance for smokers in the southeast with at least one child
southeast_smokers_with_children = data[(data['smoker'] == 'yes') & 
                                      (data['region'] == 'southeast') & 
                                      (data['children'] >= 1)]
print(f'Average insurance cost for Southeast smokers with at least one child: ${southeast_smokers_with_children["charges"].mean():.2f}')

# Cost difference between smokers and non-smokers in Southeast
southeast_nonsmoker_avg = southeast_nonsmokers['charges'].mean()
southeast_smoker_avg = southeast_smokers['charges'].mean()
southeast_cost_difference = southeast_smoker_avg - southeast_nonsmoker_avg
print(f'\nSmokers pay ${southeast_cost_difference:.2f} more in medical insurance in the Southeast')

print('\n' + '=' * 60)
print('REGIONAL COMPARISON: SOUTHEAST vs NORTHEAST')
print('=' * 60)
print('')

# Regional Comparison Calculations
# Calculate Northeast averages
northeast_avg = data[data['region'] == 'northeast']['charges'].mean()
northeast_nonsmokers_avg = data[(data['region'] == 'northeast') & (data['smoker'] == 'no')]['charges'].mean()
northeast_smokers_avg = data[(data['region'] == 'northeast') & (data['smoker'] == 'yes')]['charges'].mean()

# Calculate Southeast averages
southeast_avg = data[data['region'] == 'southeast']['charges'].mean()
southeast_nonsmokers_avg = data[(data['region'] == 'southeast') & (data['smoker'] == 'no')]['charges'].mean()
southeast_smokers_avg = data[(data['region'] == 'southeast') & (data['smoker'] == 'yes')]['charges'].mean()

# Overall difference
overall_diff = southeast_avg - northeast_avg
print(f'Overall Difference: Southeast is ${overall_diff:.2f} {"higher" if overall_diff > 0 else "lower"} than Northeast')

# Non-smokers difference
nonsmokers_diff = southeast_nonsmokers_avg - northeast_nonsmokers_avg
print(f'Non-smokers Difference: Southeast is ${nonsmokers_diff:.2f} {"higher" if nonsmokers_diff > 0 else "lower"} than Northeast')

# Smokers difference
smokers_diff = southeast_smokers_avg - northeast_smokers_avg
print(f'Smokers Difference: Southeast is ${smokers_diff:.2f} {"higher" if smokers_diff > 0 else "lower"} than Northeast')

print('\n##### Percentage Differences ######')
print('')

# Percentage differences
overall_pct_diff = ((southeast_avg - northeast_avg) / northeast_avg) * 100
print(f'Overall: Southeast is {overall_pct_diff:+.1f}% {"higher" if overall_pct_diff > 0 else "lower"} than Northeast')

nonsmokers_pct_diff = ((southeast_nonsmokers_avg - northeast_nonsmokers_avg) / northeast_nonsmokers_avg) * 100
print(f'Non-smokers: Southeast is {nonsmokers_pct_diff:+.1f}% {"higher" if nonsmokers_pct_diff > 0 else "lower"} than Northeast')

smokers_pct_diff = ((southeast_smokers_avg - northeast_smokers_avg) / northeast_smokers_avg) * 100
print(f'Smokers: Southeast is {smokers_pct_diff:+.1f}% {"higher" if smokers_pct_diff > 0 else "lower"} than Northeast')

print('\n##### Summary Statistics ######')
print('')

# Display summary table
comparison_data = {
    'Metric': ['Overall Average', 'Non-smokers Average', 'Smokers Average'],
    'Northeast': [f'${northeast_avg:.2f}', f'${northeast_nonsmokers_avg:.2f}', f'${northeast_smokers_avg:.2f}'],
    'Southeast': [f'${southeast_avg:.2f}', f'${southeast_nonsmokers_avg:.2f}', f'${southeast_smokers_avg:.2f}'],
    'Absolute Difference': [f'${abs(overall_diff):.2f}', f'${abs(nonsmokers_diff):.2f}', f'${abs(smokers_diff):.2f}'],
    'Percentage Difference': [f'{overall_pct_diff:+.1f}%', f'{nonsmokers_pct_diff:+.1f}%', f'{smokers_pct_diff:+.1f}%']
}

comparison_df = pd.DataFrame(comparison_data)
print(comparison_df.to_string(index=False))

print('\n##### Key Insights ######')
print('')

# Determine which region is more expensive overall
if southeast_avg > northeast_avg:
    print(f'✓ The Southeast region is more expensive overall by ${overall_diff:.2f} ({overall_pct_diff:.1f}%)')
else:
    print(f'✓ The Northeast region is more expensive overall by ${abs(overall_diff):.2f} ({abs(overall_pct_diff):.1f}%)')

# Compare smoker premiums
smoker_premium_ne = northeast_smokers_avg - northeast_nonsmokers_avg
smoker_premium_se = southeast_smokers_avg - southeast_nonsmokers_avg
smoker_premium_diff = smoker_premium_se - smoker_premium_ne

print(f'✓ Smoker premium (vs non-smokers):')
print(f'  - Northeast: ${smoker_premium_ne:.2f}')
print(f'  - Southeast: ${smoker_premium_se:.2f}')
print(f'  - Difference: ${smoker_premium_diff:.2f}')

if smoker_premium_diff > 0:
    print(f'  → Smoking costs ${smoker_premium_diff:.2f} MORE extra in Southeast')
else:
    print(f'  → Smoking costs ${abs(smoker_premium_diff):.2f} LESS extra in Southeast')

print('\n' + '=' * 60)
print('ANALYSIS COMPLETE')
print('=' * 60)