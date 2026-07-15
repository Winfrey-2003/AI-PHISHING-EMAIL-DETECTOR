import csv

INPUT_FILE = "datasets/mydata.csv"
OUTPUT_FILE = "datasets/mydata_repaired.csv"

rows_processed = 0
rows_skipped = 0

with open(INPUT_FILE, "r", encoding="utf-8", errors="replace", newline="") as infile, \
     open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Write the correct header
    writer.writerow(["Serial", "Email Text", "Email Type"])

    # Skip the broken header
    next(reader, None)

    for row in reader:
        if len(row) >= 3:
            serial = row[0].strip()
            email_text = row[1].strip()
            email_type = row[2].strip()

            writer.writerow([serial, email_text, email_type])
            rows_processed += 1
        else:
            rows_skipped += 1

print(f"Finished!")
print(f"Rows written : {rows_processed}")
print(f"Rows skipped : {rows_skipped}")
print(f"Saved to     : {OUTPUT_FILE}")