***Task A***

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



***Task B***

**Results**

The results when the code is run are as follows:

*Part 1*

| outcode | epc_record_count |
|---------|------------------|
|BS1     | 467              |
| SW11    | 237              |
| NW10    | 214              |
| CV1     | 202              |
| NW9     | 201              |
| WA4     | 200              |
| SL1     | 198              |
| WA2     | 169              |
| LE67    | 160              |
| E14     | 160              |


*Part 2*

| outcode | median_habitable_rooms | record_count |
| ---     | ---                    | ---          |
| B95     | 7.0                    | 14           |
| HP9     | 7.0                    | 12           |
| GU52    | 7.0                    | 12           |
| RG10    | 7.0                    | 21           |
| CF36    | 6.5                    | 10           |
| GU10    | 6.5                    | 18           |
| SO20    | 6.5                    | 12           |
| CT4     | 6.0                    | 11           |
| CH64    | 6.0                    | 19           |
| SO43    | 6.0                    | 11           |

**Running the code**

Using environement created in Task A, run:

```
pip install polars
```

Run the solution:

```
python -m src.bcis_exercise.epc_main
```