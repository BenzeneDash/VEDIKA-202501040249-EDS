# ============================================
# Enron Email Dataset Analysis using CSV File
# ============================================

import pandas as pd
import numpy as np

# ============================================
# Import Dataset
# ============================================

# Replace with your actual CSV file name
emails = pd.read_csv("enron_email_dataset.csv")

print("\n========== Enron Email Dataset ==========")
print(emails)

# ============================================
# Problem 1: Find total number of emails
# ============================================

print("\nProblem 1: Total Number of Emails")
print(len(emails))

# ============================================
# Problem 2: Find unique senders
# ============================================

print("\nProblem 2: Unique Senders")
print(emails['Sender'].unique())

# ============================================
# Problem 3: Calculate average email length
# ============================================

print("\nProblem 3: Average Email Length")
print(emails['Email_Length'].mean())

# ============================================
# Problem 4: Sender with maximum emails
# ============================================

print("\nProblem 4: Sender with Maximum Emails")
print(emails['Sender'].value_counts().idxmax())

# ============================================
# Problem 5: Emails with spam score > 3
# ============================================

print("\nProblem 5: Emails with Spam Score Greater than 3")
print(emails[emails['Spam_Score'] > 3])

# ============================================
# Problem 6: Department-wise response time
# ============================================

print("\nProblem 6: Department-wise Average Response Time")
print(emails.groupby('Department')['Response_Time'].mean())

# ============================================
# Problem 7: Total attachments shared
# ============================================

print("\nProblem 7: Total Attachments Shared")
print(emails['Attachments'].sum())

# ============================================
# Problem 8: Sort emails by email length
# ============================================

print("\nProblem 8: Emails Sorted by Email Length")
print(emails.sort_values(by='Email_Length'))

# ============================================
# Problem 9: Top 5 longest emails
# ============================================

print("\nProblem 9: Top 5 Longest Emails")
print(emails.nlargest(5, 'Email_Length'))

# ============================================
# Problem 10: Minimum spam score
# ============================================

print("\nProblem 10: Minimum Spam Score")
print(emails['Spam_Score'].min())

# ============================================
# Problem 11: Average attachments
# ============================================

print("\nProblem 11: Average Attachments")
print(emails['Attachments'].mean())

# ============================================
# Problem 12: Maximum email length
# ============================================

print("\nProblem 12: Maximum Email Length")
print(emails['Email_Length'].max())

# ============================================
# Problem 13: Add priority category using NumPy
# ============================================

emails['Priority'] = np.where(
    emails['Email_Length'] > 400,
    'High',
    'Low'
)

print("\nProblem 13: Priority Category Added")
print(emails[['Email_ID', 'Email_Length', 'Priority']])

# ============================================
# Problem 14: Emails with > 2 attachments
# ============================================

print("\nProblem 14: Emails with More than 2 Attachments")
print(emails[emails['Attachments'] > 2])

# ============================================
# Problem 15: Correlation between
# email length and attachments
# ============================================

print("\nProblem 15: Correlation Between Email Length and Attachments")
print(emails['Email_Length'].corr(emails['Attachments']))

# ============================================
# Problem 16: Department-wise email count
# ============================================

print("\nProblem 16: Department-wise Email Count")
print(emails['Department'].value_counts())

# ============================================
# Problem 17: Standard deviation of spam score
# ============================================

print("\nProblem 17: Standard Deviation of Spam Score")
print(emails['Spam_Score'].std())

# ============================================
# Problem 18: Replace spam scores > 4
# ============================================

emails['Spam_Score'] = np.where(
    emails['Spam_Score'] > 4,
    4,
    emails['Spam_Score']
)

print("\nProblem 18: Updated Spam Scores")
print(emails[['Email_ID', 'Spam_Score']])

# ============================================
# Problem 19: Export cleaned dataset to CSV
# ============================================

emails.to_csv("cleaned_enron_dataset.csv", index=False)

print("\nProblem 19: Dataset Exported Successfully")

# ============================================
# Problem 20: Median email length
# ============================================

print("\nProblem 20: Median Email Length")
print(emails['Email_Length'].median())

# ============================================
# Final Updated Dataset
# ============================================

print("\n========== Final Updated Dataset ==========")
print(emails)
