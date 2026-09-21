# Blackboard Upload Guide — PT PDA1

## Prerequisites

1. **Application Key** and **Application Secret** from IT (REST API integration)
2. Python with `requests` installed (`uv pip install requests`)

## Setup

Create a file `pt/pda1/.env` with your credentials (never commit this):

```
BB_URL=https://blackboard.ie.edu
BB_APP_KEY=your_application_key
BB_APP_SECRET=your_application_secret
BB_COURSE_ID=_152251_1
```

## Upload Script

Run the upload script from the repo root:

```bash
python pt/pda1/upload_to_blackboard.py
```

The script will:

1. Authenticate using OAuth2 client credentials
2. Create the folder structure in Blackboard:
   - `Notebooks` — all session notebooks
   - `Data` — CSV and JSON data files
   - `Homework` — homework assignments (unsolved only, solved kept separate)
   - `Exams` — mid-term exam materials
3. Upload all files to their respective folders

## Manual Upload (Fallback)

If the API doesn't work, upload manually at:
`https://blackboard.ie.edu/ultra/courses/_152251_1/outline`

### Folder structure to create in Blackboard:

```
Course Content/
├── S01 — Variables and Types (Live)/
│   └── s01_variables_and_types.ipynb
├── S02 — Operations and Strings (Forum)/
│   ├── s02_operations_and_strings.ipynb
│   └── s02_operations_and_strings_solved.ipynb
├── S03 — Data Structures (Live)/
│   └── s03_data_structures.ipynb
├── S04 — Data Structures Practice (Forum)/
│   ├── s04_data_structures_practice.ipynb
│   └── s04_data_structures_practice_solved.ipynb
├── S05 — Flow Control (Live)/
│   └── s05_flow_control.ipynb
├── S06 — Flow Control Practice (Forum)/
│   ├── s06_flow_control_practice.ipynb
│   └── s06_flow_control_practice_solved.ipynb
├── S07 — Functions (Live)/
│   └── s07_functions.ipynb
├── S08 — Functions Practice (Forum)/
│   ├── s08_functions_practice.ipynb
│   └── s08_functions_practice_solved.ipynb
├── S09 — Mid-Term Exam (Live)/
│   ├── mid_term.ipynb (upload during/after exam)
│   └── wine.json
├── S10 — Reading Files (Forum)/
│   ├── s10_reading_files.ipynb
│   └── s10_reading_files_solved.ipynb
├── S11 — Intro to Pandas (Live)/
│   └── s11_intro_to_pandas.ipynb
├── S12 — Pandas Practice (Forum)/
│   ├── s12_pandas_practice.ipynb
│   └── s12_pandas_practice_solved.ipynb
├── S13 — Data Visualization (Live)/
│   └── s13_data_visualization_plotly.ipynb
├── S14 — Final Exam (Forum)/
│   └── (multiple choice — set up in Blackboard test tool)
├── Data/
│   ├── animals.csv
│   ├── energy.csv
│   ├── history.json
│   ├── social_media_addiction.csv
│   ├── StreamingHistory_music_0.json
│   └── StreamingHistory_music_1.json
└── Homework/
    ├── s01_homework.ipynb
    ├── s03_homework.ipynb
    ├── s05_homework.ipynb
    ├── s07_homework.ipynb
    └── s11_homework.ipynb
```

### Tips for manual upload

- Create each session as a **Content Folder** in the course outline
- Upload the notebook(s) inside each folder
- For forum sessions, upload both unsolved and solved versions
- Upload the `Data/` files once — students will need them from S08 onwards
- Upload homework unsolved versions only; release solved after the deadline
- **Do NOT upload** `mid_term_solved.ipynb` or homework solved versions until after their deadlines

## What NOT to upload

- `_solved` versions of exams (release after grading)
- Homework `_solved` versions (release after deadline)
- `.env` files
- `syllabus.md` (already have the PDF version on Blackboard)

## API Reference

| Action | Endpoint | Method |
|--------|----------|--------|
| Authenticate | `/learn/api/public/v1/oauth2/token` | POST |
| List contents | `/learn/api/public/v1/courses/{courseId}/contents` | GET |
| Create folder | `/learn/api/public/v1/courses/{courseId}/contents` | POST |
| Create child | `/learn/api/public/v1/courses/{courseId}/contents/{folderId}/children` | POST |
| Upload file | `/learn/api/public/v1/uploads` | POST |

### Content handler types

| Type | contentHandler.id |
|------|-------------------|
| Folder | `resource/x-bb-folder` |
| File | `resource/x-bb-file` |
| Document | `resource/x-bb-document` |
| External link | `resource/x-bb-externallink` |
