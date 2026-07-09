Orders based on the input size

| Total (n) (or input size) | Usually acceptable complexity |
| ------------------------- | ----------------------------- |
| (n \le 20)                | (O(2^n)), (O(n!))             |
| (n \le 25)                | (O(2^n \cdot n))              |
| (n \le 200)               | (O(n^3))                      |
| (n \le 2,000)             | (O(n^2))                      |
| (n \le 20,000)            | (O(n\sqrt n)), (O(n\log^2 n)) |
| (n \le 2\times10^5)       | (O(n\log n)), (O(n))          |
| (n \le 10^6)              | (O(n))                        |
