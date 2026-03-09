import csv
import random

# WHAT-IF SCENARIO PARAMETERS
drought_intensity = 0.8  # 0 = normal, 1 = severe drought
noise_increase_factor = 1.5  # increase chainsaw noise during drought
vibration_increase_factor = 1.3  # increase vibration during drought

input_file = "chainsaw_data_100_rows.csv"
output_file = "chainsaw_data_100_rows_drought.csv"

print("Running WHAT-IF model: Drought Scenario - Increased Chainsaw Activity\n")
print("noise | vibration | chainsaw | WARNING")
print("-------------------------------------------------")

try:
    with open(input_file, "r", newline="") as infile, \
         open(output_file, "w", newline="") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.writer(outfile)

        # Write header
        writer.writerow(["vibration", "noise", "chainsaw", "warning"])

        for row in reader:
            try:
                # Original values
                noise = int(row["noise"])
                vibration = int(row["vibration"])
                chainsaw = row["chainsaw"].strip().upper() == "TRUE"

                # Increase noise and vibration due to drought
                if chainsaw:
                    noise_drought = int(noise * noise_increase_factor * (1 + drought_intensity))
                    vibration_drought = int(vibration * vibration_increase_factor * (1 + drought_intensity))
                else:
                    # Non-chainsaw noise/vibration remains similar
                    noise_drought = noise
                    vibration_drought = vibration

                # Check for warning condition
                warning = ""
                noise_threshold = 250  # example threshold
                vibration_threshold = 200  # example threshold

                if noise_drought > noise_threshold or vibration_drought > vibration_threshold:
                    warning = "CALL POLICE - MASS TREE LOGGING"

                # Print output
                print(f"{noise_drought} | {vibration_drought} | {chainsaw} | {warning}")

                # Write to CSV
                writer.writerow([vibration_drought, noise_drought, chainsaw, warning])

            except ValueError:
                continue

except FileNotFoundError:
    print(f"Input file '{input_file}' not found.")