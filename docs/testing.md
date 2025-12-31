# Testing and Validation

The Task Manager application was tested manually to verify correctness and reliability.

## Test Cases

| Test ID | Action | Input | Expected Result | Outcome |
|-------|--------|-------|----------------|---------|
| TC1 | Add task | Title: "Buy groceries" | Task added successfully | Pass |
| TC2 | View tasks | Option 2 | Task list displayed | Pass |
| TC3 | Mark completed | Valid task ID | Task marked completed | Pass |
| TC4 | Delete task | Valid task ID | Task removed | Pass |
| TC5 | Invalid menu input | Letters | Error message shown | Pass |
| TC6 | Invalid task ID | Non-existent ID | Error message shown | Pass |

## Conclusion
All core features worked as expected, and invalid inputs were handled without crashing the application.
