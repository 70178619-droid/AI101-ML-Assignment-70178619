# Dataset: Concrete Compressive Strength (UCI id 165)

The data is **not** committed to this repository.

The notebook first tries the official source:

```python
from ucimlrepo import fetch_ucirepo
concrete = fetch_ucirepo(id=165)
```

If UCI is unreachable it downloads `concrete.RData` (the same 1,030 rows, redistributed in the CRAN package *AppliedPredictiveModeling*) into this folder:

```
https://raw.githubusercontent.com/cran/AppliedPredictiveModeling/master/data/concrete.RData
```

Official page: https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength (CC BY 4.0).
