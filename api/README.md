# API - Back-End Project

## Description
This project uses Python scripts to access employee data via a REST API
and organize/export them to different data structures like CSV and JSON.
It demonstrates why Python is better than Bash for certain tasks.

## Author
Your Name

## Requirements
* Python 3
* `requests` library (`pip install requests`)
* Ubuntu 14.04 LTS

## Files

| File | Description |
|------|-------------|
| `0-gather_data_from_an_API.py` | Fetches employee TODO list progress from a REST API |

## How to Run
```bash
python3 0-gather_data_from_an_API.py EMPLOYEE_ID
```

### Example
```bash
python3 0-gather_data_from_an_API.py 2
```

### Output
```
Employee Ervin Howell is done with tasks(8/20):
	 distinctio vitae autem nihil ut molestias quo
	 voluptas quo tenetur perspiciatis explicabo natus
```

## API Used
* [JSONPlaceholder](https://jsonplaceholder.typicode.com) - Free fake REST API
