import csv
import random

# WHAT-IF SCENARIO PARAMETERS
rainfall_intensity = 0.7  # 0 = no rain, 1 = heavy rain
chainsaw_detection_drop = 0.3  # probability that a real chainsaw is missed

input_file = "chainsaw_data_100_rows.csv"
output_file = "chainsaw_data_100_rows_whatif.csv"

print("Running WHAT-IF model: Increased Rainfall & Lower Chainsaw Detection\n")
print("noise | vibration | chainsaw (simulated)")
print("-------------------------------------------------")

try:
    with open(input_file, "r", newline="") as infile, \
         open(output_file, "w", newline="") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.writer(outfile)

        # Write header
        writer.writerow(["vibration", "noise", "chainsaw"])

        for row in reader:
            try:
                # Read original values
                noise = int(row["noise"])
                vibration = int(row["vibration"])
                chainsaw_orig = row["chainsaw"].strip().upper() == "TRUE"

                # Apply rainfall noise
                rain_noise = int(random.uniform(0, 50) * rainfall_intensity)
                noise_whatif = noise + rain_noise

                # Simulate lower chainsaw detection
                chainsaw_whatif = chainsaw_orig
                if chainsaw_orig and random.random() < chainsaw_detection_drop:
                    chainsaw_whatif = False  # missed detection
                elif not chainsaw_orig and random.random() < 0.1 * rainfall_intensity:
                    chainsaw_whatif = True  # false positive due to noise

                # Print result
                print(f"{noise_whatif} | {vibration} | {chainsaw_whatif}")

                # Write to output CSV
                writer.writerow([vibration, noise_whatif, chainsaw_whatif])

            except ValueError:
                continue

except FileNotFoundError:
    print(f"Input file '{input_file}' not found.")