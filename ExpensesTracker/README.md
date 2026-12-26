# Personal Expense Tracker

The first version of this project asked me what I spent, printed the details and stopped. If I wanted to add another expense, I had to run the program again.

I built this as my first Python project in my final year of college. I wanted to understand how each part worked, so I added one feature at a time. Now I can log expenses from the terminal, close the program and come back later to see where my money went that month.

## Run it locally

Download or clone the repository, open a terminal in the folder containing `main.py` and run

```bash
python main.py
```

I used Python 3.14 on Windows. The tracker uses only the Python standard library, so there’s nothing to install with pip.

## Try it out

Choose **1** to add an expense. Here’s an example from my test data.

```text
Enter your choice: 1
Enter expense name: Tea
Enter expense amount: ₹20
Enter expense category: Food
Expense added successfully!
```

The prompt already shows ₹, so just type `20`. For now, the tracker accepts whole rupees and uses the date on your computer.

Choose **2** to see your entries or **3** to see the total. If you entered something twice, choose **4** and enter its serial number from the list. This deletes it immediately.

I use **5** to check a single category. Searching for `food` also finds entries saved as `Food`. For a monthly breakdown, choose **6** and enter a month like `2026-12`. Choose **7** to exit.

## What I learned from the monthly report

One detail from my test data explains why dates matter. The six entries add up to ₹1,080, but the December report shows just ₹210.

| Entries | Date recorded | Amount |
| --- | --- | ---: |
| Petrol, movie, tea and lunch | No date | ₹870 |
| Breakfast and a samosa | 26 Dec 2026 | ₹210 |

I’d added the first four expenses before I wrote the code that records dates. I kept them in the overall total and marked their dates as `N/A`. The monthly report skips them because I don’t know when I made those purchases.

That’s where Python’s `dict.get()` came in handy. Using `expense["date"]` on an older entry would raise a `KeyError`. With `expense.get("date", "")`, the month filter can safely skip that entry.

The report also shows the average expense, the highest and lowest purchases, and each category’s share of the monthly total.

## Where the data goes

The first time you save an expense, the tracker creates `expenses.json` next to `main.py`. It writes changes to `expenses.tmp` before replacing the saved file. If the save fails, it undoes the change in memory.

Both files can contain personal spending details in plain text. Keep them out of Git by adding these lines to `.gitignore` before your first commit.

```gitignore
expenses.json
expenses.tmp
```

## What I’d like to try next

I want to write automated tests for the cases I’ve been checking by hand, especially whether a failed delete puts the expense back in its original position.

— Yuvaraj E
