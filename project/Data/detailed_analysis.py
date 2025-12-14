#!/usr/bin/env python
"""
Detailed analysis of lottery-SET matches
"""
import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).parent

def main():
    # Load the matches file
    df = pd.read_csv(DATA_PATH / "Lottery_Sets_Matches.csv")
    
    print("="*70)
    print("         DETAILED ANALYSIS - LOTTERY vs SETS MATCHES")
    print("="*70)
    
    # Get SET columns
    set_cols = [col for col in df.columns if col.startswith('SET')]
    
    print(f"\nTotal draws analyzed: {len(df)}")
    print(f"Number of SETs: {len(set_cols)}")
    
    # 1. Statistics per SET
    print("\n" + "="*70)
    print("1. STATISTICS PER SET")
    print("="*70)
    print(f"{'SET':<8} {'Mean':<8} {'Min':<8} {'Max':<8} {'Std Dev':<10}")
    print("-"*50)
    for col in set_cols:
        mean = df[col].mean()
        min_val = df[col].min()
        max_val = df[col].max()
        std = df[col].std()
        print(f"{col:<8} {mean:<8.2f} {min_val:<8} {max_val:<8} {std:<10.2f}")
    
    # 2. Distribution of matches
    print("\n" + "="*70)
    print("2. DISTRIBUTION OF MATCHES (How many times each match count appeared)")
    print("="*70)
    
    for col in set_cols:
        print(f"\n{col}:")
        value_counts = df[col].value_counts().sort_index()
        for matches, count in value_counts.items():
            pct = (count / len(df)) * 100
            bar = "#" * int(pct / 2)
            print(f"  {matches} matches: {count:>5} times ({pct:>5.1f}%) {bar}")
    
    # 3. Best SET for each draw (most matches)
    print("\n" + "="*70)
    print("3. BEST SET FOR EACH DRAW (Most matches)")
    print("="*70)
    
    df['Best_SET'] = df[set_cols].idxmax(axis=1)
    df['Best_Matches'] = df[set_cols].max(axis=1)
    
    best_set_counts = df['Best_SET'].value_counts()
    print("\nHow many times each SET was the best:")
    for set_name, count in best_set_counts.items():
        pct = (count / len(df)) * 100
        print(f"  {set_name}: {count} times ({pct:.1f}%)")
    
    # 4. Perfect matches (6 out of 6)
    print("\n" + "="*70)
    print("4. PERFECT MATCHES (6 out of 6)")
    print("="*70)
    
    for col in set_cols:
        perfect = df[df[col] == 6]
        if len(perfect) > 0:
            print(f"\n{col} - {len(perfect)} draws with 6 matches:")
            for _, row in perfect.head(10).iterrows():
                print(f"  Draw {row['Lottery_No']}, Date: {row['Date']}, Numbers: {row['Numbers']}")
    
    # 5. High matches (5 or more)
    print("\n" + "="*70)
    print("5. HIGH MATCHES (5 or more)")
    print("="*70)
    
    for col in set_cols:
        high = df[df[col] >= 5]
        print(f"{col}: {len(high)} draws with 5+ matches ({len(high)/len(df)*100:.1f}%)")
    
    # 6. Low matches (0 or 1)
    print("\n" + "="*70)
    print("6. LOW MATCHES (0 or 1)")
    print("="*70)
    
    for col in set_cols:
        low = df[df[col] <= 1]
        print(f"{col}: {len(low)} draws with 0-1 matches ({len(low)/len(df)*100:.1f}%)")
    
    # 7. Recent draws analysis (last 50)
    print("\n" + "="*70)
    print("7. ANALYSIS OF LAST 50 DRAWS")
    print("="*70)
    
    recent = df.head(50)
    print(f"\n{'SET':<8} {'Recent Avg':<12} {'Total Avg':<12} {'Diff':<10} {'Trend':<6}")
    print("-"*50)
    for col in set_cols:
        recent_mean = recent[col].mean()
        total_mean = df[col].mean()
        diff = recent_mean - total_mean
        trend = "UP" if diff > 0.1 else ("DOWN" if diff < -0.1 else "SAME")
        print(f"{col:<8} {recent_mean:<12.2f} {total_mean:<12.2f} {diff:>+.2f}     {trend}")
    
    # 8. Sample of results
    print("\n" + "="*70)
    print("8. SAMPLE - FIRST 20 DRAWS")
    print("="*70)
    
    sample = df.head(20)[['Lottery_No', 'Date', 'Numbers'] + set_cols[:8]]
    print(sample.to_string(index=False))
    
    # 9. Sample continued (SET9-SET16)
    print("\n" + "="*70)
    print("   SAMPLE CONTINUED (SET9-SET16)")
    print("="*70)
    sample2 = df.head(20)[['Lottery_No'] + set_cols[8:]]
    print(sample2.to_string(index=False))
    
    # 10. Correlation between SETs
    print("\n" + "="*70)
    print("9. CORRELATION BETWEEN SETS (Similar SETs show high correlation)")
    print("="*70)
    
    corr = df[set_cols].corr()
    print("\nHigh correlations (> 0.5):")
    for i, col1 in enumerate(set_cols):
        for col2 in set_cols[i+1:]:
            c = corr.loc[col1, col2]
            if c > 0.5:
                print(f"  {col1} <-> {col2}: {c:.3f}")
    
    # 10. Total 5 and 6 matches analysis
    print("\n" + "="*70)
    print("10. TOTAL 5 AND 6 MATCHES ANALYSIS (Across ALL draws)")
    print("="*70)
    
    # Count 5 and 6 matches per SET
    print("\n--- COUNT PER SET ---")
    print(f"{'SET':<8} {'5 Matches':<14} {'6 Matches':<14} {'Total 5+6':<14}")
    print("-"*70)
    
    total_5_all = 0
    total_6_all = 0
    
    for col in set_cols:
        count_5 = len(df[df[col] == 5])
        count_6 = len(df[df[col] == 6])
        total = count_5 + count_6
        pct_5 = (count_5 / len(df)) * 100
        pct_6 = (count_6 / len(df)) * 100
        pct_total = (total / len(df)) * 100
        total_5_all += count_5
        total_6_all += count_6
        print(f"{col:<8} {count_5:>4} ({pct_5:>4.1f}%)    {count_6:>4} ({pct_6:>4.1f}%)    {total:>4} ({pct_total:>4.1f}%)")
    
    print("-"*70)
    pct_5_total = (total_5_all / (len(df) * len(set_cols))) * 100
    pct_6_total = (total_6_all / (len(df) * len(set_cols))) * 100
    pct_all = ((total_5_all + total_6_all) / (len(df) * len(set_cols))) * 100
    print(f"{'TOTAL':<8} {total_5_all:>4} ({pct_5_total:>4.1f}%)    {total_6_all:>4} ({pct_6_total:>4.1f}%)    {total_5_all + total_6_all:>4} ({pct_all:>4.1f}%)")
    
    # Summary statistics
    print(f"\n--- GRAND TOTALS ---")
    print(f"Total 5-match occurrences across all SETs: {total_5_all}")
    print(f"Total 6-match occurrences across all SETs: {total_6_all}")
    print(f"Total 5+6 matches: {total_5_all + total_6_all}")
    print(f"Average 5-matches per SET: {total_5_all / len(set_cols):.1f}")
    print(f"Average 6-matches per SET: {total_6_all / len(set_cols):.1f}")
    
    # Per draw analysis - how many SETs had 5+ matches in each draw
    print(f"\n--- PER DRAW ANALYSIS ---")
    df['Count_5_matches'] = (df[set_cols] == 5).sum(axis=1)
    df['Count_6_matches'] = (df[set_cols] == 6).sum(axis=1)
    df['Count_5_or_6'] = df['Count_5_matches'] + df['Count_6_matches']
    
    print(f"\nDraws where at least one SET had 5+ matches: {len(df[df['Count_5_or_6'] > 0])} ({len(df[df['Count_5_or_6'] > 0])/len(df)*100:.1f}%)")
    print(f"Draws where at least one SET had exactly 5 matches: {len(df[df['Count_5_matches'] > 0])} ({len(df[df['Count_5_matches'] > 0])/len(df)*100:.1f}%)")
    print(f"Draws where at least one SET had 6 matches: {len(df[df['Count_6_matches'] > 0])} ({len(df[df['Count_6_matches'] > 0])/len(df)*100:.1f}%)")
    
    print(f"\n--- DISTRIBUTION: How many SETs had 5+ matches per draw ---")
    for count in range(0, df['Count_5_or_6'].max() + 1):
        num_draws = len(df[df['Count_5_or_6'] == count])
        pct = (num_draws / len(df)) * 100
        bar = "#" * int(pct / 2)
        print(f"  {count} SETs: {num_draws:>5} draws ({pct:>5.1f}%) {bar}")
    
    # List draws with multiple SETs having 6 matches
    print(f"\n--- DRAWS WITH MULTIPLE SETs HAVING 6 MATCHES ---")
    multi_6 = df[df['Count_6_matches'] > 1]
    if len(multi_6) > 0:
        for _, row in multi_6.iterrows():
            sets_with_6 = [col for col in set_cols if row[col] == 6]
            print(f"  Draw {row['Lottery_No']}, Date: {row['Date']}, Numbers: {row['Numbers']}")
            print(f"    SETs with 6 matches: {', '.join(sets_with_6)}")
    else:
        print("  No draws found with multiple SETs having 6 matches")
    
    # 11. Summary statistics
    print("\n" + "="*70)
    print("11. SUMMARY")
    print("="*70)
    
    print("\nBest performing SETs (highest average matches):")
    set_means = {col: df[col].mean() for col in set_cols}
    sorted_sets = sorted(set_means.items(), key=lambda x: x[1], reverse=True)
    for i, (set_name, mean) in enumerate(sorted_sets[:5], 1):
        print(f"  {i}. {set_name}: {mean:.3f}")
    
    print("\nWorst performing SETs (lowest average matches):")
    for i, (set_name, mean) in enumerate(sorted_sets[-5:], 1):
        print(f"  {i}. {set_name}: {mean:.3f}")


if __name__ == "__main__":
    main()
