print("======================================")
print("     AGRICULTURAL PEST INFORMATION")
print("======================================")

# Information about agricultural pests
pests = {
    "Aphid": "Damages leaves and plant stems.",
    "Whitefly": "Feeds on plant sap.",
    "Caterpillar": "Eats leaves and damages crops.",
    "Locust": "Feeds on agricultural plants."
}

# Display available pests
print("\nAvailable pests:")

for pest in pests:
    print("-", pest)

# Get pest name from the user
selected_pest = input("\nEnter a pest name: ").strip()

# Check pest information
if selected_pest in pests:

    print("\nPest Name:", selected_pest)
    print("Description:", pests[selected_pest])

else:

    print("\nSorry! Pest not found.")

# End of program
print("\nThank you for using this program!")
print("======================================")