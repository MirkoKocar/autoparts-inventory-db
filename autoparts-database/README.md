# Auto Parts Database
Inventory database for an auto parts shop: which part fits which vehicle, and what to reorder.

**Design decisions:** prices stored as integer cents; many-to-many fitment table; stock changes and their audit record share one transaction; constraints reject negative stock.

```bash
python demo.py
python -m pytest
```
**Limitations / next steps:** no user interface or authentication; suppliers and invoices are not modelled.

## Setup

    pip install -r requirements.txt
