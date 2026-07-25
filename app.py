import pandas as pd
import random

st.set_page_config(page_title="Worksheet Generator", layout="wide")

st.title("📝 Visual Discrimination Worksheet Generator")

st.write("Enter between 2 and 10 items.")

num_items = st.slider("Number of Items", 2, 10, 4)

items = []

cols = st.columns(num_items)

for i in range(num_items):
    with cols[i]:
        item = st.text_input(f"Item {i+1}", value="", key=i)
        items.append(item)

items = [x.strip() for x in items if x.strip() != ""]

if len(items) >= 2:

    target = st.selectbox("Target Item", items)

    total_cells = st.slider(
        "Total Worksheet Items",
        40,
        200,
        100,
        step=10
    )

    target_percent = st.slider(
        "Target Frequency (%)",
        10,
        80,
        20
    )

    columns = st.slider(
        "Number of Columns",
        4,
        10,
        8
    )

    if st.button("Generate Worksheet"):

        target_count = round(total_cells * target_percent / 100)

        worksheet = []

        worksheet.extend([target] * target_count)

        remaining = total_cells - target_count

        distractors = [x for x in items if x != target]

        for i in range(remaining):
            worksheet.append(random.choice(distractors))

        random.shuffle(worksheet)

        st.success("Worksheet Generated")

        rows = [
            worksheet[i:i + columns]
            for i in range(0, len(worksheet), columns)
        ]

       import pandas as pd

rows = [
    worksheet[i:i + columns]
    for i in range(0, len(worksheet), columns)
]

df = pd.DataFrame(rows)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)
