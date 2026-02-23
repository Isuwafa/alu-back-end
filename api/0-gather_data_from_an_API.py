#!/usr/bin/python3
"""Script that gathers employee TODO list progress from a REST API."""
import requests
import sys


if __name__ == "__main__":
    # Step 1: Get the employee ID from the command line argument
    employee_id = int(sys.argv[1])

    # Step 2: Build the URLs for the two API calls
    base_url = "https://jsonplaceholder.typicode.com"
    user_url = "{}/users/{}".format(base_url, employee_id)
    todos_url = "{}/todos?userId={}".format(base_url, employee_id)

    # Step 3: Make the API requests (ask the internet for the data)
    user_response = requests.get(user_url)
    todos_response = requests.get(todos_url)

    # Step 4: Convert the responses to Python dictionaries/lists
    user = user_response.json()
    todos = todos_response.json()

    # Step 5: Get the employee name
    employee_name = user.get("name")

    # Step 6: Separate completed tasks from all tasks
    total_tasks = len(todos)
    done_tasks = [task for task in todos if task.get("completed") is True]
    number_of_done_tasks = len(done_tasks)

    # Step 7: Print the first line (the summary)
    print("Employee {} is done with tasks({}/{}):".format(
        employee_name, number_of_done_tasks, total_tasks))

    # Step 8: Print each completed task title (with tab + space before it)
    for task in done_tasks:
        print("\t {}".format(task.get("title")))
