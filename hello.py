# Agricultural Pest Information System

print("======================================")
print("     AGRICULTURAL PEST INFORMATION")
print("======================================")

pests = {
    "Aphid": "Damages leaves and plant stems.",
    "Whitefly": "Feeds on plant sap.",
    "Caterpillar": "Eats leaves and damages crops.",
    "Locust": "Feeds on agricultural plants."
}

print("\nAvailable pests:")

for pest in pests:
    print("-", pest)

selected_pest = input("\nEnter a pest name: ").strip().title()

if selected_pest in pests:
    print("\nPest Name:", selected_pest)
    print("Description:", pests[selected_pest])
else:
    print("\nSorry! Pest not found.")

# Display the total number of pests
print("\nTotal number of pests:", len(pests))

print("\nThank you for using this program!")
print("======================================")