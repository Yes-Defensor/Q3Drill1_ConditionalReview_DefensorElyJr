from js import document
from pyodide.ffi import create_proxy

# Function to compute the average of two quiz scores
def compute_average(event):
    score1 = float(document.getElementById("score1").value or 0)
    score2 = float(document.getElementById("score2").value or 0)

    average = (score1 + score2) / 2

    # First IF/ELSE → show/compete for average score
    result_div = document.getElementById("result")
    if average >= 0:  
        result_div.innerHTML = f"Average: {average:.2f}"
    else:
        result_div.innerHTML = "No average available"

    # Save average so status() can use it
    result_div.setAttribute("data-average", str(average))


# Function to check if its pass or fail
def status(event):
    result_div = document.getElementById("result")
    average = float(result_div.getAttribute("data-average") or 0)

    status_div = document.getElementById("status")

    # Second IF/ELSE → show pass/fail
    if average >= 75:
        status_div.innerHTML = "✅ Test passed successfully!"
    else:
        status_div.innerHTML = "❌ Test failed. Please check your code."


# Bind the button click event (checks if button is clicked)
button = document.getElementById("compute-btn")
button.addEventListener("click", create_proxy(compute_average))
button.addEventListener("click", create_proxy(status))
