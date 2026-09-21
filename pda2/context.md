# PDA2 Course Materials Context

## Session Summary

Created 4 OOP sessions (9-12) + 1 OOP homework + 1 command line session (13) + 1 Streamlit session (14) + 1 Streamlit homework for the PDA2 repository.

## Files Created

### Session 9: Introduction to OOP
- `/class_material/s09_intro_to_oop/s09_intro_to_oop.ipynb`
- `/class_material/s09_intro_to_oop/data/employees.csv` (100 rows)

**Topics**: Classes, `__init__`, `self`, instance vs class attributes, methods, BankAccount example, Employee class with CSV loading

### Session 10: Inheritance and Special Methods
- `/class_material/s10_inheritance_special_methods/s10_inheritance_special_methods.ipynb`
- `/class_material/s10_inheritance_special_methods/data/products.csv` (150 rows)

**Topics**: Inheritance, `super()`, method overriding, `__str__`, `__repr__`, Shape hierarchy, Product hierarchy

### Session 11: Advanced OOP
- `/class_material/s11_advanced_oop/s11_advanced_oop.ipynb`
- `/class_material/s11_advanced_oop/data/transactions.csv` (200 rows)

**Topics**: Arithmetic operators (`__add__`, `__sub__`, `__mul__`, `__eq__`), container methods (`__len__`, `__getitem__`, `__iter__`), encapsulation, properties, error handling, custom exceptions, polymorphism, Portfolio class

### Session 12: OOP Practice (TMDB API)
- `/class_material/s12_oop_practice/s12_oop_practice.ipynb` (unsolved)
- `/class_material/s12_oop_practice/s12_oop_practice_solved.ipynb`
- `/class_material/s12_oop_practice/example.env`
- `/class_material/s12_oop_practice/s12_oop_practice_regression_solved.ipynb` (archived - original LinearRegression version)

**Topics**: Build Movie and TMDBManager classes with TMDB API integration, covering 11 progressive exercises:
- Exercise 1-3: Basic class structure, `__str__`, `__repr__`, properties
- Exercise 4: Comparison methods (`__eq__`, `__lt__`, `__gt__`)
- Exercise 5: Helper function to create movies from API
- Exercise 6-7: MovieCollection with container methods (`__len__`, `__getitem__`, `__iter__`), filtering, sorting
- Exercise 8: Persistence (save to JSON)
- Exercise 9: Custom exceptions and error handling
- Exercise 10: TMDBManager with caching and encapsulation
- Exercise 11: Full integration

### Homework: DataAnalyzer Class
- `/homework/oop/oop_homework.ipynb` (unsolved)
- `/homework/oop/oop_homework_solved.ipynb`
- `/homework/oop/summary.md`
- `/homework/oop/ecommerce_orders.csv` (5000 rows with data quality issues)

**Note**: Files are in `/homework/oop/` - plan specified `/homework/s09_oop/`

**Topics**: 7-part assignment building DataAnalyzer class with data cleaning, aggregation, special methods, custom exceptions, export

### Session 13: Command Line Basics
- `/class_material/s13_command_line/s13_command_line.ipynb` (all-markdown notebook)
- `/class_material/s13_command_line/practice/` — practice folder with subfolders and files for hands-on exercises
  - `readme.txt`, `reports/q1-q3_sales.txt`, `data/customers.txt`, `data/products.txt`, `data/archive/old_data.txt`
  - `scripts/hello.py`, `scripts/greet.py` (runnable demos)
  - `scripts/calculator_solved.py`, `scripts/report_solved.py` (exercise solutions)
  - `notes/meeting_notes.txt`, `notes/todo.txt`

**Topics**: GUI vs CLI, opening the terminal (Mac + Windows), navigating the file system (`pwd`/`cd`, `ls`/`dir`, `cd`), working with files (`cat`/`type`, `mkdir`), running Python scripts from the terminal, exercises (scavenger hunt, calculator script, report script)

**Design**: All-markdown notebook with Mac/Windows commands shown in parallel tables. Practice folder provides hands-on files for every example.

### Session 14: Introduction to Streamlit
- `/class_material/s14_intro_to_streamlit/s14_intro_to_streamlit.ipynb`
- `/class_material/s14_intro_to_streamlit/data/sales_dashboard.csv` (200 rows)
- `/class_material/s14_intro_to_streamlit/apps/00_hello_world.py`
- `/class_material/s14_intro_to_streamlit/apps/01_text_and_data.py`
- `/class_material/s14_intro_to_streamlit/apps/02_input_widgets.py`
- `/class_material/s14_intro_to_streamlit/apps/03_layout.py`
- `/class_material/s14_intro_to_streamlit/apps/04_charts.py`
- `/class_material/s14_intro_to_streamlit/apps/05_exercise_data_explorer.py` (unsolved)
- `/class_material/s14_intro_to_streamlit/apps/05_exercise_data_explorer_solved.py`

**Topics**: What is Streamlit, installation, display elements (`st.title`, `st.write`, `st.dataframe`, `st.metric`), input widgets (`st.text_input`, `st.selectbox`, `st.multiselect`, `st.slider`, `st.checkbox`, `st.button`), layout (`st.sidebar`, `st.columns`, `st.tabs`, `st.expander`), Plotly charts with `st.plotly_chart`

**Design**: Notebook serves as textbook (theory + code in markdown blocks); students run standalone `.py` app files with `streamlit run`

### Homework: Streamlit Sales Dashboard
- `/homework/streamlit/streamlit_homework.ipynb` (instructions notebook)
- `/homework/streamlit/dashboard.py` (unsolved, skeleton with TODOs)
- `/homework/streamlit/dashboard_solved.py`
- `/homework/streamlit/data/sales_dashboard.csv` (same dataset, copied)
- `/homework/streamlit/deploy/requirements.txt`
- `/homework/streamlit/deploy/.streamlit/config.toml`

**Topics**: Complete dashboard build (sidebar filters, KPI metrics, tabbed Plotly charts, CSV download), deployment to Streamlit Community Cloud

## Dataset Details

### employees.csv (Session 9)
Columns: employee_id, first_name, last_name, department, salary, hire_date

### products.csv (Session 10)
Columns: product_id, name, category, subcategory, price, stock, supplier

### transactions.csv (Session 11)
Columns: transaction_id, account_id, amount, currency, type, timestamp

### TMDB API (Session 12)
Uses TMDB API - requires `variables.env` with `TMDB_API_KEY` (Bearer token from https://developer.themoviedb.org/)

**Note**: Original LinearRegression version archived as `s12_oop_practice_regression_solved.ipynb` with `housing_simple.csv` dataset

### ecommerce_orders.csv (Homework)
Columns: order_id, order_date, product_name, category, quantity, unit_price, shipping_cost, region, status, customer_email

**Data Quality Issues (intentional)**:
- Mixed date formats (2024-01-15, 15/01/2024, 01-15-2024)
- Currency symbols in prices ($149.99, EUR79.99, £59.99)
- ~15% missing shipping_cost values
- Inconsistent category names (Electronics, electronics, ELECTRONICS, etc.)
- Some invalid email formats

### sales_dashboard.csv (Session 14 + Streamlit Homework)
Columns: order_id, order_date, product_name, category, quantity, unit_price, region, sales_rep, status
- 200 rows of e-commerce sales data (Jan-Dec 2025)
- Categories: Electronics, Office, Software, Accessories
- Regions: North America, Europe, Asia Pacific, Latin America
- Statuses: Completed, Pending, Cancelled
- Revenue computed in-app as `quantity * unit_price`

## Reference Files Used
- `/Users/dgh/Desktop/pda_mbads/advanced_track/s01_intro_oop_1.ipynb`
- `/Users/dgh/Desktop/pda_mbads/advanced_track/s02_intro_oop_2.ipynb`
- `/Users/dgh/Desktop/pda_mbads/advanced_track/s03_oop_practice.ipynb`
- `/Users/dgh/Desktop/pda_mbads/pda2/homework/datetimes_regex/` (style reference)
- `/Users/dgh/Desktop/pda_mbads/pda2/class_material/s08_practice_apis/` (TMDB API reference for Session 12)

## Key Design Decisions
- Pure Python OOP focus (no heavy Polars integration)
- Session 12 project: Movie and TMDBManager classes with TMDB API (replaced LinearRegression)
- Progressive complexity across sessions
- Method chaining in DataAnalyzer for fluent API
- Real-world examples: Employee, Product, Transaction, Portfolio, Movie classes
- API integration practice: combines OOP with real-world API usage from Session 8
- Streamlit sessions use notebook as textbook + standalone `.py` app files (Streamlit requires its own server process)
- All `.py` app files use `pathlib` for reliable relative paths: `Path(__file__).parent.parent / "data" / "file.csv"`
