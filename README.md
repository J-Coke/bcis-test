**Approach**

For the first part, a solution that stored each survey and its timer would have worked and would have taken less thought. However, the question pointed to the fact that this would not be efficient for larger inputs or numbers of days. I therefore went for an approach that stores counts of surveys by their timer value instead. This means the number of values being stored in memory does not grow with the number of surveys or days.

I approached the implementation using TDD. I first wrote tests for the input parsing function, and then tests for the simulation logic. The example answers given in the question were used as acceptance tests to confirm the logic once the implementation seemed to work for smaller numbers of days.

**Results**

The results when the code is run are as follows:

*Part 1* - After 80 days there will be 153,094 surveys

*Part 2* - After 256 days there will be 125,117,945,637 surveys

**Running the code**

Create environment and install pytest:

```
python -m venv .venv
source .venv/bin/activate
pip install pytest
```

Run tests:

```
pytest
```

Run the solution:

```
python -m src.bcis_exercise.main
```
