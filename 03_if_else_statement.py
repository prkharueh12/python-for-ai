is_enable = False

pass_rate = 95

if pass_rate <= 93:
    is_enable = False
else:
    is_enable = True

print(f"Test execution status {is_enable}")

# Combine conditions with and, or, not:

is_citizen = True
age_voter = 36

if is_citizen and age_voter >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

# Reverse the condition
is_sunny = False
if not is_sunny:
    print("Watch movie")
else:
    print("Let's go outside")
