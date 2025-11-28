import csv
import os

# ----------------------------
# Settings
# ----------------------------
CSV_FILE = "jumpers.csv"
OUTPUT_DIR = "jumper"        # <-- output folder
START_SKILL = 650
END_SKILL = 1200             # capped maximum skill

XML_TEMPLATE = """
<skijumper version="DSJ4-1.12.0" skill-normal="{skill}" skill-large="{skill}" skill-flying="{skill}">
    <outfit version="DSJ4-1.11.0">
        <helmet>
            <texturing name="" custom="false"/>
            <colors shell="0xfff21e" padding="0x111111" strap="0x111111"/>
        </helmet>
        <goggles>
            <texturing name="Default" custom="false"/>
            <colors frame="0x0011ae" visor="0x000857" strap="0x111111"/>
            <settings visor-transparency="0.25"/>
        </goggles>
        <face>
            <texturing name="Default" custom="false"/>
        </face>
        <collar>
            <texturing name="" custom="false"/>
            <colors collar="0xffffff"/>
        </collar>
        <suit>
            <texturing name="" custom="false"/>
            <colors sleeves-front="0x910075" sleeves-rear="0x000000" pants-front="0x000000"
                    pants-rear="0x910075" edges="0x333333" zips="0xcccccc"/>
            <settings cut="0"/>
        </suit>
        <gloves>
            <texturing name="" custom="false"/>
            <colors gloves="0xa9a9aa" palm="0x878788"/>
        </gloves>
        <boots>
            <texturing name="Default" custom="false"/>
            <colors boots="0xa9a9aa" outsole="0x545455"/>
        </boots>
        <bindings>
            <texturing name="" custom="false"/>
            <colors front="0x000000" rear="0x000000" stick="0x777777" clip="0xcccccc"/>
        </bindings>
        <skis>
            <texturing name="Default" custom="false"/>
            <colors top="0x87ff04" bottom="0x87ff04" sides="0x87ff04"/>
        </skis>
    </outfit>
</skijumper>
"""

# ----------------------------
# Ensure output folder exists
# ----------------------------
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ----------------------------
# Read CSV
# ----------------------------
rows = []
with open(CSV_FILE, newline="", encoding="cp1250", errors="replace") as f:
    reader = csv.DictReader(f)
    for r in reader:
        rows.append(r)

total = len(rows)

# Determine step size
if total > 1:
    step = (END_SKILL - START_SKILL) / (total - 1)
else:
    step = 0

# ----------------------------
# Generate XML files
# ----------------------------
for i, row in enumerate(rows):
    skill_value = int(START_SKILL + step * i)

    # Build filename inside /jumper folder
    filename = os.path.join(OUTPUT_DIR, f"{row['Zawodnik']}-{row['Kraj']}.xml")

    xml_content = XML_TEMPLATE.format(skill=skill_value)

    # Write file
    with open(filename, "w", encoding="utf-8") as file:
        file.write(xml_content)

    print(f"Generated: {filename} (skill={skill_value})")

print("Done.")